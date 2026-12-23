// Bonheur Market : flux catalogue automatique pour Facebook / Instagram (Meta Commerce) et Google Merchant Center.
// Adresse à donner une seule fois à Meta et à Google : ils relisent le flux chaque jour, tout seuls.
// Seuls les articles qui ont un prix affiché (table site_prices) et qui ne sont pas vendus apparaissent.
// Déploiement : verify_jwt = false (lecture publique, aucune donnée personnelle).
import { createClient } from 'jsr:@supabase/supabase-js@2';

const SITE = 'https://duelbet2025.github.io/bonheur-market-boutique/';
const csv = (v: unknown) => '"' + String(v ?? '').replace(/"/g, '""') + '"';
const GENRE: Record<string, string> = { femme: 'female', homme: 'male', enfant: 'unisex', chaussures: 'unisex' };

Deno.serve(async () => {
  const sb = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_ANON_KEY')!, { auth: { persistSession: false } });
  const [{ data: prices }, { data: sold }, items] = await Promise.all([
    sb.from('site_prices').select('ref,price').limit(5000),
    sb.from('site_sold').select('ref').limit(5000),
    fetch(SITE + 'catalogue-articles.json').then((r) => r.json()).catch(() => []),
  ]);
  const P = new Map((prices || []).map((r: any) => [r.ref, r.price]));
  const S = new Set((sold || []).map((r: any) => r.ref));
  const head = ['id', 'title', 'description', 'availability', 'condition', 'price', 'link', 'image_link', 'brand', 'google_product_category', 'gender', 'age_group'];
  const rows = (items as any[]).filter((x) => P.has(x.ref) && !S.has(x.ref)).map((x) => [
    x.ref,
    `${x.cat} réf. ${x.ref} – Bonheur Market`,
    `${x.cat} disponible chez Bonheur Market à Abidjan. Paiement en ligne (Wave, Orange Money, MTN, carte) ou à la livraison. Livraison 24–48 h à Abidjan, commande possible depuis l'étranger pour un proche.`,
    'in stock', 'new', `${P.get(x.ref)} XOF`,
    `${SITE}?a=${encodeURIComponent(x.ref)}`, SITE + x.img, 'Bonheur Market',
    x.g === 'chaussures' ? 'Apparel & Accessories > Shoes' : 'Apparel & Accessories > Clothing',
    GENRE[x.g] || 'unisex', x.g === 'enfant' ? 'kids' : 'adult',
  ]);
  const body = '\ufeff' + [head, ...rows].map((r) => r.map(csv).join(',')).join('\n');
  return new Response(body, { headers: { 'content-type': 'text/csv; charset=utf-8', 'cache-control': 'public, max-age=3600' } });
});
