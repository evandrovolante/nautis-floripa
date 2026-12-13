# Segurança e jurídico — Nautis Floripa — guia/protótipo (Netlify, pasta site/)

Última revisão: 13/12/2026 (Claude). Pendências abertas: **13**.

> Regra deste repositório: a cada tarefa, conferir esta lista. Se algo estiver ⚠️ ou se a mudança criar um item novo (login, pagamento, coleta de dados, analytics, IA, upload), avisar o Evandro no fim da resposta e atualizar este arquivo.
> **Responsável pelas correções:** time da software house. O Claude confere a lista e avisa o Evandro sobre o que falta, mas só corrige quando o Evandro pedir.

## Status deste projeto

| # | Status | Situação |
|---|---|---|
| A1 | ⚠️ | O painel de administração dentro de site/index.html é protótipo no navegador (dados no localStorage), sem login real: não usar com dados reais nem publicar como sistema final. |
| A2 | ➖ | Sem servidor/banco ainda. |
| A3 | ✅ | Nenhuma chave secreta encontrada no Git. |
| A4 | ➖ | Sem venda real. |
| A5 | ➖ | Sem pagamento. |
| A6 | ➖ | — |
| A7 | ➖ | — |
| A8 | ⚠️ | Ao criar o sistema real: papel definido só pelo servidor. |
| A9 | ⚠️ | Ao criar o sistema real: login com limite e 2 etapas (como o próprio protótipo indica). |
| A10 | ➖ | — |
| A11 | ⚠️ | Revisar uso de innerHTML com dados digitados no painel. |
| A12 | ✅ | Sem senhas no repositório. |
| A13 | ⚠️ | netlify.toml só tem cache: adicionar CSP, nosniff, frame-ancestors. |
| A14 | ➖ | — |
| A15 | ⚠️ | Formulários públicos sem anti-robô. |
| A16 | ➖ | — |
| A17 | ➖ | Sem dependências de build. |
| B1 | ⚠️ | Sem Política de Privacidade. |
| B2 | ⚠️ | Sem Termos de Uso. |
| B3 | ⚠️ | Explicar o que fica no navegador (idioma, modo protótipo). |
| B4 | ➖ | Sem analytics. |
| B5 | ⚠️ | Sem dados da empresa no rodapé. |
| B6 | ➖ | — |
| B7 | ➖ | — |
| B8 | ⚠️ | Se vender passeios: política de cancelamento e reembolso (CDC, 7 dias). |
| B9 | ➖ | — |
| B10 | ⚠️ | Confirmar que parceiros/passeios de exemplo estão marcados como exemplo. |
| B11 | ⚠️ | Textos jurídicos a criar e revisar. |

## Pendências abertas

- [ ] **A1** — O painel de administração dentro de site/index.html é protótipo no navegador (dados no localStorage), sem login real: não usar com dados reais nem publicar como sistema final.
- [ ] **A8** — Ao criar o sistema real: papel definido só pelo servidor.
- [ ] **A9** — Ao criar o sistema real: login com limite e 2 etapas (como o próprio protótipo indica).
- [ ] **A11** — Revisar uso de innerHTML com dados digitados no painel.
- [ ] **A13** — netlify.toml só tem cache: adicionar CSP, nosniff, frame-ancestors.
- [ ] **A15** — Formulários públicos sem anti-robô.
- [ ] **B1** — Sem Política de Privacidade.
- [ ] **B2** — Sem Termos de Uso.
- [ ] **B3** — Explicar o que fica no navegador (idioma, modo protótipo).
- [ ] **B5** — Sem dados da empresa no rodapé.
- [ ] **B8** — Se vender passeios: política de cancelamento e reembolso (CDC, 7 dias).
- [ ] **B10** — Confirmar que parceiros/passeios de exemplo estão marcados como exemplo.
- [ ] **B11** — Textos jurídicos a criar e revisar.

## Checklist padrão (vale para todos os projetos)

Legenda: ✅ ok · ⚠️ falta / precisa de ação · ➖ não se aplica hoje (rever quando mudar)

### A. Segurança — o que um atacante testa
| # | Item | Como verificar |
|---|---|---|
| A1 | Área administrativa só abre com login; contas novas nascem sem permissão | Acessar `/admin` (ou equivalente) deslogado e com conta nova |
| A2 | Trocar o ID na URL ou na requisição não dá acesso a dados de outra pessoa | Regra de acesso no servidor/banco (RLS, checagem por dono), não só na tela |
| A3 | Nenhuma chave secreta no navegador nem no Git (só chaves públicas) | `git grep` por service_role, sk_live, secret, token, senha; `.env` no `.gitignore` |
| A4 | Preço, valor, estoque e quantidades validados no servidor (nada negativo, nada vindo da tela) | Constraints no banco + validação na API |
| A5 | Pagamento só é confirmado pelo servidor (webhook do provedor), nunca pela tela | Testar "Pix pago" falso |
| A6 | Cupom/benefício com limite de uso validado no servidor | Usar o mesmo cupom várias vezes |
| A7 | Plano premium/destaque só liberado pelo servidor após pagamento ou pela equipe | Tentar marcar destaque como usuário comum |
| A8 | Ninguém vira admin pelo cadastro (papel definido só pelo servidor/admin) | Enviar `role=admin` no cadastro |
| A9 | Login com limite de tentativas, senha mínima e recuperação segura | Provedor de auth com rate limit |
| A10 | Recursos de IA não obedecem "ignore as regras" e não acessam dados que o usuário não poderia ver | Testes de prompt injection |
| A11 | Texto digitado pelo usuário nunca vira código (XSS) | Cadastrar `<script>` em nome/descrição; usar textContent/escape; CSP |
| A12 | Senhas e chaves fora do GitHub; senhas padrão trocadas em produção | Revisar configs, docker-compose, valores default |
| A13 | Cabeçalhos de segurança (CSP, nosniff, frame-ancestors, referrer) | `_headers` / config do servidor |
| A14 | Uploads limitados por tipo e tamanho, e só no espaço do dono | Políticas do storage |
| A15 | Proteção anti-robô em cadastro e formulários públicos | Captcha/Turnstile ou honeypot |
| A16 | Backup do banco e plano de recuperação | Backup automático ou rotina semanal |
| A17 | Dependências sem vulnerabilidades conhecidas | `npm audit` / `pip-audit` |

### B. Jurídico — para não levar processo (LGPD / CDC)
| # | Item | Observação |
|---|---|---|
| B1 | Política de Privacidade (LGPD) publicada e linkada no rodapé | Dados coletados, finalidade, direitos, encarregado (DPO) |
| B2 | Termos de Uso publicados, com aceite registrado (versão + data) | Aceite obrigatório no cadastro |
| B3 | Política de cookies (pode estar dentro da Privacidade) | Listar o que é guardado no navegador |
| B4 | Banner de cookies com opção de recusar | Obrigatório quando houver analytics, pixel ou publicidade |
| B5 | Dados da empresa no rodapé: razão social, CNPJ, endereço, e-mail | Decreto 7.962/2013 para quem vende online |
| B6 | Preço e renovação de assinaturas claros antes de pagar | Quando houver cobrança recorrente |
| B7 | Cancelamento visível e fácil | Mesmo canal em que contratou |
| B8 | Perguntas frequentes / política de reembolso e arrependimento (7 dias) | CDC art. 49 |
| B9 | Consentimento separado para comunicações de marketing | Opcional, nunca pré-marcado |
| B10 | Conteúdo de exemplo/fictício sempre marcado como tal | Nunca apresentar empresa ou contato falso como real |
| B11 | Textos jurídicos revisados por advogado | Antes do lançamento |
