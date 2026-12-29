# Álbum de aves brasileiras

Guia de bolso em formato de álbum de figurinhas: 1.971 espécies da lista brasileira, mapa por estado e um buscador que sugere que ave você viu.

## O que faz

- **Mapa do Brasil:** toque em um estado para ver as aves esperadas ali.
- **Álbum:** a ave que falta aparece em silhueta. Ao marcar, dá para colar a própria foto, com cidade e data.
- **Já vista em outro estado:** a ave marcada em um estado aparece sinalizada nos demais.
- **Que ave eu vi?** Entende frases como "pequeno, corpo escuro, bico laranja" e prioriza as aves da sua cidade.
- **Modo sol**, de alto contraste, como padrão, e modo escuro opcional.

## Como abrir

É uma página estática, sem instalação nem etapa de compilação. Ela carrega arquivos de dados, então precisa de um servidor local. Na pasta do projeto:

    python3 -m http.server 8000

Depois, abra http://localhost:8000 no navegador.

## Onde os dados ficam

A página tem dois modos, definidos em `config.js`:

- **Campos vazios:** o álbum de cada pessoa fica no próprio aparelho (IndexedDB), sem conta e sem servidor.
- **Preenchidos com um projeto Supabase:** existe um álbum só, público. Todos veem, e só quem entra como editor altera. Sem internet, o editor continua usando, e o envio acontece quando a conexão volta.

Para ligar o segundo modo:

1. No Supabase, crie o projeto, ative a entrada pelo Google e desative a entrada por e-mail.
2. Em Authentication > URL Configuration, informe o endereço do site.
3. Execute `banco/1-criar.sql` e depois `banco/2-liberar-editor.sql`, com o e-mail trocado.
4. Preencha `config.js` com o endereço e a chave *publishable*. Nunca use a chave *secret*.

As permissões são garantidas pelo banco, não pela página. O dia exato de cada registro só é legível pelo editor; visitantes recebem o mês.

Dentro de um artefato do Claude, a mesma página usa o banco de dados de lá (`window.claude`).

## Arquivos

| Caminho | Conteúdo |
|---|---|
| `index.html` | A página inteira: visual, mapa e lógica |
| `aves.json` | Espécies: nome, família, peso, ambiente, cores e estados |
| `uf/` | Um arquivo por estado: municípios e chance de cada ave por região (0 a 9) |
| `fig/` | Figurinhas, 36 por imagem |
| `sw.js`, `manifest.webmanifest`, `icone-*.png` | Uso sem internet e instalação na tela inicial |
| `config.js`, `banco/`, `vendor/` | Ligação com o Supabase, regras do banco e biblioteca (supabase-js 2.120.1, MIT) |
| `ferramentas/` | Scripts que geraram os dados |

Cada linha de `aves.json` tem, em ordem: nome científico, nome em português, família, situação, peso em gramas, ambiente, cores do corpo, estados (máscara de bits em hexadecimal), número da figurinha, se o desenho é de espécie próxima, cores do bico, da cabeça e da barriga, e luminosidade média.

## Sobre os scripts

Os scripts em `ferramentas/` registram como os dados foram feitos. Foram adaptados para este repositório e **não foram executados de ponta a ponta nesta estrutura**. Eles esperam os projetos de origem baixados em `fontes/` e usam `trabalho/` para arquivos intermediários.

## Limites conhecidos

- As listas por estado e cidade são estimativas, não registros confirmados.
- Só a região da Baixada Santista usa contagens reais de registros.
- 114 espécies, quase todas raras ou visitantes, estão sem estado definido.
- As figurinhas são ilustrações feitas por IA e as cores foram medidas nelas. Confirme a espécie com fotos reais.

## Licenças

O projeto reúne material de terceiros, parte dele **só para uso não comercial**. Leia [LICENCAS.md](LICENCAS.md) antes de reutilizar.
