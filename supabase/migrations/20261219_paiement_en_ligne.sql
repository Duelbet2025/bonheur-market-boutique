-- Bonheur Market : paiement en ligne automatique (Paystack : Wave, Orange Money, MTN, carte) + prix affichés.
-- Ajouts seulement : rien n'est supprimé, le site actuel continue de marcher pendant et après.

-- 1) Commandes : montant fixé par l'administratrice, état du paiement (rempli par le webhook Paystack)
alter table public.site_orders
  add column if not exists amount integer check (amount is null or amount between 100 and 50000000),
  add column if not exists pay_status text not null default 'non_payee' check (pay_status in ('non_payee', 'payee', 'remboursee')),
  add column if not exists pay_ref text,
  add column if not exists paid_at timestamptz;


-- Suivi public : ajoute le montant et l'état du paiement (rien de personnel)
create or replace function public.site_order_track(p_code text)
returns json language sql security definer set search_path to 'public' as $$
  select json_build_object('code', code, 'status', status, 'n', jsonb_array_length(items), 'created_at', created_at,
    'updated_at', updated_at, 'note', note, 'amount', amount, 'pay_status', pay_status, 'paid_at', paid_at)
  from site_orders where code = upper(trim(p_code)) limit 1;
$$;
grant execute on function public.site_order_track(text) to anon, authenticated;

-- 2) Prix affichés sur les articles (fixés par l'administratrice)
create table if not exists public.site_prices (
  ref text primary key check (ref ~ '^[A-Za-z0-9-]{2,20}$'),
  price integer not null check (price between 100 and 50000000),
  updated_at timestamptz not null default now()
);
alter table public.site_prices enable row level security;
drop policy if exists pr_read on public.site_prices;
create policy pr_read on public.site_prices for select to anon, authenticated using (true);
drop policy if exists pr_adm on public.site_prices;
create policy pr_adm on public.site_prices for all to authenticated using (site_is_admin()) with check (site_is_admin());

-- 3) Montant calculé automatiquement par le serveur quand chaque article commandé a un prix affiché
--    (le visiteur ne peut jamais choisir le montant ni l'état du paiement ; livraison réglée à part).
create or replace function public.site_orders_price() returns trigger
language plpgsql security definer set search_path to 'public' as $$
declare tot bigint := 0; miss int := 0; x jsonb; p int; q int;
begin
  new.amount := null; new.pay_status := 'non_payee'; new.pay_ref := null; new.paid_at := null;
  if jsonb_typeof(new.items) = 'array' and jsonb_array_length(new.items) > 0 then
    for x in select value from jsonb_array_elements(new.items) loop
      p := null;
      select price into p from site_prices where ref = x->>'r';
      q := case when (x->>'q') ~ '^[0-9]{1,2}$' then greatest((x->>'q')::int, 1) else 1 end;
      if p is null then miss := miss + 1; else tot := tot + p::bigint * q; end if;
    end loop;
    if miss = 0 and tot between 100 and 50000000 then new.amount := tot; end if;
  end if;
  return new;
end $$;
drop trigger if exists site_orders_price on public.site_orders;
create trigger site_orders_price before insert on public.site_orders for each row execute function public.site_orders_price();

-- Le déclencheur remplit le montant avant la vérification : la règle d'insertion n'exige donc plus « amount is null »
drop policy if exists or_ins on public.site_orders;
create policy or_ins on public.site_orders for insert to anon, authenticated
  with check (status = 'recue' and note is null and pay_status = 'non_payee' and pay_ref is null and paid_at is null);

-- 4) Badge « Très demandé » : seulement des chiffres réels (demandes de prix et commandes sur 30 jours), sans aucune donnée personnelle
create or replace function public.site_hot_items() returns table(item text, n bigint)
language sql stable security definer set search_path to 'public' as $$
  select item, count(*) from site_events
  where item is not null and kind in ('order', 'cart_order', 'price', 'cart_price', 'pay_open') and created_at > now() - interval '30 days'
  group by item having count(*) >= 2 order by 2 desc limit 24;
$$;
grant execute on function public.site_hot_items() to anon, authenticated;
