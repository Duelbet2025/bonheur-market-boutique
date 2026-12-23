// Bonheur Market : confirmation automatique des paiements Paystack.
// Paystack appelle cette adresse après chaque paiement. On vérifie la signature,
// on revérifie la transaction auprès de Paystack, puis on marque la commande « payée ».
// Secret à poser dans Supabase (Edge Functions → Secrets) : PAYSTACK_SECRET_KEY (sk_live_… ou sk_test_…).
// Déploiement : verify_jwt = false (Paystack n'envoie pas de jeton Supabase).
import { createClient } from 'jsr:@supabase/supabase-js@2';

const enc = new TextEncoder();
const hex = (b: ArrayBuffer) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
function same(a: string, b: string) {
  if (a.length !== b.length) return false;
  let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

Deno.serve(async (req) => {
  if (req.method !== 'POST') return new Response('ok');
  const secret = Deno.env.get('PAYSTACK_SECRET_KEY') || '';
  if (!secret) return new Response('not configured', { status: 503 });
  const raw = await req.text();
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-512' }, false, ['sign']);
  const sig = hex(await crypto.subtle.sign('HMAC', key, enc.encode(raw)));
  if (!same(sig, (req.headers.get('x-paystack-signature') || '').toLowerCase())) return new Response('bad signature', { status: 401 });

  let ev: any; try { ev = JSON.parse(raw); } catch { return new Response('bad json', { status: 400 }); }
  if (ev?.event !== 'charge.success') return new Response('ignored');
  const ref = String(ev?.data?.reference || '');
  if (!/^[A-Za-z0-9.=-]{4,100}$/.test(ref)) return new Response('bad ref', { status: 400 });

  // Deuxième vérification, directement auprès de Paystack
  const v = await fetch('https://api.paystack.co/transaction/verify/' + encodeURIComponent(ref), { headers: { Authorization: 'Bearer ' + secret } }).then((r) => r.json()).catch(() => null);
  const t = v?.data;
  if (!v?.status || t?.status !== 'success') return new Response('not paid', { status: 202 });
  const code = String(t?.metadata?.order_code || '').toUpperCase();
  if (!/^BM-[A-Z0-9]{5,8}$/.test(code)) return new Response('no order', { status: 202 });

  const sb = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, { auth: { persistSession: false } });
  const { data: o } = await sb.from('site_orders').select('code,amount,pay_status,status').eq('code', code).maybeSingle();
  if (!o || !o.amount) return new Response('order not found', { status: 202 });
  if (o.pay_status === 'payee') return new Response('already paid');
  // Montant payé (en unités Paystack = francs × 100) au moins égal au montant fixé, en XOF
  if (t.currency !== 'XOF' || Number(t.amount) < o.amount * 100) return new Response('amount mismatch', { status: 202 });

  const now = new Date().toISOString();
  await sb.from('site_orders').update({
    pay_status: 'payee', pay_ref: ref, paid_at: now, updated_at: now,
    status: o.status === 'recue' ? 'confirmee' : o.status,
  }).eq('code', code).eq('pay_status', 'non_payee');
  return new Response('ok');
});
