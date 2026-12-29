-- Cria o banco do álbum: todos leem, só quem está em privado.editores altera.
-- A entrada é pela conta Google. Qualquer pessoa pode entrar, mas sem estar na lista não altera nada.
-- Pode ser executado mais de uma vez.

create schema if not exists privado;
revoke all on schema privado from public, anon;
grant usage on schema privado to authenticated;

create table if not exists privado.editores (
  email text primary key check (email = lower(email))
);
alter table privado.editores enable row level security;
revoke all on privado.editores from public, anon, authenticated;

create or replace function privado.eh_editor() returns boolean
language sql stable security definer set search_path = ''
as $$
  select exists (
    select 1 from auth.users u join privado.editores e on e.email = lower(u.email)
    where u.id = (select auth.uid())
      and u.email_confirmed_at is not null
      and u.raw_app_meta_data -> 'providers' ? 'google'
  )
$$;
revoke all on function privado.eh_editor() from public, anon;
grant execute on function privado.eh_editor() to authenticated;

create table if not exists public.registros (
  id text primary key,
  uf text not null check (uf ~ '^[A-Z]{2}$'),
  ave text not null check (ave ~ '^[A-Za-z_-]{3,80}$'),
  cidade text not null default '' check (length(cidade) <= 80),
  data date,
  mes date generated always as (date_trunc('month', data::timestamp)::date) stored,
  foto text not null default '' check (foto ~ '^[a-z0-9]{0,40}$'),
  check (id = uf || '-' || ave)
);
alter table public.registros enable row level security;

-- Visitante lê tudo, menos o dia exato (coluna "data").
revoke all on public.registros from public, anon, authenticated;
grant select (id, uf, ave, cidade, mes, foto) on public.registros to anon;
grant select, insert, update, delete on public.registros to authenticated;

drop policy if exists "todos leem" on public.registros;
create policy "todos leem" on public.registros for select to anon using (true);
drop policy if exists "editor altera" on public.registros;
create policy "editor altera" on public.registros for all to authenticated
  using ((select privado.eh_editor())) with check ((select privado.eh_editor()));

-- A página usa esta função para saber se quem entrou pode editar.
create or replace function public.sou_editor() returns boolean
language sql stable security invoker set search_path = ''
as $$ select privado.eh_editor() $$;
revoke all on function public.sou_editor() from public, anon;
grant execute on function public.sou_editor() to authenticated;

-- Fotos: endereço público, envio e remoção só pelo editor.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('fotos', 'fotos', true, 3145728, array['image/jpeg', 'image/png', 'image/webp'])
on conflict (id) do update set public = excluded.public,
  file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;

drop policy if exists "editor envia fotos" on storage.objects;
create policy "editor envia fotos" on storage.objects for insert to authenticated
  with check (bucket_id = 'fotos' and (select privado.eh_editor()));
drop policy if exists "editor ve fotos" on storage.objects;
create policy "editor ve fotos" on storage.objects for select to authenticated
  using (bucket_id = 'fotos' and (select privado.eh_editor()));
drop policy if exists "editor apaga fotos" on storage.objects;
create policy "editor apaga fotos" on storage.objects for delete to authenticated
  using (bucket_id = 'fotos' and (select privado.eh_editor()));
