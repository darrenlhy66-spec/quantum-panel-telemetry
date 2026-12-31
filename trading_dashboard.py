-- 1) CHANGE THIS to a long passcode of your own, then run the whole file
create table if not exists public.quantum_pin (pin text not null);
delete from public.quantum_pin;
insert into public.quantum_pin values ('$uXPUdN2');

create table if not exists public.mt5_commands (id bigint generated always as identity primary key);
alter table public.mt5_commands
  add column if not exists account_id text, add column if not exists symbol text,
  add column if not exists side text, add column if not exists lots numeric,
  add column if not exists stop_pts numeric, add column if not exists status text default 'PENDING',
  add column if not exists error_msg text, add column if not exists mt5_ticket bigint,
  add column if not exists created_at timestamptz default now();

-- remove old open access
do $$ declare p record; begin
  for p in select policyname, tablename from pg_policies
    where schemaname = 'public' and tablename in ('account_state','mt5_commands')
  loop execute format('drop policy %I on public.%I', p.policyname, p.tablename); end loop;
end $$;
alter table public.quantum_pin enable row level security;
alter table public.mt5_commands enable row level security;
alter table public.account_state enable row level security;
revoke all on public.quantum_pin, public.mt5_commands from anon, authenticated;
revoke insert, update, delete on public.account_state from anon, authenticated;
create policy "read state" on public.account_state for select to anon using (true);
grant select on public.account_state to anon;
grant update (stop_pts, updated_at) on public.account_state to anon;
create policy "set stop" on public.account_state for update to anon using (true) with check (stop_pts between 1 and 20);

create or replace function public.queue_order(p_pin text, p_side text, p_lots numeric, p_stop numeric)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not exists (select 1 from quantum_pin where pin = p_pin and pin not like 'CHANGE-ME%') then
    perform pg_sleep(1); raise exception 'Wrong passcode';
  end if;
  if p_side <> 'CLOSE' and exists (select 1 from account_state where account_id = 'account_a' and halted) then
    raise exception 'Locked';
  end if;
  insert into mt5_commands (account_id, symbol, side, lots, stop_pts, status)
  values ('account_a', 'XAUUSD', p_side, p_lots, p_stop, 'PENDING');
end $$;
grant execute on function public.queue_order(text, text, numeric, numeric) to anon;
