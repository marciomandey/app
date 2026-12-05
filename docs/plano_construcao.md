# Plano de construção do App — por etapas

Decisões de 2026-11-17 (dec. 243, 273 e 274): a construção é dividida em **etapas**, e cada etapa termina com **uso real**.
A empresa piloto é a **Mandey (empresa 1)** (dec. 258). No fim da parte 1A da etapa 1 (dec. 555) a piloto já usa o sistema — cadastros, estoque,
orçamento, pedido completo e financeiro básico —, **só com documentos gerenciais** (sem nota fiscal), e a virada pode ser em
qualquer dia (dec. 260). Até a etapa 5, as notas fiscais da piloto continuam no emissor atual (digitadas nele; o emissor não
importa arquivo, dec. 297) e as vendas de balcão são lançadas como pedido com faturamento gerencial (dec. 272); a tela de venda
direta do balcão entra na etapa 5, com a NFC-e (dec. 274). Cada módulo é **ligado por empresa** (dec. 249), para implantar aos poucos.

Cada tarefa é pequena o bastante para uma sessão do Claude Code (de algumas horas a 1–2 dias).
Ordem: de cima para baixo, dentro de cada etapa. Ao concluir, marque `[x]` e registre a data.
`(dec. N)` indica a decisão do dono que a tarefa atende (ver `docs/rastreabilidade.md`).

**Definição de pronto (vale para toda tarefa):** código seguindo o `CLAUDE.md` e `docs/arquitetura.md` ·
testes da tarefa escritos e passando (`pytest`, com cobertura mínima de 90% nos `services.py`) · `ruff` e `mypy` sem erros ·
telas dentro das metas de tempo · migrações criadas · `/conferir` passando · apontamentos do revisor corrigidos ou explicados no pull request · pull request aberto · tela testada pelo dono na
cópia de revisão e merge feito por ele.

**Definição de pronto da etapa:** todas as tarefas prontas · **teste de fluxo completo** da etapa (descrito no fim dela)
passando · etapa publicada em homologação e aprovada pelo dono · só então vai para produção.

## Como trabalhar com o Claude Code (dec. 491, 552)

O dono aprova **por bloco**, não por tarefa. **Bloco** é cada subtítulo da etapa (na etapa 1, Estoque e Entrada de mercadoria
formam um bloco só, e a parte 1B é outro); etapa sem subtítulo é um bloco só ou, com mais de 8 tarefas, blocos de até 8, na ordem.
Os comandos ficam em `.claude/commands/`.

1. **Plano do bloco:** `/bloco Fundação`, por exemplo. O Claude Code lê as especificações e o protótipo e abre um pull request só
   com o plano (`docs/blocos/`): models, telas, regras e testes de cada tarefa e, no topo, as dúvidas. O dono responde as dúvidas e
   faz o merge, que é a aprovação do bloco inteiro.
2. **Tarefas:** `/executar-bloco Fundação` faz as tarefas do bloco em série, cada uma num subagente, com a conversa limpa
   (dec. 559); para uma tarefa só, `/tarefa 1.1`. Em cada tarefa, o Claude Code roda o `/conferir` (testes, ruff, mypy, cobertura,
   consultas das listagens e conferência da documentação), marca a tarefa aqui, faz o commit, passa pelo **revisor automático**
   (dec. 560) e abre o pull request, sem pedir. Enquanto a tarefa anterior não tem merge, a seguinte nasce do branch dela, com no máximo 3 pull requests
   abertos. Ele para e pergunta só quando a dúvida muda regra de negócio, regra fiscal, multiempresa, permissões ou dependências.
3. **Revisão:** o dono testa a tela na **cópia de revisão** (`scripts/revisar.sh`, tarefa 1.1), revisa a diferença no GitHub
   (também pelo celular), a começar pelos apontamentos do revisor, e faz o merge com **merge commit**; o branch é apagado sozinho, e o pull request seguinte passa a apontar
   para a `main`.
4. **Sugestões:** as ideias que surgem nas tarefas vão para `docs/sugestoes.md`, que o dono lê e responde uma vez por semana.

O Claude Code nunca faz merge, push na `main` nem force push. Depois do merge, a publicação em homologação é automática
(arquitetura, seção 8).

---

## Etapa 0 — Infraestrutura e preparação (antes da etapa 1, dec. 244)

O dono executa as tarefas no servidor como `admin`, com passo a passo; o Claude Code (usuário `dev`) escreve os scripts e
arquivos de configuração, mas **não os executa** em homologação nem em produção (`docs/arquitetura.md`, seção 6).

- [ ] **0.1** Contratar o VPS **Hostinger KVM 4** (dec. 523; passo a passo das tarefas 0.1 a 0.6 em `docs/guia_servidor_etapa0.md`,
  dec. 547): Ubuntu 24.04 LTS puro, data center no Brasil, **4 vCPU, 16 GB de
  memória e 200 GB NVMe** (arquitetura 6.1, dec. 252); endereço **app.mandey.com.br** (o Cloudflare entra no fim,
  na tarefa 10.2, dec. 551).
  *Pronto:* acesso como `admin` por SSH com chave; o root só cria o `admin`, pela senha (dec. 571).
- [ ] **0.2** Preparar o servidor: firewall (22, 80, 443), SSH só por chave e sem root, **root travado** (só o `admin` e o `dev`
  entram no servidor, dec. 571), fail2ban, atualizações automáticas, Docker do sistema. *Pronto:* checklist de segurança conferido.
- [ ] **0.3** Criar o usuário `dev` isolado: sem sudo, fora do grupo `docker`, **Docker rootless**, chave SSH e chave do GitHub
  próprias (o limite de CPU e memória é ativado na tarefa 1.42). *Pronto:* como `dev`, `docker ps` não lista nenhum container do sistema.
- [ ] **0.4** Ambiente de desenvolvimento: VS Code com Remote-SSH conectado como `dev`, Git, GitHub CLI (`gh`), Claude Code
  (Max recomendado, dec. 553) e `tmux` instalados para `dev`. *Pronto:* `docker`, `git`, `gh` e `claude` respondem `--version` na sessão
  do `dev`.
- [ ] **0.5** Pasta `/home/dev/projetos/app` com `git init` e o pacote da documentação (`CLAUDE.md`, `docs/`, `prototipos/`, `.claude/`
  e `.githooks/`); sessão de trabalho no `tmux` com o **Remote Control**, ligada ao app Claude do celular (dec. 558). *Pronto:* `/memory`
  no Claude Code mostra o `CLAUDE.md`; os comandos `/bloco`, `/executar-bloco`, `/tarefa` e `/conferir` aparecem (dec. 552, 559, 560);
  a sessão aparece no app Claude do celular, com os avisos ligados.
- [ ] **0.6** Repositório privado no GitHub e primeiro push; merge só por merge commit, branch apagado depois do merge, token do
  `gh` e trava de push na `main` (`.githooks/`, dec. 552). *Pronto:* código visível no GitHub; `gh pr list` responde; push na `main`
  recusado.
- [ ] **0.7** Pilhas de **homologação** e **produção** (Caddy com HTTPS, web, db, redis, worker e beat), faixa "HOMOLOGAÇÃO",
  limites de recursos da homologação e publicação pelo GitHub Actions com o usuário `deploy`, no início com uma página provisória
  (a aplicação entra no ar com a tarefa 1.1). *Pronto:* os dois endereços abrem com HTTPS.
- [ ] **0.8** **Backup:** diário (banco e arquivos) e **contínuo do banco, com cópia a cada 15 minutos** (dec. 245), criptografado,
  com cópia automática no Google Drive e retenção de 7 diários, 4 semanais e 12 mensais (dec. 435); arquivos (anexos e fotos)
  copiados de forma incremental; alerta de falha.
  *Pronto:* restauração a partir do Drive testada, inclusive para um horário escolhido.
- [ ] **0.9** Rotina manual `atualizar_homologacao` (arquitetura, 6.7). *Pronto:* homologação com os dados do último backup, CPF, telefones e e-mails mascarados e integrações e Telegram neutralizados (dec. 434).
- [ ] **0.10** **Monitor externo** de disponibilidade (dec. 246) e alertas de disco cheio e de backup. *Pronto:* derrubar o `web`
  da homologação gera alerta por e-mail e pelo Telegram (dec. 480).
- [ ] **0.11** Conferir o isolamento com os três ambientes no ar. *Pronto:* como `dev`, não é possível listar containers, ler
  volumes, backups ou `.env` de homologação e produção, nem conectar ao banco e ao Redis deles (nenhuma porta publicada no
  servidor).
- [ ] **0.12** Providências do dono, em paralelo: pedir o acesso à **API do Inter** de cada empresa (certificado e credenciais de
  teste), para a etapa 3; e-mail do App na **Hostinger** (usuário próprio; SPF, DKIM e DMARC no domínio, dec. 363); robô do Telegram do sistema (dec. 355);
  conta Google para o backup (espaço para cerca de 20 GB de fotos por ano, além do banco); reunir os dados
  da piloto (usuários e perfis, contas bancárias, plano de contas atual).
- [ ] **0.13** **Script de reconstrução do servidor** (arquitetura, 6.6): VPS novo preparado e backup restaurado em até 4 horas.
  *Pronto:* reconstrução testada uma vez num VPS temporário.
- [ ] **0.14** **Modelo de dados da etapa 1** (diagrama em Mermaid em `docs/modelo_dados_etapa1.md`), feito com o Claude Code a partir
  das especificações e revisado pelo dono antes da tarefa 1.1. Pode ser feito em paralelo à infraestrutura. Rascunho feito em
  2026-11-29 (dec. 547), aguardando a revisão do dono.
- [ ] **0.15** **Protótipo navegável** das telas principais da etapa 1 (dec. 282): orçamento e pedido (com várias formas de pagamento),
  entrada de mercadoria, baixa de títulos e listagens — HTML estático com Tailwind e daisyUI no tema da marca aprovado (`docs/identidade_visual.md`, dec. 517, a partir de
  `docs/marca/exemplo_tela_pedido.html`) em `prototipos/`, sem banco —, validado
  com os usuários da Mandey; os ajustes voltam para as especificações. Rascunho feito em 2026-11-29 (dec. 547) e ampliado para as
  16 telas do menu (contas a pagar, encontro de contas, caixa, liberações, cliente, produto, Kardex, balancete, configurações e
  relatório), aguardando a validação.

**Marco M0:** servidor pronto, três ambientes isolados, backup contínuo testado.

## Etapa 1 — Fundação, cadastros, estoque, orçamento e pedido, financeiro básico e contabilidade (piloto Mandey em uso)

Especificações: `docs/arquitetura.md`, `11_configuracoes.md`, `01_cadastro_pessoas.md`, `02_produtos.md`, `05_estoque.md`,
`06_compras.md` (entrada simples), `04_vendas.md` (seção 0), `03_financeiro.md`, `16_contabilidade.md`, `13_implantacao.md`, `docs/requisitos_nao_funcionais.md`.

**Duas partes** (dec. 555): a **1A** (tarefas 1.1 a 1.42) tem o essencial para a virada da Mandey; a **1B** (tarefas 1.43 a 1.50)
vem logo depois da virada, antes da etapa 2, com o que facilita o dia a dia sem segurar a virada. Nada sai do escopo: muda só a
ordem. Os **recursos entre empresas** ficam para a tarefa 10.0, antes da segunda empresa (dec. 554).

**Homologação por blocos** (dec. 283): ao fim de cada bloco (fundação e cadastros; financeiro; estoque e entrada; orçamento, pedido e contabilidade; parte 1B),
a versão vai para a homologação e os usuários-chave testam com o **usuário de teste `mandey`**, enquanto o próximo bloco é construído.
Cada bloco vem com um **roteiro de homologação** (dec. 548) em `docs/homologacao/`: o que testar, passo a passo, o resultado
esperado e espaço para anotar o problema, tirado dos testes da especificação.

**Escopo fechado** (dec. 515): a etapa 1 só muda por erro ou por necessidade da piloto; ideia nova vai para a etapa do módulo ou
para a etapa 11.

### Fundação
- [ ] **1.1** Projeto Django + Docker Compose + settings por ambiente + `.env.example` + pytest (rápido: banco de teste reaproveitado, hash de senha rápido nos testes e `pytest-xdist`, dec. 563) + ruff + **Celery e Redis**
  (worker e beat, dec. 248); os **hooks do Claude Code**, que já vêm em `.claude/` (ruff a cada arquivo editado e testes rápidos ao
  encerrar a resposta, dec. 545), passam a rodar; **cópia de revisão** (`scripts/revisar.sh <branch>`: o branch do pull request numa
  segunda pasta, com banco próprio e porta 8001, dec. 552). *Pronto:* `docker compose up` abre a página inicial; `pytest` roda; uma
  tarefa de teste do Celery executa; a cópia de revisão abre outro branch sem mexer no desenvolvimento.
- [ ] **1.2** App Django `core` com **modelo de usuário customizado** (login por e-mail) na primeira migração. *Pronto:* criar superusuário e entrar no admin.
- [ ] **1.3** Model `Empresa`, abstratos `ModeloBase`, `CompartilhadoModel`, `EmpresaModel` (não existe Grupo) e **módulos ligados
  por empresa** (dec. 249). *Pronto:* teste que falha se um model de negócio não herdar de um dos dois; módulo desligado some do
  menu e as telas dele recusam acesso.
- [ ] **1.4** Contexto multiempresa: `EmpresaAtivaMiddleware`, `contextvars`, managers com filtro automático e fail-closed, manager
  `todos`. *Pronto:* testes de isolamento entre empresas passando.
- [ ] **1.5** Usuário atual no contexto + `criado_por`/`atualizado_por` + `django-simple-history`. *Pronto:* alteração registra quem e quando.
- [ ] **1.6** `Perfil`, perfis do usuário (um ou mais, **os mesmos em todas as empresas**), `UsuarioEmpresa` (com ou sem acesso),
  backend de permissão pela união dos perfis, `@requer_permissao`, **permissões especiais e perfis padrão** de `docs/permissoes.md`.
  *Pronto:* usuário com dois perfis soma as permissões; sem acesso à empresa, nada aparece; **teste de cobertura de telas** criado
  (arquitetura 2.6), que passa a valer para todas as tarefas.
- [ ] **1.7** Login, logout, troca e recuperação de senha (mínimo de 8 caracteres, criada pelo próprio usuário por link, dec. 377; não repete as 2 últimas, dec. 155; sessão de 30 minutos, dec. 378), bloqueio por tentativas, **log de
  acesso** de 90 dias (dec. 156), entrada direta na empresa padrão e seletor de empresa. *Pronto:* fluxo testado com 2 empresas.
- [ ] **1.8** Layout base, **a partir do HTML do protótipo aprovado** (`prototipos/`, dec. 557): Tailwind + daisyUI (standalone) com o tema da marca, logo (sem o nome abaixo da marca, dec. 518), favicon e ícones
  (`docs/identidade_visual.md`, dec. 516), HTMX, Alpine, **menu lateral recolhível** com ícone e texto (dec. 522), por permissão e por módulo ligado, seletor de empresa com a cor da empresa (dec. 442), faixa do ambiente (dec. 371) e
  toasts; a busca global, os favoritos e as telas recentes ficam para a tarefa 1.43 (dec. 555).
- [ ] **1.9** Componentes reutilizáveis, a partir do protótipo (dec. 557): tabela com filtro, ordenação e paginação, totais e ações na
  linha (dec. 443), formulário com erros, modal de confirmação, badge, máscaras, área de upload, tela de histórico, **atalhos de
  teclado padrão** (dec. 281) e a **tela genérica de tabela simples** (listagem e formulário montados a partir do model, dec. 556);
  colunas e filtros salvos ficam para a tarefa 1.43. *Pronto:* página de demonstração usando todos.
- [ ] **1.10** `Sequencia` (códigos sem repetição, com `select_for_update`) e o **componente de relatório** (dec. 561), usado por
  todos os relatórios: cada relatório é uma configuração (consulta, colunas, filtros, agrupamento com subtotais e totais), com tela
  paginada, exportação em **XLSX** (números, datas e totais como valores do Excel) e PDF, os pesados em segundo plano e as colunas
  de custo, margem e resultado pelas opções do usuário. *Pronto:* teste com chamadas concorrentes; relatório de demonstração
  exportado em XLSX e PDF.
- [ ] **1.11** Telas do administrador: empresas (contador como pessoa ligada à empresa, dec. 365, e Responsável legal, dec. 161; cor da empresa, dec. 442; regime de IBS/CBS por semestre, dec. 300),
  usuários (com a marcação de aprovador de liberações, dec. 353), perfis e módulos por empresa (o painel do administrador é da
  tarefa 1.45).
- [ ] **1.12** Parâmetros gerais e por empresa (valor geral sobrescrito por empresa, exportar e importar, dec. 354); **alíquota do Simples mês a mês**, por competência, com as partes do ICMS, da CBS e do IBS (dec. 530, 534), com os padrões de `docs/parametros.md`; **feriados e dia útil** (dec. 153);
  **trava de movimentação** (dec. 154); e-mail por empresa e função, pela Hostinger, com modelos editáveis (dec. 160, 363, 380). *Pronto:* service único da trava e do dia útil testados.
- [ ] **1.13** Auditoria de ações sensíveis (a consulta geral é da tarefa 1.45), **central de notificações** (sino e e-mail, na hora
  ou em resumo, dec. 356, 448), **liberação por outro usuário** (sino ou código, dec. 353; o Telegram entra na tarefa 1.44, dec. 555),
  **tela de rotinas agendadas** (`docs/rotinas.md`) e **eventos de
  negócio** (`core/eventos.py`, arquitetura 2.8). *Pronto:* evento tratado na mesma transação desfaz tudo quando falha; o tratado
  depois da gravação não roda se a transação falhar.
- [ ] **1.14** Comandos `seed_demo` e `seed_volume` (requisitos não funcionais), também usados pela cópia de revisão; GitHub Actions com testes, ruff, mypy, cobertura mínima de 90% nos `services.py` (dec. 489), `check --deploy` e a conferência da documentação (`docs/ferramentas/conferir_docs.py`),
  publicando em homologação só o merge de pull request (push direto na `main` não é publicado e avisa o dono; a conta do GitHub é
  gratuita, dec. 564); alertas do Dependabot ligados; **Playwright no CI** (dec. 303), usado nos testes de navegador
  da baixa (1.26), do caixa (1.27) e do pedido até o faturamento (1.37); usuário de teste `mandey` na homologação (dec. 283). *Pronto:* CI verde.

**Marco M1:** login multiempresa, permissões, isolamento, parâmetros e trava testados.

### Cadastros
- [ ] **1.15** Tabelas auxiliares, na tela genérica da tarefa 1.9 (dec. 556; tela própria só para as com sub-tabela ou dados por empresa): Segmento (com tabela e condição padrão, dec. 163), Setor, TipoEndereco, Rota (mínima), UnidadeMedida,
  Marca (= fabricante, dec. 165), CondicaoPagamento com parcelas, FormaPagamento (ativa e conta sugerida por empresa).
- [ ] **1.16** Pessoa: dados, papéis, segmentos, dados fiscais (com o "compra para": revenda ou uso e consumo, dec. 537), CPF/CNPJ/IE, código único a partir de **100001** (`codigo_pessoa_inicial`, dec. 307, 308);
  **consulta de CNPJ** com situação na
  Receita, **sócios** e aviso de sócio em comum (dec. 507), e reconsulta a cada 90 dias (dec. 485); esfera do órgão público pela
  natureza jurídica (dec. 537); cliente padrão **"Consumidor não identificado"** para o balcão; listagem com filtros, exportação (com permissão, dec. 301) e impressão; indicador **pronto para nota** (dec. 499).
- [ ] **1.17** Contatos (cópia do pedido por e-mail, dec. 131; quem recebe NF-e e boletos), **contas bancárias e chaves Pix**
  (aprovação e 24 horas de carência no fornecedor, dec. 428), **lembrete de venda** (dec. 362), endereços (CEP, principal, local, contato, link e **latitude e
  longitude com ajuste no Maps**, dec. 130) e datas especiais com aniversário automático.
- [ ] **1.18** Aba Financeiro: limite (**cliente novo nasce com limite zero**, dec. 256), Serasa, status, bloqueio por atraso, tabela,
  condição, tipo de nota, formas de pagamento autorizadas (dec. 128), motivo obrigatório em limite e desbloqueio (dec. 167);
  **grupo econômico** com limite global, bloqueio do grupo e alerta de 80% (dec. 125, 147, 168).
- [ ] **1.19** Anexos (drive da pessoa, confidencial — dec. 171, documento que bloqueia compra — dec. 170) e tela "Documentos a vencer".
- [ ] **1.20** Vendedores, representantes e televendas; aba Comercial (carteira, rota, sequência, dia de visita, janela de recebimento —
  dec. 221, entrega só com pagamento — dec. 225); opções "vê custo", "vê margem" e "vê resultado"; transportadoras, veículos e
  motoristas com validades (dec. 197, 198).
- [ ] **1.21** Produtos: grupos pai e filho com margem mínima, comissão, lucro desejado e **desconto máximo de vendedor e gerente** em cascata (dec. 139, 389), produto unificado,
  dados fiscais, lote e validade, **aceita devolução** (dec. 257), kit virtual (dec. 178);
  **código digitado ou automático** a partir de **100001** (dec. 305, 307, 308), **SKU** e o service único que acha o produto nos lançamentos pelo código, código de
  barras ou SKU (dec. 306); **ações em lote** com prévia (dec. 395), inclusive estoque mínimo e máximo; **tabela NCM oficial** e indicador **pronto para nota**
  (a tela Qualidade dos cadastros é da tarefa 1.46).
- [ ] **1.22** Embalagens (fator, código de barras, uso na compra e na venda, padrão de contagem, cubagem — dec. 138) e aba
  "Por empresa" (ativo, preço, custo, estoque mínimo e máximo, localização, comissão e desconto máximo de vendedor e gerente (dec. 477), regra tributária, valores por
  embalagem); **histórico de preço** (dec. 174). Replicar para outras empresas é da tarefa 10.0, e as etiquetas, da tarefa 1.49.
- [ ] **1.23** Tabela de preço do cliente (itens por embalagem, vigência) e preço sugerido (tabela → embalagem na empresa → unidade × fator).

### Financeiro básico (antes da entrada e do pedido, que geram títulos)
- [ ] **1.24** **Plano financeiro** (categorias em árvore) carregado do modelo do dono (dec. 317, 327;
  `docs/dados/plano_financeiro.csv`) e **plano de contas** (app `contabilidade`, `docs/dados/plano_de_contas.csv`, modelo aprovado pelo contador, dec. 492, e depois
  alterável pelo usuário com as travas de conta com movimento, dec. 346),
  com a ligação de cada categoria (conta e contrapartida) e de cada conta financeira à sua conta contábil; contas automáticas por empresa, centros de custo em árvore (dec. 208),
  contas correntes e caixas da empresa, com saldo e extrato (a conta compartilhada, com as empresas participantes, é da tarefa 10.0,
  dec. 554).
- [ ] **1.25** Títulos a pagar e a receber (manuais e de vendas e entradas), parcelas pela condição, competência, **forma de pagamento e
  conta prevista** (dec. 286), dados para pagamento no título a pagar (dec. 210), **centro de custo obrigatório** (dec. 402), título em duplicidade (dec. 484) e ajustes no título (dec. 201); o rateio
  entre empresas é da tarefa 10.0.
- [ ] **1.26** Baixas (parcial, em lote, juros e multa lançados à mão — dec. 406, desconto), **baixa em lote por forma de pagamento e data, lançando na conta
  corrente ou no caixa** (dec. 286), cartão baixado manualmente até a etapa 3 (dec. 277), estorno, **recibo opcional** (dec. 203),
  transferências entre contas, ajustes de conta, cancelamento e renegociação.
- [ ] **1.27** Caixa (abertura, recebimentos com **troco**, sangria, suprimento, fechamento cego); **créditos de clientes** com reserva
  e uso no pedido (em outra empresa, na tarefa 10.0), abatimento de títulos e devolução em dinheiro com permissão (dec. 289); crédito disponível;
  **encontro de contas** (dec. 200, 565): títulos a receber e a pagar da mesma pessoa, baixas com a forma Compensação (sem movimento
  no banco) pelo menor lado e título do saldo ligado aos originais; entre pessoas diferentes, só com a permissão especial e motivo;
  o estorno desfaz tudo. O fluxo de caixa e o relatório de vencimentos estão na tarefa 1.38, e o bloqueio automático por atraso, na 1.35.

### Estoque
- [ ] **1.28** Locais de estoque, saldo físico, reservado e disponível, movimentações com custo do dia, custo médio, **demonstrativo
  de custo** (dec. 183), lote e validade com FEFO, consulta de saldo em unidades e embalagens (o disponível nas outras empresas é da tarefa 10.0), **kardex em tela e relatório** (dec. 344), com o documento de cada movimento (dec. 550).
- [ ] **1.29** Ajuste com motivo, transferência entre locais, estoque de avaria e relatório de perdas.
- [ ] **1.30** **Inventário geral**: contagem por embalagem padrão + unidades, contagem cega, recontagem, importação da
  contagem por arquivo (dec. 182) e ajuste das diferenças com o custo do dia (dec. 273); o rotativo é da tarefa 1.47.
- [ ] **1.31** **Recálculo de custo desde uma data** (dec. 211, 273), com prévia, histórico dos valores anteriores e respeito à trava.

### Entrada de mercadoria
- [ ] **1.32** **Entrada simples de mercadoria** (`06_compras.md`): nota do fornecedor digitada (NF-e com a chave conferida; nota em papel
  modelo 1 ou 1-A e de produtor, sem chave, dec. 528), itens em embalagem, IPI e ICMS para o
  custo do Simples (dec. 108; diferença de ICMS só de fornecedor de fora da Bahia, dec. 539), frete e despesas rateados, **DAE da antecipação parcial do ICMS rateado no custo, com o título
  do DAE** (dec. 340), **bonificação de fornecedor com custo zero** (dec. 261), entrada no estoque
  e títulos a pagar; frete e despesas rateados pelo valor dos itens. (Pedido de compra, XML e conferência cega ficam para a etapa 6, dec. 271.)

### Orçamento e pedido (dec. 273)
- [ ] **1.33** Orçamento (PDF, e-mail, WhatsApp, itens avulsos — dec. 188, motivo de perda, parados em 7 dias — dec. 194) e
  conversão em pedido (a importação de pedido por planilha é da tarefa 1.48); mesma tela do pedido: as abas Pagamento, Entrega e
  frete e Margem, o número do pedido do cliente e as últimas 3 compras do item, feitos na tarefa 1.34, valem para os dois (dec. 566).
- [ ] **1.34** **Pedido completo:** regra de carteira, painel do cliente com as últimas 3 compras do item (dec. 187), semáforo de estoque (o das outras empresas é da tarefa 10.0),
  CIF/FOB, endereço de cobrança, **categoria** (micro negócio) e **canal de venda**, escolhidos nessa ordem (dec. 189, 494, 496), **marcador** com cor, alterável mesmo com o pedido finalizado (dec. 190, 495, 512), anexos (dec. 191), entrega só com pagamento (dec. 225),
  item bonificado, **várias formas de pagamento** no mesmo pedido (dec. 286), desconto geral rateado entre os itens, **pedido lançado
  pelo vendedor interno em nome do representante** (dec. 296), **conta de receita da operação** (dec. 328), **reserva na aprovação**; **substituto da carteira** (dec. 476);
  **digitação rápida** (lembrete, último pedido, EAN da caixa, colar lista, dec. 362, 450 a 452); **copiar pedido**, também para outro
  cliente (dec. 526); **aba Margem** com a margem sem e com o Simples, para quem vê margem (dec. 532); **número do pedido do cliente** e "compra para" no pedido (dec. 537, 538);
  **frete**: cobrar ou não do cliente, o valor cobrado e o custo do frete interno, que nunca sai para o cliente (dec. 567); **endereço
  de entrega** entre os do cliente ou incluído na hora (dec. 568); margem sem e com impostos nos itens e no rodapé (dec. 569); o
  frete só na margem do documento inteiro: o cobrado, menos o Simples sobre ele, menos o custo (dec. 570).
- [ ] **1.35** **Bloqueios e fila de liberações:** cliente (com o bloqueio e o desbloqueio automáticos por atraso), crédito do cliente e do grupo, desconto pelo limite do vendedor e do gerente (dec. 389), **margem de contribuição** do item e do pedido
  (dec. 192, 458; o frete só na do pedido inteiro, dec. 570, e o estimado pela rota, sem custo informado, na etapa 4, dec. 233, 242;
  alíquota do Simples do mês recalculada no pedido aberto, sem
  nova liberação no aprovado, dec. 532), bonificação, pedido mínimo, cliente bloqueado com pagamento
  antecipado (dec. 169); pedido ligado a empenho sem bloqueio de crédito, limitado ao saldo do empenho (dec. 298); CNPJ não ativo com forma a prazo (dec. 485); liberação pelo sino ou por
  código (dec. 427; pelo Telegram, na tarefa 1.44).
- [ ] **1.36** Falta de produto na aprovação: corte com pedido de saldo (mesmas formas de pagamento na mesma proporção, dec. 287;
  sobra do antecipado já recebido vira crédito do pedido de saldo, dec. 288) ou Aguardando estoque; painel de reservas; **venda perdida** (dec. 486); aviso de pedido aprovado e de reserva parados (dec. 488).
- [ ] **1.37** **Faturamento gerencial:** pedido aprovado faturado direto (nesta etapa, sem separação nem carga), com o
  **documento gerencial** de número próprio e impressão "sem valor fiscal" (dec. 511), inclusive as vendas
  de balcão (dec. 272); baixa o estoque com o custo do dia, grava custo, margem e a alíquota do Simples usada (marcada
  quando provisória, dec. 532), gera os **títulos de cada forma de pagamento**
  (dec. 286), imprime o pedido e a **folha de separação ordenada pela localização**; cancelamento com estornos (baixa estornada
  antes, dec. 290; antecipado recebido de pedido não faturado vira crédito, dec. 289) e **Cancelar e copiar** para o ajuste.
- [ ] **1.38** **Relatórios da virada**, no componente da tarefa 1.10 (dec. 561): **fluxo de caixa** (com os pedidos aprovados, dec. 409,
  e o realizado por categoria do plano financeiro), **vencimentos**, **vendas por vendedor e período** e **entregas por
  rota e data** (peso, volume, valor e endereço), para organizar as entregas até a etapa 4; os de vendas, margem e bonificações
  por cliente, produto, grupo e rota e o de inadimplência são da tarefa 1.50.

### Contabilidade em partidas dobradas (dec. 330, `16_contabilidade.md`)
- [ ] **1.39** **Contabilização** (`contabilidade`, dec. 330): contas de sistema por empresa, **regras de contabilização** por evento e
  **lançamento automático na mesma transação** de cada operação (títulos, baixas, caixa, crédito do cliente, encontro de contas, faturamento, entrada,
  estoque, recálculo de custo); lançamento manual e estorno com permissão; trava de movimentação. *Pronto:* todos os eventos da
  etapa 1 geram lançamentos balanceados.
- [ ] **1.40** Diário, **extrato (razão) de cada conta em tela e relatório** (dec. 343), **balancete** (por empresa e consolidado)
  e **conferência contábil × módulos** (rotina diária).

### Implantação da piloto
- [ ] **1.41** Importação do sistema atual por **planilhas Excel** nos modelos do App (dec. 292, `13_implantacao.md`): **pessoas**
  (com código no padrão de 6 dígitos, limite, situação, carteira e data da última venda), **produtos** (com código no padrão,
  embalagens, preços e custo) e **títulos em aberto** (dec. 259), com os lançamentos de abertura contra a conta de saldo de
  implantação; pedidos não são importados (dec. 294); modo conferência com planilha de erros. No desenvolvimento usa arquivos
  **fictícios no mesmo formato** (dado real não entra no `dev`); a carga real roda na homologação, pelo `admin`. *Pronto:* amostra
  real conferida pelo dono na homologação.
- [ ] **1.42** Virada direta da Mandey (qualquer dia, dec. 260, 295), pelo checklist de `13_implantacao.md`: uso de memória e disco do
  servidor conferido (arquitetura 6.1), importação definitiva, **inventário geral na véspera com o custo importado** (dec. 293), saldos das contas e caixas, **balanço
  de abertura do contador** (zera o saldo de implantação), módulos da etapa 1 ligados, usuários e perfis, conferência dos valores
  sugeridos dos parâmetros, das categorias, canais e marcadores e das contas e caixas (dec. 546), treinamento; ativar o limite de CPU e memória do `dev`.

*Teste de fluxo da etapa 1:* entrada de mercadoria (com item bonificado) → orçamento → pedido com bloqueio de crédito liberado na fila →
aprovação com reserva → faturamento com **duas formas de pagamento** (Pix e boleto 30/60) gera o **documento gerencial** e títulos separados → baixa do Pix na
conta corrente e do boleto no vencimento; pedido de balcão em dinheiro baixado no caixa, com troco; pedido com Pix antecipado
recebido e cancelado gera crédito usado no pedido seguinte; corte com pedido de saldo mantém a proporção das formas; encontro de contas de um cliente que
também é fornecedor baixa os dois lados e gera o título do saldo; inventário gera os
ajustes; recálculo de custo desde uma data refaz as vendas seguintes; trava de movimentação recusa lançamento antigo;
alíquota do Simples do mês informada depois recalcula o pedido aberto e não muda o faturado; cada operação gera lançamentos contábeis balanceados, e o balancete bate com os títulos, o estoque e as contas financeiras.

**Marco M2: Mandey usando o sistema no dia a dia (gerencial).**

### Parte 1B — logo depois da virada (dec. 555)
- [ ] **1.43** **Navegação:** busca global Ctrl+K (dec. 440), favoritos e telas recentes no menu e **colunas e filtros salvos por
  usuário** nas listagens (dec. 319, com datas relativas, dec. 357).
- [ ] **1.44** **Telegram** (dec. 355, 427): vínculo da conta por código, notificações na hora ou em resumo e liberação com os botões
  Aprovar e Recusar; desligado na homologação.
- [ ] **1.45** **Consulta geral de auditoria** (dec. 368) e **painel do administrador** (dec. 369).
- [ ] **1.46** Tela **Qualidade dos cadastros**: Pendências fiscais de produtos e clientes (dec. 499), produtos parecidos, clientes com
  sócios em comum (dec. 507) e com CNPJ não ativo (dec. 485).
- [ ] **1.47** **Inventário rotativo** por grupo, marca, curva ABC ou lista, bloqueando só os produtos da lista (o programado é da
  etapa 8, dec. 503).
- [ ] **1.48** **Importação de pedido por planilha** (dec. 80): cria rascunho, lista os erros por linha e não aprova nada sozinha.
- [ ] **1.49** **Etiquetas** de produto e de embalagem na Elgin L42 Pro (dec. 77; tamanhos definidos no desenvolvimento, dec. 253, 270).
- [ ] **1.50** Relatórios de vendas, margem e bonificações por cliente, produto, grupo e rota e de **inadimplência**.

*Teste de fluxo da parte 1B:* Ctrl+K acha cliente, produto e pedido → filtro salvo com data relativa abre a listagem → pedido
bloqueado é liberado pelo Telegram → inventário rotativo de um grupo ajusta só os itens da lista → pedido importado por planilha vira
rascunho com os erros por linha → etiqueta sai no tamanho certo → relatório de margem por cliente bate com os pedidos faturados.

**Marco M2B: etapa 1 completa.**

## Etapa 2 — Tarefas e processos; licitações (`14_tarefas.md`, `12_licitacoes.md`, dec. 273, 324, 472)

Logo depois da parte 1B (dec. 555), as tarefas internas passam para o sistema (dec. 324; sem conversas, dec. 472); em seguida, as
licitações.

### Tarefas e processos
- [ ] **2.1** **Base das tarefas** (dec. 320, 324, 472): equipes e tipos de tarefa, **comentários** com anexos e ditado pelo navegador
  (dec. 321), busca, contador de novidades com atualização automática (HTMX) e avisos dentro do App (dec. 322). Sem conversas.
- [ ] **2.2** **Tarefas:** para o usuário, para cada membro da equipe ou para a equipe, que qualquer membro assume (dec. 345), tipo, prioridade, prazo em dias úteis, vínculo com cliente, pedido e título (aba
  "Tarefas" nesses cadastros), assumir, **encaminhar com histórico**, concluir e reabrir, painel de tarefas.
- [ ] **2.3** **Processos (workflow):** modelos com etapas, responsáveis, prazos e aprovação; início à mão ou por evento de negócio
  (arquitetura 2.8); painel dos processos.
- [ ] **2.4** **Consulta de todas as tarefas e processos pela diretoria**, com registro (dec. 323); avisos das tarefas na central de
  notificações.

### Licitações
- [ ] **2.5** Empresas ativas para licitação, documentos e certidões com validade e aviso, kit de habilitação (.zip).
- [ ] **2.6** **Painel de cotação** (Mapa de Cotação): custo pela fórmula (service único; diferença de ICMS só com fornecedor de fora da Bahia, dec. 539), cotação única para todas as empresas,
  validade de 15 dias (dec. 96), histórico e exportação.
- [ ] **2.7** **Dispensas ativas:** importação da planilha diária e cadastro manual, preço da cotação, margem padrão de 15% (dec. 97),
  valor para participar e situação.
- [ ] **2.8** **Resultados:** PCEs aguardando resultado (1 hora após o término), importação da planilha de resultados, encerramento
  "sem ganho" em D+1 (dec. 98), registro manual, vínculo do órgão com cliente e endereço; **gerar pedido de venda** (rascunho, que segue
  o fluxo de aprovação e faturamento da etapa 1, com a categoria e o canal do parâmetro do fluxo, dec. 498).
- [ ] **2.9** Contratos, atas e empenhos com saldo por item, aditivos e vínculo com o pedido.
- [ ] **2.10** **Assinatura digital de PDF** (dec. 524, `11_configuracoes.md`): certificado da empresa (e-CNPJ, o da NF-e) e da
  pessoa (e-CPF A1, senha digitada na hora), carimbo visível, versão assinada ao lado do original e conferência de PDFs assinados;
  nos contratos do cadastro da pessoa, na proposta da dispensa e no orçamento enviado como proposta.

*Teste de fluxo da etapa 2:* tarefa aberta para a equipe Financeiro → assumida → encaminhada com motivo → concluída, com o
histórico completo; cliente novo cadastrado inicia o processo "Análise de crédito", que avança etapa a etapa; cotação →
dispensa importada → valor para participar → proposta em PDF assinada com o certificado da empresa e conferida → resultado importado → pedido gerado com o valor
ganho → aprovado e faturado → saldo do empenho reduzido.

**Marco M3: comunicação interna no sistema e licitações sem planilhas paralelas.**

## Etapa 3 — Banco Inter, conciliações e financeiro completo (`03_financeiro.md`, dec. 273)

- [ ] **3.1** **Integração com o Banco Inter** (ambiente de testes e depois produção): boleto e Pix de cobrança no título (dec. 275), **Pix dinâmico** de um ou mais títulos e do pedido, com o QR Code na impressão (dec. 509), baixa
  automática (o mesmo aviso nunca baixa duas vezes) e extrato automático.
- [ ] **3.2** **Painel de conciliação** (dec. 205): pendentes × consulta, sugestão automática, registrar débito e crédito, transferência,
  Pix por EndToEndId e Pix sem cobrança pelo CPF ou CNPJ, **regras de classificação do extrato** (dec. 401), baixa conciliada protegida, linha do extrato conciliada com vários movimentos (baixa
  conjunta do rateio entre empresas, depois da tarefa 10.0, dec. 348).
- [ ] **3.3** Recebíveis de cartão (Inter Granito e Cielo): taxas, previsão de crédito e painel de conciliação de cartão;
  até aqui o cartão é título com forma Cartão, baixado manualmente (dec. 277).
- [ ] **3.4** **Pagamento em lote pelo Inter** (dec. 204): borderô aprovado no App (dec. 404, 405) e aprovação final no app do banco;
  títulos com dados bancários em carência ficam fora (dec. 428).
- [ ] **3.5** Painel de cobrança: fila, ficha do cliente, contatos, promessas, segunda via de boleto e Pix, WhatsApp; o vendedor vê a
  cobrança da sua carteira (dec. 408).
- [ ] **3.6** Financeiro complementar: desdobrar e agrupar (dec. 209), empréstimos e adiantamentos
  (dec. 202), despesas e receitas recorrentes (dec. 119), créditos de fornecedores (os de clientes e o encontro de contas estão na tarefa 1.27, dec. 289, 565).
- [ ] **3.7** **Grupo de faturamento e fatura agrupada** (dec. 193, 359, 407): períodos e vencimentos por empresa e forma de pagamento,
  testar vencimento, painel de faturamento com matriz e filiais do cliente, fatura com boleto ou Pix e reversão.

*Teste de fluxo da etapa 3:* título com boleto → pagamento simulado → baixa automática → extrato → conciliação; Pix recebido
conciliado pelo EndToEndId; **Pix dinâmico** de dois títulos do mesmo cliente, pago, baixa os dois, e o do pedido sai impresso com o
QR Code (dec. 509); lote de pagamentos enviado e baixado só após o retorno do banco; fatura agrupada vencendo pelo grupo de faturamento.

**Marco M4: financeiro da piloto integrado ao Inter.**

## Etapa 4 — Separação, carga, entrega, devoluções, comissões e cheques (`08_logistica.md`, `04_vendas.md`, `09_comissoes.md`, `03_financeiro.md`)

- [ ] **4.0** **Protótipo navegável** das telas de separação pelo celular, montagem de carga e app do motorista (dec. 282), validado com
  a expedição e os motoristas antes da tarefa 4.1.
- [ ] **4.1** Separação (por pedido e por carga) e conferência cega **pelo celular, lendo o código de barras com a câmera**
  (dec. 253, 269), etiquetas de volume, prioridade por marcador e janela de recebimento (dec. 237). A partir daqui, o pedido aprovado passa pela
  separação e pela carga antes de faturar.
- [ ] **4.2** Montagem de carga e **viagem** com romaneios de várias empresas (dec. 216): pedidos sem carga e cargas, filtros,
  **mapa dos clientes** (dec. 267), capacidade em kg e m³ que bloqueia (dec. 215), ordem das paradas, janela de recebimento (dec. 221),
  Pendente Financeiro (dec. 142); frete estimado na margem do pedido sem custo do frete informado (dec. 233, 242, 570).
- [ ] **4.3** **Faturar carga** (gerencial nesta etapa; com NF-e em lote na etapa 5, dec. 255), conferência do carregamento (dec. 220),
  romaneio, lista do motorista e aviso "saiu para entrega" (dec. 223).
- [ ] **4.4** **App do motorista** (dec. 250, 265, 267), com a **aba Tarefas** (dec. 320, 472): carregar a viagem pelo número ou QR Code do romaneio, entrega a entrega na
  ordem, Maps da próxima parada, resultado, recebedor, fotos da entrega e da nota assinada (dec. 224) reduzidas (dec. 251), assinatura,
  GPS (dec. 199), recebimento, **funciona sem sinal** e envia depois, **jornada** (início, pausas, fim).
- [ ] **4.5** Acerto da viagem: frete fechado ou variável (dec. 212), adiantamento de viagem (dec. 218), despesas livres (dec. 219),
  dinheiro recebido, reentrega (dec. 214), canhotos pendentes (dec. 229), despachos por transportadora e retirada pelo cliente.
- [ ] **4.6** Devolução e troca (até 7 dias e só produtos que aceitam devolução, dec. 257), conferência do retorno (dec. 230), crédito
  para o cliente e relatório de devoluções.
- [ ] **4.7** **Comissões:** prevista, devida (por venda ou por recebimento), divisão televendas × carteira e do substituto (dec. 476), venda de licitação pelo lucro, com frete e despesas lançados no pedido (dec. 475, 483), estornos, fechamento
  semanal, título a pagar fora da folha e sem retenção (dec. 263, 264, 268).
- [ ] **4.8** Fatura agrupada na etapa 4 (a fatura em si é da tarefa 3.7): comissão por recebimento rateada entre as vendas da fatura
  e devolução de venda que está numa fatura aberta (dec. 193).
- [ ] **4.9** **Cheques** (dec. 274): custódia, depósito, compensação, devolução, repasse e agenda; cheques recebidos pelo motorista
  entram no acerto da viagem.
- [ ] **4.10** **Escolha e contratação da API fiscal** (dec. 247, 274, 519), comparando ao menos três fornecedores (`07_fiscal.md`,
  seção 1; candidatas no levantamento 21), **de preferência uma que também consulte a tributação pelo NCM** (dec. 520) e que **emita o MDF-e**,
  exigido nas entregas com a frota própria (dec. 536; a Spedy não emite: analisar outra API que inclua o MDF-e); se nenhuma
  servir, contratar à parte a API de consulta para o "Consultar tributação" do produto (dec. 117, 521);
  registrar em `docs/decisoes.md`. Pode começar junto com a etapa, para o contrato estar pronto na etapa 5.

*Teste de fluxo da etapa 4:* pedido aprovado → separação e conferência pelo celular → carga → faturar carga → app do motorista (com e
sem sinal) → acerto com cheque recebido na entrega → custódia e compensação do cheque → baixa → comissão; devolução dentro do prazo
gera crédito e estorna a comissão.

**Marco M5: ciclo completo do pedido à comissão na piloto (gerencial).**

## Etapa 5 — Documentos fiscais (`07_fiscal.md`)

- [ ] **5.1** Configuração fiscal da empresa (certificado A1 criptografado, séries, ambiente, CSC da NFC-e).
- [ ] **5.2** Grupos e regras tributárias (Simples Nacional, CSOSN, receita de 12 meses e alíquota efetiva — dec. 468; vendas B2B na Bahia; as interestaduais dos marketplaces entram
  na tarefa 7.9), validadas com o contador; grupos com as abas **NCM + CEST** e **Natureza de operação**, linhas "Todos" com a tela do
  resultado final, exceção do produto e **sugestão de grupo pela API** (dec. 529); vigência das regras, mensagens fiscais,
  simulador e matriz fiscal para o contador, que também faz a carga inicial (dec. 530); "Consultar tributação" no produto (dec. 117) e
  exceção tributária em lote com motivo (dec. 543); código de atividade do Simples na regra do grupo (dec. 534); alíquota interna e
  tipo de antecipação no grupo (dec. 539); tabela CEST oficial e matriz inicial sugerida (dec. 542).
- [ ] **5.3** **NF-e de venda**, gerada a partir do documento gerencial, junto com o faturamento ou depois pela ação "Gerar
  documento fiscal", também em lote (dec. 511) (com a conferência do cadastro e da tributação antes de transmitir, dec. 471, pelo service da prontidão fiscal e com a IE na
  consulta de cadastro da SEFAZ, se a API oferecer, dec. 499): faturar carga emite as notas **em lote** e imprime os DANFEs na ordem de entrega (dec. 255), sem
  segurar a carga, que considera sempre o documento gerencial (dec. 535);
  rejeições e **painel de rejeições** (dec. 530); fila **Notas a emitir** com aviso (dec. 514); **tributos aproximados** pela tabela
  do IBPT (dec. 530); e-mail ao cliente; **origem documental no Kardex** com a NF-e e a NFC-e das saídas (dec. 550); **campos do Simples**
  da NT 2026.005 e compra governamental (dec. 534); o que a nota tira do pedido — frete, presença, pagamentos e duplicatas, pedido do
  cliente, empenho, lote, volumes e pesos (dec. 538); **espelho da nota** no pedido (dec. 542).
- [ ] **5.4** Cancelamento com o prazo à vista, carta de correção guiada e inutilização (dec. 542).
- [ ] **5.5** Notas de bonificação, devolução de cliente, devolução a fornecedor e transferência entre empresas, as devoluções com a
  tributação da nota original (dec. 530); retorno de mercadoria não entregue, com o IBS e a CBS da nota de origem (dec. 534, 540); transferência de estoque entre empresas pelo custo médio.
- [ ] **5.6** **Venda direta de balcão com NFC-e** (dec. 118, 274): tela rápida, faturada na hora, com recebimento no caixa, troca de operador por PIN (dec. 453), Pix dinâmico no caixa (dec. 509), categoria e canal do parâmetro do balcão (dec. 498), cliente avulso pessoa física,
  consumidor identificado ou não; contribuinte que compra para revenda sai com NF-e (dec. 537); cupom de 80 mm na Epson TM-T20 (dec. 253).
- [ ] **5.7** Notas recebidas e manifestação do destinatário; aviso de nota com duplicata sem título; **dar entrada pela tela de
  manifesto**, importando o XML na entrada, com o vínculo dos itens do fornecedor (dec. 527) e a **conferência tributária da nota de compra**,
  fora os fornecedores marcados para ignorá-la (dec. 530); ciência automática, devolução do cliente pela nota recebida, aviso de nota
  sem entrada e Desconhecer (dec. 540); antecipação total da ST e alíquota interna pelo grupo (dec. 539).
- [ ] **5.8** Entrega ao contador: pacote de XMLs e relatórios para baixar (dec. 143); **painel fiscal do mês** e **perfil Contador**
  só de leitura (dec. 542).
- [ ] **5.9** Emissão em produção na piloto, acompanhada pelo contador; sem NFS-e (dec. 326).
- [ ] **5.10** **Naturezas de operação** (dec. 525, `07_fiscal.md`): movimenta estoque, gera financeiro e permite documento fiscal,
  pelo tipo de operação (venda sempre com estoque e financeiro); simples faturamento e remessa de entrega futura, demonstração e
  comodato, remessa de bem, complementar e ajuste, com as regras validadas pelo contador; perfis que podem usar cada natureza
  (dec. 531); natureza no pedido.
- [ ] **5.11** **MDF-e** (dec. 536; `07_fiscal.md`, `08_logistica.md`): gerado a partir do romaneio das entregas com a frota
  própria, com o veículo, o motorista, as notas, o peso e o valor; encerramento obrigatório e cancelamento; não emite outro para
  o mesmo veículo e UF com um em aberto.

*Teste de fluxo da etapa 5:* carga faturada gera as NF-e em lote (respostas simuladas da API), uma rejeitada não desfaz as outras, o MDF-e da carga é emitido e depois encerrado (dec. 536),
cancelamento estorna; pedido faturado só com o documento gerencial recebe a NF-e depois, em lote, com os mesmos itens e valores, e a
nota cancelada mantém o documento gerencial (dec. 511); pedido A combinar fica em Notas a emitir até a nota, com aviso depois do
prazo (dec. 514); venda de balcão paga com Pix dinâmico se conclui sozinha e gera a NFC-e; pedido de remessa de bem, sem estoque e
sem financeiro, gera a nota com o CFOP da natureza (dec. 525); nota recebida vira entrada pelo XML, com a confirmação registrada
(dec. 527).

**Marco M6: piloto emitindo notas pelo App.**

## Etapa 6 — Compras completas (`06_compras.md`)

- [ ] **6.1** Pedido de compra em embalagem: centro de custo, aprovação por alçada, envio por e-mail em PDF e último custo no item
  (dec. 412), nº e vendedor do fornecedor, rejeitar, juntar,
  quebrar, encerrar saldo, pagamento antecipado (dec. 185), bloqueio por documento vencido (dec. 170).
- [ ] **6.2** Recebimento com **importação do XML** (dec. 271; pela nota recebida desde a etapa 5, dec. 527), vínculo de itens, conferência cega pelo celular, divergências, CNPJ do
  emitente (dec. 107), custo do Simples (dec. 108) e adiantamento abatido (dec. 186).
- [ ] **6.3** Cotação de compra com vários fornecedores e mapa comparativo; sem solicitação interna (dec. 414).
- [ ] **6.4** **Painel de sugestão de compra** (dec. 502): saldo em estoque, reservado, em pedidos, comprado a chegar, **saldo futuro**,
  média de vendas do período (só os dias com estoque, dec. 506) e sugestão; ponto de pedido (dec. 105), estoque máximo e vendas perdidas (dec. 486).
- [ ] **6.5** Devolução ao fornecedor.
- [ ] **6.6** Relatórios de compras.

*Teste de fluxo da etapa 6:* painel de sugestão de compra (saldo futuro e média só dos dias com estoque) → pedido de compra → XML →
conferência cega com divergência → entrada → custo médio → devolução ao fornecedor abate o título.

**Marco M7: compras da piloto pelo App, da sugestão à devolução.**

## Etapa 7 — CRM, televendas, políticas comerciais e marketplaces (`04_vendas.md`, `01_cadastro_pessoas.md`, `15_marketplaces.md`)

- [ ] **7.1** Status comercial automático e relatório de resgate (dec. 129, 148); score de pontualidade (dec. 166); Ouro, Prata e Bronze
  (dec. 175); potencial de compra (dec. 176).
- [ ] **7.2** **Painel 360 do cliente** (dec. 132, 418 a 426): curva ABC, ranking, temperatura, financeiro, rankings por vendedor e
  fabricante, top 50 e oportunidades, ações rápidas, extras de licitação; indicadores calculados de madrugada e ao faturar (dec. 455).
- [ ] **7.3** Ciclo de compra e previsão de recompra (dec. 133, 149), também por grupo de produto (dec. 419), e aviso de queda de
  compras (dec. 425).
- [ ] **7.4** Anotações e linha do tempo do cliente, com as tarefas vinculadas a ele (módulo da etapa 2, dec. 134, 195), e voz para
  texto (dec. 135).
- [ ] **7.5** Agenda do televendas, cobertura da carteira (dec. 136), metas de vendas e metas diárias (dec. 196), aniversariantes com
  WhatsApp (dec. 145), vencimento automático da carteira.
- [ ] **7.6** Promoções, faixas de quantidade, regras de tabela por rota, cidade, segmento e canal (dec. 112), tabela por forma de
  pagamento e perfil (dec. 173), formação de preço, reajuste em massa e "Preços a revisar" (dec. 139).
- [ ] **7.7** Campanhas de bonificação automática (dec. 113).
- [ ] **7.8** API para força de vendas e portal B2B (o aplicativo e o portal ficam para a etapa 11), com o contrato OpenAPI
  (`drf-spectacular`, dec. 490); para o app sem sinal, o pacote do dia e o envio de pedidos e visitas sem duplicar (dec. 501).

*Teste de fluxo da etapa 7 (CRM e políticas comerciais):* cliente sem compra no ciclo muda o status comercial e entra no relatório
de resgate → agenda do televendas → pedido com regra de tabela por canal e faixa de quantidade → campanha de bonificação automática
acrescenta o item bonificado → faturado, o painel 360 do cliente se atualiza; o mesmo pedido enviado duas vezes pela API da força de
vendas entra uma vez só (dec. 501).

### Marketplaces e site próprio, por hub (dec. 325, 331 a 333)
- [ ] **7.9** **Escolha e contratação do hub de integração** (dec. 332, 333), comparando ao menos três (`15_marketplaces.md`, seção 4);
  regras fiscais da venda a consumidor de outro estado pelo Simples, validadas com o contador (dec. 331).
- [ ] **7.10** Anúncios, estoque e preço por plataforma: vínculo produto e anúncio, envio do disponível e do preço, local de estoque
  em terceiros (Full).
- [ ] **7.11** Pedidos dos marketplaces: entrada automática pelo hub (categoria e canal da plataforma, conta de receita da plataforma, cliente
  consumidor), faturamento com NF-e interestadual, chave da nota e etiqueta pelo hub (dec. 325).
- [ ] **7.12** Repasses e devoluções: títulos a receber da plataforma, taxas e fretes nas contas do grupo 220, conciliação do repasse;
  cancelamentos e devoluções avisados pelo hub.

*Teste de fluxo dos marketplaces:* pedido pago no ambiente de teste do hub → pedido no App com a categoria e o canal da plataforma → NF-e para outro
estado (respostas simuladas da API fiscal) → chave e etiqueta devolvidas ao hub → repasse com taxa vira títulos e é conciliado.

**Marco M8: carteira trabalhada pelo CRM e vendas dos marketplaces no App.**

## Etapa 8 — Logística avançada e frota (`08_logistica.md`)

- [ ] **8.1** **Gestão da frota:** abastecimentos, manutenções, pneus, documentos e custo por km (dec. 217); custo da viagem calculado.
- [ ] **8.2** Painel das viagens em tempo real (dec. 235) e indicadores de logística (dec. 234).
- [ ] **8.3** Coleta de devolução (dec. 231); transportadoras com prazo por cidade e cobrança de avaria (dec. 227, 228).
- [ ] **8.4** Produtividade do depósito (dec. 238) e reposição entre locais (dec. 239).
- [ ] **8.5** **Inventário rotativo programado** pela curva ABC, com a lista da semana e a acurácia do estoque (dec. 503).

*Teste de fluxo da etapa 8:* abastecimento e manutenção lançados → custo por km e custo da viagem → viagem acompanhada no painel em
tempo real → coleta de devolução → transportadora com prazo por cidade e cobrança de avaria; a lista semanal do inventário rotativo
sai pela curva ABC, é contada e atualiza a acurácia do estoque (dec. 503).

**Marco M9: frota com custo por viagem e estoque conferido pelo rotativo.**

## Etapa 9 — Controladoria e painéis (`10_controladoria.md`)

- [ ] **9.1** DRE gerencial por competência, com EBITDA (dec. 121), detalhe por linha e fechamento mensal; vendas, custo e lucro
  bruto abertos por categoria e, dentro dela, por canal, com o lucro bruto em destaque (dec. 493, 497).
- [ ] **9.2** Rentabilidade e curva ABC de produtos e clientes (custo do dia da venda).
- [ ] **9.3** Painel de Vendas (como o atual, por canal, dec. 381) e Painel Financeiro (dec. 122, 410), pré-calculados a cada 15 minutos
  (dec. 455).
- [ ] **9.4** Orçado × realizado (dec. 207) e rateio por centro de custo (dec. 208).
- [ ] **9.5** Relatórios agendados por e-mail.
- [ ] **9.6** **Criador de relatórios** (dec. 510), sobre o componente de relatório da tarefa 1.10 (dec. 561): fonte, colunas, filtros, agrupamentos com subtotais, salvar e compartilhar,
  modelos prontos, exportação e segundo plano para os pesados.

*Teste de fluxo da etapa 9:* mês fechado → DRE por competência com EBITDA, aberto por categoria e canal, batendo com o balancete →
curva ABC com o custo do dia da venda → orçado × realizado → relatório montado no criador, salvo e compartilhado, respeitando a
empresa e o "vê custo" (dec. 510) → relatório agendado chega por e-mail.

**Marco M10: DRE e painéis da piloto saindo do App.**

## Etapa 10 — Recursos entre empresas e demais empresas

- [ ] **10.0** **Recursos entre empresas** (dec. 554), antes da primeira empresa nova: **conta compartilhada** com empresa titular e
  participantes, extrato e conciliação com todas (dec. 347, 348); **rateio entre empresas** no lançamento, com um título por empresa e
  baixa conjunta pela conta compartilhada (dec. 336); **crédito do cliente usado em outra empresa**, com o empréstimo lançado nas duas
  (dec. 374, 460); **disponível nas outras empresas** na consulta de saldo, no semáforo do pedido e no balcão (dec. 508); **replicar
  para outras empresas** na aba "Por empresa" do produto e no simulador de preço. *Pronto:* os testes desses recursos nas
  especificações passando, com duas empresas e um usuário liberado só numa delas.
- [ ] **10.1** Implantar as outras 5 empresas, uma por vez, depois da tarefa 10.0 (`13_implantacao.md`, seção 6): importação com conferência de duplicados (inclusive produtos parecidos) e
  de conflitos de carteira e limite, **roteiro da empresa na tela**, módulos ligados, usuários e treinamento. Pode começar depois
  da etapa 1 (só gerencial) ou da etapa 5 (com nota fiscal), conforme a empresa.
- [ ] **10.2** **Cloudflare** no domínio (dec. 433, 551): DNS e proxy de app.mandey.com.br e da homologação, modo Full (strict) com o
  certificado de origem no Caddy e o firewall aceitando 80 e 443 só dos endereços do Cloudflare. *Pronto:* o sistema abre pelo
  Cloudflare, e o IP do servidor não responde às telas diretamente.

*Teste de fluxo da etapa 10:* segunda empresa importada pela planilha, com a conferência de duplicados e de produtos parecidos →
roteiro da empresa na tela concluído → usuário liberado nas duas vê só os movimentos da empresa ativa, o disponível da outra
(dec. 508) e o crédito do cliente usado de uma empresa na outra (dec. 374) → despesa rateada entre as duas é baixada de uma vez na
conta compartilhada, e o extrato mostra as duas empresas (dec. 336, 347).

**Marco M11: as seis empresas no App.**

## Etapa 11 — Futuro

- [ ] **11.1** Importação de CT-e (dec. 213), com o modelo já preparado (o MDF-e passou para a tarefa 5.11, dec. 536); retenções e CIOT de frete e de comissão,
  se forem adotados (dec. 263, 264).
- [ ] **11.2** Aplicativo de força de vendas (usa a API da tarefa 7.8): **funciona sem sinal**, como o app do motorista, e registra a
  visita com hora e localização (dec. 501).
- [ ] **11.3** Portal B2B para o cliente.
- [ ] **11.4** Roteirização automática das entregas.
- [x] **11.5** Central de chamados internos (dec. 159): **atendida pelo módulo de tarefas** (tarefas 2.1 a 2.4, dec. 324).
- [ ] **11.6** Integração com outros bancos além do Inter.
- [ ] **11.7** Comercialização: instalação por cliente, planos e limites (usa os módulos por empresa), termos de uso e LGPD revisados
  por advogado, documentação de uso e suporte.
- [ ] **11.8** **Integração com o Claude**, a repensar (dec. 309 a 315): análises geradas no App, leitura de documentos, conector do
  App no Claude com área de análise só de leitura e lançamentos em rascunho (`docs/levantamento/10_integracao_claude.md`).
- [ ] **11.9** **Ajuda de cada tela e manual do usuário** (dec. 513): para que serve cada tela, os campos, as regras e os atalhos,
  em português simples, com o link na tela vazia; feita no fim do projeto, com as telas prontas.
