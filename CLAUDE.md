# App — Instruções do projeto

**App** (nome do sistema, dec. 573; com maiúscula, para não confundir com um app Django de `apps/`): sistema de gestão web multiempresa para uso nas 6 empresas do dono e, no futuro, comercialização (cada cliente com instalação própria).
As empresas são **distribuidoras atacadistas com foco em venda B2B** (televendas, representantes, entrega com frota própria
e terceirizada), todas do **Simples Nacional**; vendas B2B **só dentro da Bahia** e, nos marketplaces (etapa 7), para todo o Brasil.
Piloto: **Mandey (empresa 1)**.
O dono do projeto é analista de sistemas e programa em Python; não domina JavaScript.
Explique decisões de forma breve e direta, em português.

## Stack

- Python 3.12+ com type hints
- Django 5.2 (LTS)
- PostgreSQL 16+
- Telas: templates do Django + HTMX + Alpine.js (mínimo de JavaScript)
- Visual: Tailwind CSS + daisyUI, com o tema da marca Mandey (`docs/identidade_visual.md`)
- API: Django REST Framework (para integrações)
- Tarefas assíncronas e rotinas agendadas: Celery + Redis, desde a etapa 1 (`docs/rotinas.md`)
- Testes: pytest + pytest-django + factory_boy; Playwright nos testes de navegador dos fluxos principais
- Qualidade: ruff (lint e formatação), mypy com django-stubs (tipos) e pytest-cov (cobertura mínima de 90% nos `services.py`)
- Ambiente: Docker Compose; configuração via `.env` (django-environ)

**Dependências já aprovadas:** a lista de `docs/arquitetura.md`, seção 5. Qualquer outra biblioteca: pergunte antes.

## Arquitetura

- **Multiempresa (um banco, sem a entidade Grupo):**
  - **Cadastros compartilhados** (pessoas, produtos, tabelas auxiliares) herdam de `CompartilhadoModel`
    (sem campo de empresa): são os mesmos em todas as empresas.
  - **Movimentos** (financeiro, vendas, estoque, compras, fiscal) herdam de `EmpresaModel`
    (`empresa = ForeignKey(Empresa)`): cada empresa vê só os seus.
  - Toda consulta de movimento é filtrada pela empresa ativa do usuário (middleware + managers).
    Nunca retorne movimentos de outra empresa.
  - Todo model de negócio herda de um dos dois. Não crie `Grupo`, `GrupoModel` nem campo `grupo` (grupo de empresas).
    `GrupoProduto` (classificação pai e filho), `GrupoTributario` (regras fiscais) e `GrupoEconomico` (clientes com limite
    de crédito global) são outra coisa e existem.
  - **Módulos ligados por empresa:** cada módulo é ligado ou desligado em cada empresa; desligado, some do menu e as telas recusam acesso.
  - **Conta financeira compartilhada** (`03_financeiro.md`): conta corrente ou caixa com empresa titular e empresas participantes;
    cada movimento é da empresa da operação, sem acerto entre as empresas; o extrato da conta mostra todas as participantes a quem
    tem acesso a todas.
  - **Rateio entre empresas:** despesa compartilhada é dividida no próprio lançamento, com um título para cada empresa (a parte
    dela), pago em baixa conjunta pela conta compartilhada; não há lançamento entre empresas.
  - **Recursos entre empresas** (conta compartilhada, rateio, crédito do cliente usado em outra empresa, disponível nas outras
    empresas e replicar para outras empresas) são construídos na tarefa 10.0, antes da segunda empresa (dec. 554); o isolamento
    entre empresas vale desde a etapa 1.
- **Um app Django por módulo**, dentro de `apps/`:
  `core` (empresas, usuários, perfis, permissões, parâmetros, auditoria, avisos), `cadastros`, `financeiro`, `vendas`
  (inclui comissões), `logistica`, `estoque`, `compras`, `fiscal`, `licitacoes`, `contabilidade` (plano de contas e lançamentos),
  `controladoria` (só leitura) e `tarefas` (tarefas e processos, sem conversas; do sistema, não por empresa).
- **Regras de negócio ficam em `services.py`** de cada app, não nas views nem nos templates. Um app não grava em tabela de outro
  app: chama o service dele (e lê pelos selectors).
- **Eventos de negócio** (`core/eventos.py`): os services publicam o que aconteceu (pedido faturado, título baixado...); módulos
  novos reagem a esses eventos, sem mexer no código de quem publicou (`docs/arquitetura.md`, 2.8).
- **Classificações** que o usuário pode querer mudar (motivos, categorias, tipos) são tabelas cadastradas, não listas fixas no
  código; só as situações (estados) são fixas.
- **Auditoria:** modelos de negócio registram quem criou/alterou e quando (django-simple-history).
- **Exclusão lógica** (`ativo = False`) para cadastros; nunca apagar registros financeiros ou fiscais.
- **Acesso do usuário:** no cadastro do usuário marcam-se as empresas (`UsuarioEmpresa`: **com acesso ou sem acesso**)
  e, separadamente, **um ou mais perfis**, que valem em **todas** as empresas liberadas. Não existe perfil por empresa.
  Empresa nova não é liberada automaticamente. Cada usuário tem uma **empresa padrão**; todo login entra direto nela.
- **Permissões:** permissões do Django agrupadas em `Perfil`; vários perfis somam as permissões. Toda view confere
  o acesso à empresa ativa e a união das permissões dos perfis do usuário. Catálogo: `docs/permissoes.md`.
  **Liberação** (dec. 353, 427): ação sem permissão pode ser liberada por outro usuário que tenha a permissão e esteja marcado
  como aprovador de liberações, pelo sino, pelo Telegram ou por código de uso único (nunca com a senha dele na tela de outro);
  vale só para aquela operação, expira em minutos e ninguém libera o próprio pedido (`11_configuracoes.md`).
- **Produtos:** cadastro unificado (`CompartilhadoModel`) + dados por empresa em `ProdutoEmpresa` (`EmpresaModel`).
- **Unidade mínima e embalagens:** o estoque é sempre guardado na unidade mínima do produto. Compra e venda acontecem em
  embalagens (`ProdutoEmbalagem`, com fator de conversão); a conversão fica num único service. Nunca grave saldo em embalagem.
- **Custo histórico:** toda movimentação e todo item faturado gravam o custo **do dia** (demonstrativo de custo); relatórios nunca
  usam o custo de hoje para o passado. Não existe lançamento retroativo de **quantidade**. A única forma de regravar custos passados é
  o **recálculo de custo desde uma data** (`05_estoque.md`): service único, com permissão, motivo, prévia, histórico dos valores
  anteriores e respeito à trava de movimentação. Nunca altere `custo_unitario_na_venda` por outro caminho.
- **Busca em cascata** de margem mínima, comissão, lucro desejado e desconto máximo (vendedor e gerente): produto → grupo filho →
  grupo pai (função única em `cadastros/services.py`).
- **Ver custo, margem e resultado** depende das opções do próprio usuário (`ve_custo`, `ve_margem`, `ve_resultado`), não do
  perfil. Use sempre o helper único; vale para telas, relatórios, exportações e API.
- **Plano financeiro e plano de contas:** as categorias do fluxo de caixa (plano financeiro) apontam contas do plano de contas
  (ativo, passivo, patrimônio líquido, receita, despesa e resultado); o DRE sai do plano de contas (`03_financeiro.md`,
  `10_controladoria.md`, `16_contabilidade.md`). Cargas iniciais: `docs/dados/plano_financeiro.csv` e `docs/dados/plano_de_contas.csv`.
- **Contabilidade em partidas dobradas desde a etapa 1** (`16_contabilidade.md`): toda operação com efeito no patrimônio gera
  lançamento balanceado na mesma transação, pelas regras de contabilização; se a contabilização falhar, a operação não grava.
  Lançamento não se apaga nem se altera: estorna-se.
- **Parâmetros:** regras numéricas vêm de `ParametroEmpresa` ou `ParametroGeral` (`docs/parametros.md`); nunca use número fixo no código.
- **Services únicos de uso geral (`core/services.py`):** trava de movimentação (nada com data na data limite ou antes),
  dia útil (feriados) e leitura de parâmetros. Todo módulo usa esses services; não reimplemente (lista completa em `docs/arquitetura.md`, 2.9).
- **Ações sensíveis** (liberações, descontos acima do limite, estornos, ajustes, alterações de limite) gravam `LogAcaoSensivel`.
- **Hospedagem:** um servidor Ubuntu único serve tudo (aplicação, PostgreSQL, Redis, arquivos, proxy HTTPS),
  em Docker Compose. Não use banco gerenciado, armazenamento S3 nem serviços de plataforma.

## Regras de negócio que valem em todo o sistema

- Notas com CSOSN (Simples Nacional). Vendas B2B só para a Bahia (sem ICMS-ST interestadual); as vendas dos marketplaces para
  outros estados (etapa 7) seguem regras validadas com o contador (`15_marketplaces.md`).
- Todo pedido faturado gera o **documento gerencial**; o **documento fiscal** (NF-e ou NFC-e) é um documento a mais, gerado a partir
  dele, junto com o faturamento ou depois (dec. 511). Até a etapa 5, a venda é **só gerencial** (sem nota fiscal); o balcão lança
  pedido com faturamento gerencial.
- Cliente novo nasce com **limite de crédito zero** (só compra à vista até a análise); cliente importado na implantação mantém o
  limite do sistema atual.
- O pedido aceita **várias formas de pagamento**; cada forma gera os seus títulos, baixados no financeiro com lançamento na conta corrente ou no caixa.
- O **crédito do cliente** vale em qualquer empresa: usado fora da empresa de origem, a que aceitou lança empréstimo concedido e a
  de origem, empréstimo obtido, na mesma transação (`03_financeiro.md`, dec. 374).
- Comissões são pagas por título a pagar, fora da folha; frete e comissão **sem retenções** por ora.
- Fotos do app do motorista são reduzidas (cerca de 300 KB) e guardadas por 5 anos.

## Fora do escopo — não construa

SPED e Sintegra · CNAB e OFX (só a API do Inter) · endereçamento de depósito (rua/prateleira) · régua automática de cobrança ·
verificação em duas etapas · chat com clientes e conversas internas (só tarefas, dec. 472) · DDA · rede de clientes · mix de produtos por cliente · comissão mista · saldo flex do vendedor · cashback para clientes · kit físico ·
unidade tributável separada · número de série · grade (cor e tamanho) · campos extras configuráveis · NF-e no lugar de NFC-e ou juntando várias vendas (dec. 478) · validade mínima por cliente · produtos correlacionados · FIFO por lote
(o custo é médio) · horário de corte por rota · tabela de frete · pagamento de motorista por entrega · paletes e vasilhames ·
**raspagem do Comprasnet.BA** (o App não acessa o portal nem guarda senha dele; só importa planilhas).
O MDF-e entra na etapa 5 (dec. 536); o CT-e fica para o futuro, com o modelo de dados preparado.

## Ambientes (todos no mesmo servidor, isolados)

- **Desenvolvimento:** usuário Linux `dev`, Docker rootless, só dados fictícios. **É aqui que você (Claude Code) trabalha.**
- **Homologação** (`app-homolog`) e **Produção** (`app-prod`): Docker do sistema, administrados pelo usuário `admin`.
- Você roda sempre como `dev`. **Nunca** tente usar `sudo`, acessar containers, volumes, backups ou `.env` de homologação
  e produção, nem contornar o isolamento. Se uma tarefa parecer exigir isso, pare e avise o dono.
- Scripts de servidor (publicação, backup, `atualizar_homologacao`) você escreve e testa no desenvolvimento;
  quem executa em homologação e produção é o dono, como `admin`.
- Dados reais nunca entram no desenvolvimento.

## Padrões de código

- Nomes de modelos, campos e regras de negócio em **português** (ex.: `ContaPagar`, `data_vencimento`).
- Valores em dinheiro (preços, totais, títulos) sempre `DecimalField(max_digits=15, decimal_places=2)`; **custos unitários**
  (custo médio, custo do dia, custo de entrada por unidade) com `decimal_places=6`. **Nunca `float`.**
- Arredondamento sempre `ROUND_HALF_UP`, pelo helper único de `core/numeros.py`. Em rateios (desconto, frete, despesas,
  parcelas, formas de pagamento), a soma das partes é igual ao total; a especificação diz em que linha ficam os centavos.
- Quantidades de estoque: `DecimalField(max_digits=15, decimal_places=4)`.
- `USE_TZ = True`, `TIME_ZONE = "America/Sao_Paulo"`, `LANGUAGE_CODE = "pt-br"`.
- Operações que alteram saldo (financeiro, estoque) dentro de `transaction.atomic()`.
- Validar CPF/CNPJ, CEP e documentos fiscais nos formulários e nos models.
- Funções pequenas, com type hints e docstring curta.
- Identificadores (models, campos, funções, URLs) em português **sem acento** (`CondicaoPagamento`, `situacao`); rótulos e mensagens
  na tela com acento. Situações em `TextChoices`, como em `docs/estados.md`.
- Quem confere e muda saldo (estoque, crédito, caixa, numeração) trava as linhas com `select_for_update()`; toda entrada externa
  tem chave de idempotência (`docs/arquitetura.md`, 2.9).
- Telas seguem os padrões e os **atalhos de teclado** de `docs/arquitetura.md` (seção 3) e as metas de `docs/requisitos_nao_funcionais.md`.

## Testes

- Toda regra de negócio nova precisa de teste.
- Obrigatório testar: cálculos financeiros, movimentação de estoque e isolamento entre empresas
  (um usuário nunca pode ver movimentos de uma empresa que não foi liberada para ele).
- **Teste de cobertura de telas:** toda URL exige login, permissão, módulo ligado e empresa liberada (exceto login, recuperação de
  senha, `/saude/` e o admin do Django, que exige superusuário e fica desligado na produção); o teste automático não pode ser desligado.
- Fluxos principais (pedido, baixa, caixa) têm **teste de navegador** com Playwright, que roda no CI.
- Cada etapa termina com o **teste de fluxo completo** descrito no plano.
- Rode os testes antes de dizer que uma tarefa está pronta.

## Comandos

```bash
docker compose up -d                                # sobe banco e aplicação
docker compose exec web python manage.py migrate   # aplica migrações
docker compose exec web pytest                     # roda os testes
docker compose exec web ruff check .               # lint
docker compose exec web ruff format .              # formatação
docker compose exec web mypy apps                 # confere os tipos
docker compose exec web pytest --cov              # cobertura (mínimo de 90% nos services.py, no pyproject.toml)
```

Comandos do Claude Code, em `.claude/commands/` (dec. 552, 559): `/bloco <nome>` (plano do bloco), `/executar-bloco <nome>` (as
tarefas do bloco em série, uma por subagente), `/tarefa <ID>` (uma tarefa até o pull request) e `/conferir` (todas as conferências
antes do pull request). Subagentes, em `.claude/agents/`: `implementador` e `revisor`.

## Como trabalhar (dec. 491, 552)

1. **Plano por bloco** (`/bloco`): antes de programar um bloco do plano, leia as especificações e o protótipo e abra um pull
   request só com o plano do bloco, em `docs/blocos/` (models, telas, regras e testes de cada tarefa e, no topo, as dúvidas). O merge
   do dono é a aprovação. Sugestões de melhoria vão para `docs/sugestoes.md`, sem parar o trabalho; melhoria que aumenta o escopo da
   etapa 1 vai para a etapa do módulo ou para a 11 (escopo fechado, dec. 515).
2. **Tarefa por tarefa**, na ordem do bloco aprovado: em série com o `/executar-bloco` (cada tarefa num subagente, numa conversa
   limpa, dec. 559) ou uma a uma com o `/tarefa`, com **foco na velocidade de resposta para o usuário** (`docs/arquitetura.md`, 2.10);
   as telas partem do protótipo aprovado (`prototipos/`, dec. 557).
3. **Um pull request por tarefa:** rode o `/conferir` (testes, ruff, mypy, cobertura, consultas das listagens e conferência da
   documentação), marque a tarefa no plano, faça o commit no branch da tarefa e passe pelo **revisor** (subagente `revisor`,
   dec. 560), corrigindo o que ele apontar; depois abra o pull request, **sem pedir autorização**, com os apontamentos que ficaram, e
   siga para a próxima tarefa do bloco, com no máximo 3 pull requests abertos.
4. **Pare e pergunte** quando a dúvida mudar regra de negócio, regra fiscal, a estrutura multiempresa, permissões ou dependências,
   ou quando dois documentos discordarem.

## Sempre pergunte antes de

- Alterar ou apagar migrações já aplicadas
- Mudar a estrutura multiempresa ou o modelo de permissões
- Adicionar dependências fora da lista aprovada
- Qualquer mudança em regras fiscais ou cálculos de impostos
- Mudar a pasta `.claude/` (regras, hooks, comandos e subagentes) ou a pasta `.githooks/`

**Nunca** faça merge, push na `main` nem force push. O commit, o push do branch da tarefa e o pull request não precisam de
autorização (dec. 552); o dono revisa e faz o merge.

## Fiscal

- Emissão de NF-e e NFC-e por **API fiscal de terceiros** (escolhida na etapa 4), não implementada do zero. Sem NFS-e: serviços são
  só lançamento financeiro.
- Prever a transição da reforma tributária (CBS/IBS) desde o modelo de dados.

## Documentação do projeto

- `docs/plano_construcao.md`: **etapas** e tarefas numeradas. Execute uma tarefa por vez, na ordem, e marque ao concluir.
- `docs/arquitetura.md`: estrutura, núcleo multiempresa, telas, dispositivos, dependências, ambientes e backup. **Siga-a em toda tarefa.**
- `docs/especificacoes/`: especificação de cada módulo. Leia a do módulo antes de implementar;
  se algo não estiver especificado, pergunte em vez de supor.
- `docs/permissoes.md` (permissões e perfis padrão) · `docs/parametros.md` (parâmetros e valores padrão) ·
  `docs/rotinas.md` (rotinas agendadas) · `docs/estados.md` (situações e transições) · `docs/glossario.md` (termos do negócio).
- `docs/identidade_visual.md` e `docs/marca/`: cores, fonte, logos e o uso de cada cor (tema do daisyUI).
- `docs/decisoes.md` (histórico de decisões) · `docs/rastreabilidade.md` (decisão → especificação → tarefa) ·
  `docs/duvidas_em_aberto.md` (o que falta definir e com quem) · `docs/requisitos_nao_funcionais.md` (desempenho, recuperação,
  dispositivos) · `docs/modelo_dados_etapa1.md` e `prototipos/` (criados nas tarefas 0.14 e 0.15 e revisados antes de programar a etapa;
  o protótipo aprovado é a base do HTML das telas, dec. 557).
- `docs/blocos/` (planos de bloco aprovados) · `docs/sugestoes.md` (ideias de melhoria, respondidas pelo dono uma vez por semana).
- `docs/levantamento/`: análises e respostas do dono. Servem de insumo para as especificações; **não implemente direto a partir delas**.
- `docs/ferramentas/`: `gerar_rastreabilidade.py` e `conferir_docs.py`. Ao mudar a documentação, rode os dois, nessa ordem, e corrija
  o que a conferência apontar.

**Como ler a documentação**
- Especificações e documentos de apoio descrevem o sistema **como deve ficar**; levantamento e decisões são histórico.
- `dec. N` é a decisão N (origem e destino em `docs/rastreabilidade.md`); "etapa N" é a etapa do plano. Nomes entre crases são
  model, campo, parâmetro, permissão, evento ou service; parâmetros, permissões e situações citados existem em `docs/parametros.md`,
  `docs/permissoes.md` e `docs/estados.md` (registre lá antes de criar outro).
- Os **testes obrigatórios** de cada especificação são o critério de aceite da tarefa.
- Se dois documentos discordarem, ou se o ponto estiver em `docs/duvidas_em_aberto.md`, não escolha nem implemente: pergunte ao dono.


Etapas: 0 Infraestrutura · 1 Fundação, cadastros, estoque (com inventário e recálculo de custo), orçamento e pedido completo,
financeiro básico e contabilidade em partidas dobradas (1A até a virada e 1B logo depois) · 2 Tarefas e processos, licitações · 3 Inter, conciliações e financeiro completo · 4 Separação, carga, entrega, devoluções, comissões,
cheques e escolha da API fiscal · 5 Documentos fiscais e venda direta no balcão · 6 Compras completas · 7 CRM, políticas comerciais e marketplaces ·
8 Logística avançada e frota · 9 Controladoria · 10 Recursos entre empresas e demais empresas · 11 Futuro.
