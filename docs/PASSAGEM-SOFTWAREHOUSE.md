# Nautis Floripa — documento de passagem para a software house

Atualizado em 08/12/2026.

> **Site comercial:** além do app e do Backoffice, existe o site do Nautis Floripa, no repositório [`evandrovolante/nautis-floripa-site`](https://github.com/evandrovolante/nautis-floripa-site), com documento de passagem próprio. **O servidor que vocês vão construir atende os três: app, site e Backoffice.** Ver a seção 10.

## 1. O que é

O Nautis é um web app de turismo náutico de Florianópolis. Ele tem duas partes:

- **App do turista (mobile-first).** Ajuda a descobrir praias, ilhas, trilhas, mirantes e pôr do sol, com indicação da melhor praia do dia por vento e chuva, balneabilidade do IMA e avisos de segurança. Também permite comprar passeios dos parceiros.
- **Backoffice.** É onde a equipe Nautis cadastra o conteúdo, os parceiros e as ofertas, e acompanha pedidos, check-in, avisos e condições do mar.

O que existe hoje é um **protótipo navegável completo, só de front-end**. Todo o fluxo e o visual foram validados pelo cliente. Falta a parte de servidor: banco de dados, autenticação, pagamento e armazenamento de fotos.

Links:

- Protótipo com a barra de navegação de telas: `src/prototipo.html`. Para gerar a versão que abre direto no navegador, rode `python3 tools/build_prototipo.py`.
- Site atual no Netlify: https://nautis-floripa.netlify.app. A pasta publicada é `site/`.

## 2. Estado técnico atual

- **Um arquivo HTML único** (`site/index.html`, cerca de 420 KB), com HTML, CSS e JavaScript puro. Não usa framework nem etapa de build.
- **Os dados de exemplo saem da função `seed()`.** Uma cópia em JSON está em `data/seed.json`. Esses dados ficam salvos no `localStorage` do navegador, então cada aparelho tem a própria cópia.
- **As telas são montadas por funções JS** que devolvem HTML (`home`, `expView`, `regionMap`, `admEditor` etc.), com navegação por pilha (`go`/`back`).
- **Ícones:** SVG de traço, guardados no objeto `I`.
- **Fotos:** ficam em `site/assets/`. Os créditos estão no objeto `CREDITS` e aparecem em Perfil › Sobre.
- **`src/prototipo.html` × `src/teste.html`:** os dois têm o mesmo código. A única diferença é que o protótipo inclui a barra de apresentação (simulação de telas de entrada e de vento). O `site/index.html` é derivado do `teste.html`.

**Recomendação:** reescrever em um framework (React, Next, Vue ou similar) usando este protótipo como especificação funcional e visual. Vale aproveitar os textos, a estrutura de dados, os ícones e as regras de negócio descritas abaixo.

## 3. Telas prontas (especificação visual)

**App:**

- Abertura (só o logo) e 3 telas de introdução, com pontos clicáveis para voltar.
- Pedido de permissão de localização e de notificações.
- **Início:**
  - foto do topo que muda conforme a hora do dia (`HERO_TIMES`/`heroNow`);
  - atalhos "Explorar por região" e "Explorar por interesse";
  - linha "Praias do dia";
  - avisos;
  - na ordem: Destaques (sempre ofertas pagas), "Reserve pelo app" e "O que fazer no mar".
- **Explorar:** busca, "Perto de mim" e grupos "Compre pelo app" e "Para conhecer". O grupo **"Aulas com instrutor"** reúne as aulas experimentais (kitesurf, vela, stand up e batismo de mergulho). A mesma atividade pode aparecer em Esportes ou Mergulho e também em Aulas (`ACT_EXTRA`).
- **Mapa** (regiões marcadas só por botões, sem linhas):
  - pins agrupados e botões das regiões (Leste, Norte, Sul, Baía Norte);
  - abas por região.
- **Detalhes:** local, atividade, roteiro, embarque, maré e condições.
- **Compra:** escolha de data e horário, adultos e crianças, dados do comprador, Pix (código copia e cola com QR) ou cartão, confirmação e voucher.
- **Reservas**, **Perfil** (favoritos, roteiros, checklist, idioma, configurações, ajuda, privacidade), **Privacidade e termos** (inclui os créditos das fotos), **Notificações**, **SOS / emergência**, checklist de segurança e estados sem internet ou com erro.
- **Idiomas: português, inglês e espanhol.** O idioma pode ser escolhido na abertura (PT · EN · ES), em Perfil › Idioma e em Configurações. Na primeira visita, ele segue o idioma do celular.

**Backoffice** (abre em `#backoffice`; no celular também):

- login e painel inicial;
- pedidos e check-in;
- cadastro de regiões, categorias, locais, atividades, roteiros, embarques, ofertas e operadores (parceiros);
- avisos com envio de push;
- condições do mar, mensagens, perguntas frequentes e contatos;
- biblioteca de mídia, com recorte por ponto focal;
- usuários e papéis, configurações e estatísticas;
- status em todos os itens (rascunho, agendado, publicado, arquivado), com histórico e pré-visualização.

**Papéis no Backoffice:** `admin` (tudo), `editor` (conteúdo e notificações), `seguranca` (avisos e condições do mar) e `leitor` (só consulta).

### Como funciona a tradução hoje

- O dicionário `TR` (`{en:{...}, es:{...}}`, cerca de 1.200 frases) tem como chave o texto em português, com os números trocados por `#`.
- Um `MutationObserver` traduz o texto da tela do app no momento em que ela é montada. O Backoffice continua só em português.
- Datas usam `toLocale*(LOC())`.
- Nomes próprios (praias, bairros, ruas) não são traduzidos.
- **Na reescrita, o recomendado é:** usar uma biblioteca de i18n (i18next, next-intl ou similar) para a interface. Para o conteúdo, criar campos por idioma no banco (`nome_en`, `descricao_es` etc.), editáveis no Backoffice. Os textos do dicionário atual podem ser usados como ponto de partida.

## 4. O que é SIMULADO e precisa ser construído

| Item | Hoje | O que precisa |
|---|---|---|
| Dados | `localStorage` de cada aparelho | Banco de dados e API. O Backoffice publica e o app lê. |
| Fotos do Backoffice | Ficam no navegador | Armazenamento em nuvem com CDN e redimensionamento. |
| Login do Backoffice | Aceita qualquer senha | Autenticação real com papéis (admin, editor, seguranca, leitor). |
| Pagamento | "Pagamento aprovado" simulado | Gateway (Mercado Pago, Asaas ou Pagar.me), de preferência com **split** para o parceiro. O operador já tem o campo `comissao`. Também é preciso webhook de confirmação e reembolso. |
| Pedidos e voucher | Gerados no navegador | Gravar no banco, enviar e-mail ou WhatsApp ao comprador e ao parceiro, e fazer o check-in por código. |
| Push de avisos | Simulado | Web Push (service worker), com segmentação por região. |
| Condições do mar no Backoffice | Valores de exemplo | Puxar da API de tempo e permitir ajuste manual. |

## 5. Modelo de dados

O arquivo completo, com exemplos, está em `data/seed.json`. Todos os itens editáveis têm `status` (`rascunho`, `publicado`, `arquivado`), `updatedAt` e, quando cabe, `publicarEm` para agendamento.

| Coleção | Qtde (exemplo) | Campos principais |
|---|---|---|
| regions | 4 | id, nome, curto, resumo, descricao, img, ordem |
| categories | 12 | id, nome, curto, descricao, icone, img, ordem |
| places | 66 | id, nome, regiao, categorias[], resumo, descricao, lat, lng, img, fotos[], acesso, dificuldade, duracao, melhorEpoca, cuidados, atributos, destaque, **banho / banhoObs** (balneabilidade IMA) |
| activities | 13 | id, nome, curto, icone, img, fotos[], resumo, descricao, duracao, nivel, publico, onde, embarques[], passos, levar, seguranca, melhorEpoca |
| routes | 9 | id, nome, regiao, periodo, duracao, nivel, img, paradas[{local, nota}] |
| operators | 5 | id, nome, tipo, cadastur, contato, comissao, **atividades[]**, **cursos**, **habilitacao** (escolas náuticas) |
| offers | 9 | id, tipo (passeio/lancha), nome, atividade, operador, embarque, preco, precoCrianca, precoDia, duracao, horarios, capacidade, inclui, naoInclui, regras, encontro, destaque, img, fotos[] |
| orders | 10 | id, code, offer, data, hora, ad (adultos), cr (crianças), total, metodo (pix/cartão), status, nome, email, tel, cpf, createdAt, per |
| embarques | 6 | id, nome, tipo, regiao, lat, lng, horario, destinos, obs |
| notices | 5 | id, titulo, texto, nivel (info/atencao/perigo), regiao, local, validoAte, pushSent |
| messages, faq, contacts | — | mensagens do app, perguntas frequentes, contatos recebidos |
| users | 4 | id, nome, email, papel, ultimo, convite |
| settings | — | emergencia, limites, privacidade |
| conditions | por região | ondas, periodo, vento, dir, rajada, agua, ar, ceu |

Regras de negócio importantes:

- **"Destaques" mostra só ofertas pagas.** No Explorar, os grupos pagos aparecem primeiro.
- **A Baía Norte nunca é recomendada para banho**, porque não é própria segundo o IMA.
- **As "Praias do dia"** são calculadas por `bestBeaches()`:
  - leva em conta a direção e a força do vento em relação à orientação de cada praia (tabela `FACE`), a chuva prevista e as ondas;
  - praias de baía interna levam penalidade.
- **A compra fica bloqueada** quando o mar está ruim (`seaBlocked`) ou quando acabam as vagas (`seatsLeft`).

### Escolas náuticas

Escola náutica é um **tipo de parceiro**, não uma categoria de lugar. O turista escolhe "quero aprender kite" e vê, na página da atividade, as escolas que dão essa aula.

- **No Backoffice (Parceiros):** tipo "Escola náutica", campo **Dá aula de** (atividades) e campo **Aulas e cursos oferecidos** (ex.: aula experimental, curso completo, Arrais Amador).
- **No app:** a página da atividade mostra a seção **"Escolas parceiras"** com as escolas publicadas ligadas a ela (`schoolsFor`). Sem escola cadastrada, a seção não aparece.
- **Venda:** aula experimental com preço e horário fixos pode virar oferta (`offers`) como os passeios, com a escola como operador. Cursos longos ficam só como informação, com contato direto.
- **No site:** o mesmo cadastro alimenta o interesse "Aulas com instrutor" e a seção de escolas na página da experiência.
- **Habilitação náutica (CHA).** A página "Aulas com instrutor" explica Motonauta, Arrais-Amador, Mestre e Capitão-Amador e como tirar em Florianópolis: aulas práticas em escola cadastrada na Capitania, com mínimo de 6 h para Arrais e 3 h para Motonauta, depois prova escrita na Capitania dos Portos de SC. Tem links para a lista oficial de escolas cadastradas e para o passo a passo da Marinha. O campo **Forma para habilitação náutica** (`habilitacao`) no cadastro da escola faz ela aparecer em "Escolas parceiras que formam para habilitação". Os textos foram conferidos no site da Marinha em dezembro de 2026; revisar quando a NORMAM-211 ou NORMAM-212 mudar.
- **Nenhuma escola real cadastrada ainda.** Cadastrar só escolas confirmadas, com Cadastur e, para habilitação, cadastradas na Capitania.

## 6. Integrações

- **Vento:** MET Norway (gratuito, uso comercial permitido, CC BY 4.0), pela API Navega em `GET /api/weather/floripa` (guarda 3 h, como pedem os termos do MET).
- **Ondas:** NOAA WaveWatch III pelo servidor ERDDAP do PacIOOS (gratuito, uso e redistribuição livres), no mesmo `GET /api/weather/floripa`. Grade de 0,5° (mar aberto perto de cada região). Servidor acadêmico, sem garantia: se cair, o site usa os dados de exemplo.
  - ⚠️ O plano gratuito **não permite uso comercial**. É preciso contratar o plano pago ou fazer a chamada pelo servidor com cache.
- **Balneabilidade IMA-SC** (balneabilidade.ima.sc.gov.br): hoje a atualização é manual (`banhoData`, campo `banho` de cada praia).
  - O ideal é ter um campo no Backoffice para isso, ou importar automaticamente toda semana.
- **Google Maps:** só links de "Como chegar". Não usa API.
- **Google Fonts:** Poppins.

## 7. Antes de ir ao ar (checklist)

- [ ] Tirar a barra do protótipo e o atalho público para o Backoffice. O Backoffice deve ir para um subdomínio ou rota protegida por login.
- [ ] Criar o service worker, para funcionar offline e para o push.
- [ ] Corrigir o `theme_color` do manifest para `#06265A`.
- [ ] Tirar o `noindex`, corrigir o texto de prévia (og:description diz "Teste o protótipo") e criar sitemap.
- [ ] Completar a Política de Privacidade e os Termos (LGPD) com razão social, CNPJ e e-mail do encarregado. O app coleta nome, e-mail, telefone e CPF no checkout.
- [ ] Trocar o conteúdo de exemplo: cerca de 30 textos marcados "exemplo", parceiros e preços fictícios, telefones `(48) 0000-000x`.
- [ ] Otimizar imagens. O `logo-full.png` tem 540 KB e o `splash.jpg` tem 420 KB. Usar WebP/AVIF e tamanhos responsivos.
- [ ] Configurar domínio próprio e HTTPS.

## 8. Marca

- **Cores:**
  - navy `#06265A`
  - teal `#0B7F96` / `#0E94AD`
  - amarelo `#F9BC0B`
  - fundo `#F4F6F8`
- **Fonte:** Poppins (400, 500, 600, 700).
- **Logo e ícones do app:** pasta `marca/`. Tem o logo completo, o símbolo em SVG e PNG (normal e branco) e os ícones 512, 192, apple-touch e favicon.
- **Wordmark do cabeçalho:** "NAUTIS" em cima e "FLORIPA" embaixo, espaçado, igual ao logo oficial.

## 9. Pendências do lado do cliente

- Fotos e dados reais dos parceiros. Serão enviados pelo Backoffice.
- Fotos de licença livre para os lugares gratuitos, hoje com fotos repetidas. Usar o Wikimedia Commons, com crédito.
- Contas a criar: gateway de pagamento no CNPJ, plano comercial da Open-Meteo e domínio.

## 10. Site comercial: mesmo servidor do app

O site (`evandrovolante/nautis-floripa-site`) apresenta Florianópolis pelo mar por região e por interesse e gera contatos pelo WhatsApp. Ele **não tem servidor próprio**: deve usar o mesmo banco de dados e a mesma API do app e do Backoffice.

- **Um só cadastro.** Lugares, fotos, roteiros, pontos de embarque, parceiros e ofertas são cadastrados uma vez no Backoffice e aparecem no app e no site. Projetem a API pensando nos dois.
- **Os mesmos códigos.** O site já usa os mesmos ids do app (`regions`, `categories`, `places`, `activities`, `routes`, `embarques`). Hoje lê esse conteúdo do arquivo `js/data.js`, gerado a partir de `data/seed.json` deste repositório. A correspondência campo a campo está na seção 4 do documento do site.
- **Só o que está publicado.** O site deve ler apenas itens com `status = publicado`, respeitando o agendamento (`publicarEm`), igual ao app.
- **Os mesmos pedidos.** Quando o pagamento for implementado, uma reserva feita pelo site ou pelo app grava no mesmo pedido, com o mesmo gateway, split, voucher e check-in, e com as mesmas regras de mar ruim (`seaBlocked`) e de vagas (`seatsLeft`).
- **Fotos.** O mesmo armazenamento com CDN serve app e site. O site usa dois tamanhos: cerca de 1400 px para detalhes e 720 px para cartões.
- **Acesso público e seguro.** A API de leitura do site é pública e só de leitura. Cadastro e pedidos exigem autenticação.
- **Lançamento.** O site leva ao app pelo botão "Abrir o app" e por um QR code. Publiquem o site junto com o app, ou depois dele, e só com o app já sem conteúdo de demonstração.

