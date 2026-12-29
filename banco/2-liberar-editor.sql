-- Troque o e-mail abaixo pelo da pessoa que vai editar (o usuário já precisa existir em Authentication > Users).
-- Não salve o e-mail real neste repositório, que é público.
do $$
declare quem uuid;
begin
  select id into quem from auth.users where lower(email) = lower('EMAIL-AQUI');
  if quem is null then raise exception 'Usuário não encontrado. Crie em Authentication > Users antes.'; end if;
  insert into privado.editores values (quem) on conflict do nothing;
end $$;
