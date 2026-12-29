-- Troque pelo e-mail da conta Google de quem vai editar.
-- Não salve o e-mail real neste repositório, que é público.
insert into privado.editores (email) values (lower('EMAIL-AQUI')) on conflict do nothing;
