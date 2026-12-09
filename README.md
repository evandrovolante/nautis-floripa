# Nautis Floripa

Web app de turismo náutico de Florianópolis, com Backoffice.

Documento de passagem para a software house: [`docs/PASSAGEM-SOFTWAREHOUSE.md`](docs/PASSAGEM-SOFTWAREHOUSE.md)

Site comercial (usa o mesmo servidor do app): [`evandrovolante/nautis-floripa-site`](https://github.com/evandrovolante/nautis-floripa-site)

## Estrutura
- `site/` — o que vai para o ar no Netlify (`index.html`, fotos em `assets/`, ícones e `manifest.webmanifest`).
- `src/prototipo.html` — protótipo com a barra de navegação de telas (usado nas revisões).
- `src/teste.html` — versão de teste usada como base do `site/index.html`.
- `data/seed.json` — todos os dados de exemplo (regiões, locais, ofertas, pedidos...) em JSON.
- `marca/` — logo e ícones do app.
- `docs/` — documentação para a equipe de desenvolvimento.
- `tools/build_prototipo.py` — gera `src/prototipo-completo.html`, que abre direto no navegador.

## Publicação
O Netlify publica a pasta `site/` (definido em `netlify.toml`). Com o repositório ligado ao Netlify, cada atualização aqui vai para o ar sozinha.

## Próximas etapas
1. Versão pública: tirar a barra do protótipo e o acesso aberto ao Backoffice, app instalável e offline, liberar no Google.
2. Backoffice online (Supabase): banco de dados, fotos e login da equipe.
3. Pagamento dentro do app (segunda fase).
