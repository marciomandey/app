# Arquitetura técnica do App

Complementa o `CLAUDE.md`. Define como o código é organizado e como as peças centrais funcionam.
Mudanças nesta arquitetura exigem aprovação do dono do projeto e registro em `docs/decisoes.md`.

## 1. Estrutura de pastas

```
app/
├── CLAUDE.md
├── docker-compose.yml          # serviços: web, db, redis, worker e beat (Celery desde a etapa 1)
├── Dockerfile
├── .env.example                # modelo de variáveis; o .env real nunca vai para o Git
├── pyproject.toml              # dependências, configuração do ruff e do pytest
├── manage.py
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── dev.py
│   │   └── prod.py
│   ├── urls.py
│   └── wsgi.py / asgi.py
├── apps/
│   ├── core/                   # empresas, usuários, perfis, empresa ativa, sequências, componentes comuns
│   ├── cadastros/              # pessoas, tabelas auxiliares, produtos, embalagens, grupos de produtos
│   ├── financeiro/
│   ├── vendas/                 # orçamentos, pedidos, políticas comerciais, televendas, devoluções, comissões
│   ├── logistica/              # rotas, separação, conferência, romaneio
│   ├── estoque/
│   ├── compras/
│   ├── fiscal/
│   ├── licitacoes/             # empresas habilitadas e documentos, oportunidades, painel de cotação, contratos e atas
│   ├── contabilidade/          # plano de contas, regras de contabilização, lançamentos em partidas dobradas
│   ├── controladoria/          # DRE, rentabilidade, curva ABC, painéis (só leitura)
│   └── tarefas/                # tarefas e processos, sem conversas (do sistema, não por empresa)
├── templates/
│   ├── base.html               # layout: menu lateral, barra superior, seletor de empresa, toasts
│   └── componentes/            # partes reutilizáveis (tabela, filtros, paginação, modal, campos de form)
├── static/
│   ├── css/                    # saída do Tailwind
│   └── js/                     # htmx e alpine (arquivos locais, sem CDN em produção)
├── media/                      # uploads em desenvolvimento (fora do Git)
├── prototipos/                # protótipos navegáveis (HTML estático, tarefas 0.15 e 4.0)
└── docs/
    ├── arquitetura.md, plano_construcao.md, decisoes.md, rastreabilidade.md, duvidas_em_aberto.md
    ├── permissoes.md, parametros.md, rotinas.md, estados.md, glossario.md, requisitos_nao_funcionais.md
    ├── modelo_dados_etapa1.md  # criado na tarefa 0.14
    ├── especificacoes/         # uma por módulo; é a base para implementar
    └── levantamento/           # análises e respostas do dono (insumo, não se implementa direto)
```

### Estrutura de cada app

```
apps/<modulo>/
├── models.py          # ou pasta models/ quando passar de ~400 linhas
├── services.py        # regras de negócio e escrita (criar, alterar, baixar, cancelar)
├── selectors.py       # consultas de leitura reutilizáveis (listagens, filtros, saldos)
├── forms.py
├── views.py           # finas: validam permissão, chamam services/selectors, renderizam
├── urls.py
├── admin.py
├── templates/<modulo>/
│   └── partials/      # fragmentos devolvidos pelo HTMX
└── tests/
    ├── factories.py
    ├── test_models.py
    ├── test_services.py
    └── test_views.py
```

Regra: **view não tem regra de negócio; template não tem regra de negócio; model só tem validações do próprio registro.**

## 2. Núcleo (app `core`)

### 2.1 Models

**Decisão (2026-11-15): não existe a entidade Grupo.** O sistema tem dois tipos de dados: os **compartilhados entre todas
as empresas** (cadastros) e os **de cada empresa** (movimentos e dados do produto por empresa). O acesso do usuário é definido empresa a empresa.

| Model | Campos principais | Observações |
| --- | --- | --- |
| `Empresa` | **matriz (FK para `Empresa`, só nas filiais)**, razao_social, nome_fantasia, cnpj, inscricao_estadual, inscricao_municipal, regime_tributario, **regime de IBS/CBS por semestre** (no DAS ou regular; padrão no DAS, dec. 300), endereço completo (com código IBGE), logo, ativo | CNPJ único no sistema |
| `Usuario` | herda de `AbstractUser`; nome, email (login), **perfis (M2M para `Perfil`)**, **empresa_padrao (FK para `Empresa`)**, **ve_custo, ve_margem, ve_resultado (booleanos)**, ativo | **Modelo de usuário customizado criado na primeira migração** (não dá para trocar depois). Os perfis são do usuário e valem em todas as empresas liberadas para ele |
| `Perfil` | nome, permissões (M2M para `Permission`), **alçadas** (nível de desconto — Vendedor ou Gerente, dec. 389 —, aprovação de compra, liberação de crédito), ativo | Nível de usuário. Ex.: Administrador, Financeiro, Vendedor, Consulta. Cadastrado uma vez |
| `UsuarioEmpresa` | usuario, empresa | **Só diz se o usuário tem acesso à empresa** (existe a linha = com acesso; não existe = sem acesso). Não guarda perfil. Único por (usuario, empresa) |
| `Sequencia` | nome, empresa (opcional), ultimo_valor | Gera códigos sequenciais sem repetir. Sem empresa = sequência única do sistema (ex.: código da pessoa e do produto, que começam no valor dos parâmetros `codigo_pessoa_inicial` e `codigo_produto_inicial`, padrão 100001, dec. 307, 308; o próximo é o maior entre o último + 1 e o valor inicial; depois da importação, continua do maior código importado); com empresa = por empresa (ex.: número do pedido) |

**Acesso do usuário (decisão 2026-11-15): duas escolhas independentes no cadastro do usuário.**
1. **Empresas: com acesso ou sem acesso.** Lista de empresas com caixa de marcar. Não há acesso automático a todas;
   empresa nova não é liberada para ninguém até ser marcada.
2. **Perfis (níveis de usuário): um ou mais**, em seleção múltipla. **Os mesmos perfis valem em todas as empresas
   liberadas**; não existe perfil diferente por empresa.

Regras:
- **Vários perfis somam as permissões** (união): quem tem Financeiro e Vendedor pode tudo o que os dois permitem.
  Não existe perfil que retire permissão de outro.
- O usuário precisa de pelo menos uma empresa liberada e de pelo menos um perfil para entrar no sistema.
- **Parametrização no nível do usuário:** as opções "vê custo", "vê margem" e "vê resultado" ficam no cadastro de cada
  usuário (padrão: desmarcadas), valem em todas as empresas e não dependem do perfil. Um helper único (`pode_ver(usuario, "margem")`)
  é usado por telas, relatórios, exportações e API; nunca se decide isso no template.
- **Empresa padrão:** campo obrigatório no cadastro do usuário, escolhido **entre as empresas marcadas com acesso**.
  É a empresa que o sistema carrega sempre que ele faz login (ver 2.5). Se só uma empresa estiver marcada, ela é a padrão.
- **Cadastros compartilhados** (pessoas, produtos, tabelas auxiliares) são os mesmos em todas as empresas; o que o usuário
  pode fazer neles depende só dos seus perfis.
- **Movimentos e dados por empresa**: o usuário só vê os das empresas liberadas para ele.

Tipos de usuário:
- **Superusuário do sistema:** equipe responsável pelo App. Acessa o admin do Django. Não é usado no dia a dia.
  **Na produção, o admin do Django fica desligado** (variável `ADMIN_HABILITADO`, padrão desligado): as telas do App fazem a
  administração; numa emergência, o `admin` do servidor liga temporariamente e acessa só por túnel SSH.
- **Administrador:** usuário com a permissão `core.gerenciar_usuarios`. Gerencia usuários e perfis pelas telas do App
  e só pode liberar empresas às quais ele mesmo tem acesso.
- **Usuário comum:** acessa as empresas liberadas, com os seus perfis.

**Comercialização (caminho confirmado pelo dono em 2026-11-15):** sem Grupo, todos os cadastros de uma instalação são compartilhados por todas as
empresas dela. Por isso, cada cliente futuro do App terá a **sua própria instalação** (banco de dados e pilha Docker separados),
nunca empresas de clientes diferentes no mesmo banco.

### 2.2 Models base (abstratos)

```python
class ModeloBase(models.Model):
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    criado_por = models.ForeignKey(Usuario, null=True, editable=False, on_delete=models.PROTECT, related_name="+")
    atualizado_por = models.ForeignKey(Usuario, null=True, editable=False, on_delete=models.PROTECT, related_name="+")

class CompartilhadoModel(ModeloBase):   # cadastros: os mesmos para todas as empresas (sem campo de empresa)
    pass

class EmpresaModel(ModeloBase):         # movimentos: pertencem a uma empresa
    empresa = models.ForeignKey(Empresa, on_delete=models.PROTECT)
```

- Todo model de negócio herda de **`CompartilhadoModel` ou `EmpresaModel`**; um teste automático falha se algum model
  novo não herdar de um dos dois (evita esquecer o campo de empresa num movimento).
- `criado_por` e `atualizado_por` são preenchidos automaticamente a partir do usuário da requisição (ver 2.4).

### 2.3 Isolamento entre empresas (o ponto mais crítico)

1. **Middleware `EmpresaAtivaMiddleware`**, após a autenticação:
   - lê a empresa ativa da sessão e confere se o usuário tem `UsuarioEmpresa` ativo para ela;
   - define `request.empresa` e `request.permissoes` (união das permissões dos perfis do usuário; as mesmas em qualquer empresa liberada);
   - grava empresa e usuário num `contextvars` (contexto da requisição).
2. **Managers com filtro automático e "fail-closed":**
   - `EmpresaModel.objects` filtra sempre pela empresa do contexto;
   - **sem contexto definido, a consulta gera erro** (não devolve tudo);
   - `Model.todos` (manager sem filtro) só para admin do sistema, comandos e migrações, usado de forma explícita;
   - `CompartilhadoModel` não tem filtro de empresa: os cadastros são os mesmos em todas.
3. **Ao salvar**, `empresa` é preenchida pelo contexto e não pode ser trocada por formulário.
4. **ForeignKeys em formulários** para movimentos listam só registros da empresa ativa (os managers já garantem isso).
5. **Tarefas em segundo plano e comandos** definem o contexto explicitamente (`with contexto_empresa(empresa):`).
6. **Consultas e telas que alcançam mais de uma empresa** (crédito disponível do cliente, fluxo de caixa consolidado,
   aba "Por empresa" do produto, conta financeira compartilhada e rateio entre empresas, com um título por empresa, dec. 336, 347
   e 348; crédito do cliente usado em outra empresa, com o empréstimo lançado nas duas, dec. 374; disponível em estoque nas outras
   empresas, só consulta, dec. 508) ficam em selectors e services
   próprios, explícitos e testados (os da conta compartilhada, do rateio, do crédito em outra empresa e do disponível nas outras
   empresas entram na tarefa 10.0, antes da segunda empresa, dec. 554); o que é mostrado ou editado por um usuário considera só as empresas liberadas para ele (o lançamento
   automático na empresa de origem do crédito é feito pelo service e mostra ao usuário só o valor usado).
   **Tarefas** (app `tarefas`) não são filtradas pela empresa ativa: aparecem para o solicitante, o responsável, quem acompanha e os
   membros da equipe; o registro vinculado (ex.: pedido) só abre para quem tem acesso à empresa dele (`14_tarefas.md`).
7. **Testes de isolamento obrigatórios** em todo model de movimento (helper comum em `core/tests/utils.py`).

### 2.4 Usuário atual e auditoria

- `contextvars` guarda o usuário da requisição; `ModeloBase.save()` preenche `criado_por`/`atualizado_por`.
- `django-simple-history` em todos os models de negócio: histórico de cada alteração, com usuário e data.
- Tela "Histórico" reutilizável: recebe um objeto e lista as alterações (campo, antes, depois, quem, quando).
- **Consulta geral de auditoria** (dec. 368): período, usuário, operação (inclusão, alteração, inativação), tabela, filtro por campo
  e valor e "só diferenças", com antes e depois de cada campo; exige `core.ver_auditoria`.

### 2.5 Login e empresa ativa

- Login por e-mail e senha; bloqueio temporário após 5 tentativas erradas; a nova senha tem no mínimo 8 caracteres (`tamanho_minimo_senha`) e não repete as 2 últimas;
  o usuário cria e redefine a própria senha por link enviado ao e-mail (o administrador nunca define nem vê a senha, dec. 377);
  a sessão expira após 30 minutos sem uso (`minutos_sessao_inativa`, dec. 378);
  log de acesso de 90 dias na tela do usuário.
- **Trava de movimentação por empresa:** nenhum lançamento com data na data limite ou antes dela (`11_configuracoes.md`).
  Toda escrita com data passa pelo service único de conferência da trava.
- **Após o login, o sistema entra direto na empresa padrão do usuário** (`empresa_padrao`) e traz as informações dela,
  sem tela de escolha. Todo novo login volta para a empresa padrão, mesmo que na sessão anterior ele tenha trocado de empresa.
- Se a empresa padrão deixar de estar liberada para o usuário (ou for inativada), o campo é limpo e o sistema pede a
  escolha de uma empresa no próximo login; o administrador é avisado para definir a nova padrão.
- O próprio usuário pode trocar a sua empresa padrão em "Meu perfil", entre as empresas liberadas para ele.
- Seletor de empresa na barra superior; trocar de empresa recarrega a página inicial.
- Recuperação de senha por e-mail.
- Verificação em duas etapas no login: **não será adotada** (decisão do dono em 2026-11-15).

### 2.6 Permissões

- Permissões do Django por model (`view`, `add`, `change`, `delete`) mais permissões customizadas
  (ex.: `cadastros.inativar_pessoa`, `financeiro.baixar_titulo`, `vendas.liberar_credito`).
- Verificação em dois passos, via um mixin/decorator único: (1) o usuário tem acesso à empresa ativa; (2) a **união das
  permissões dos seus perfis** inclui a permissão pedida
  (`@requer_permissao("cadastros.add_pessoa")`); o menu esconde o que o usuário não pode acessar.
- O backend de permissão customizado lê `request.permissoes`, não os grupos globais do Django.

- **Teste de cobertura de telas:** um teste automático percorre todas as URLs registradas e falha se alguma (exceto login,
  recuperação de senha, `/saude/` e o admin do Django) não exigir login, permissão, módulo ligado e empresa liberada.

### 2.7 Módulos por empresa e rotinas agendadas

- `ModuloEmpresa` (dec. 249): para cada empresa, quais módulos estão ligados (cadastros, estoque, vendas, financeiro, logística,
  compras, fiscal, licitações, contabilidade, controladoria). Módulo desligado some do menu, suas telas e a API recusam acesso e suas rotinas
  agendadas não rodam para aquela empresa. Serve para implantar aos poucos e, no futuro, para os planos da comercialização.
  O módulo de tarefas é do sistema e fica sempre ligado (o teste de cobertura de telas considera isso).
- **Rotinas agendadas** (Celery beat): catálogo, horários e tela de acompanhamento em `docs/rotinas.md`. Toda rotina registra
  início, fim, resultado e erro; falha gera aviso na central de notificações do administrador e e-mail.

### 2.8 Eventos de negócio (levantamento 11)

Para incluir funções novas sem mexer no que já funciona, os services publicam **eventos explícitos** (não se usam signals de
model, que disparam em qualquer gravação, inclusive importação):
- `core/eventos.py`: `publicar("pedido_faturado", empresa_id=..., documento_id=...)` e o registro `@ao_evento("pedido_faturado")`.
- **Na mesma transação** (padrão): o que precisa ficar consistente com a operação (ex.: comissão prevista); erro no tratamento
  desfaz a operação inteira.
- **Depois da gravação** (`depois_do_commit=True`, via Celery): avisos, e-mails e integrações; não rodam se a transação falhar.
- O evento leva só identificadores; quem trata relê os dados. Quem trata não muda o documento de quem publicou: cria os seus registros.
- Eventos da etapa 1: `pessoa_cadastrada`, `pedido_aprovado`, `pedido_faturado`, `pedido_cancelado`, `titulo_criado`,
  `titulo_cancelado`, `titulo_ajustado`, `titulo_baixado`, `baixa_estornada`, `transferencia_entre_contas`, `conta_ajustada`,
  `caixa_fechado`, `credito_cliente_gerado`, `credito_cliente_usado`, `credito_cliente_devolvido`, `entrada_finalizada`,
  `entrada_estornada`, `estoque_ajustado`, `inventario_finalizado`, `custo_recalculado`, `implantacao_saldos`, `pedido_bloqueado`,
  `liberacao_pedida`, `liberacao_respondida` e `conta_bancaria_pessoa_alterada`; na etapa 2, `tarefa_criada` e `tarefa_atualizada`;
  a partir da etapa 4, `devolucao_concluida`. Todos os que mexem no patrimônio são contabilizados (`16_contabilidade.md`).
- Os processos do módulo de tarefas (etapa 2) também podem começar por um evento (ex.: `pessoa_cadastrada`).
- Exemplos: comissões (etapa 4) e nota fiscal (etapa 5) reagem a `pedido_faturado`; o CRM (etapa 7) atualiza a data da última
  venda e o status comercial.

### 2.9 Services únicos (não reimplemente)
Cada regra abaixo existe em um só lugar; os outros módulos chamam essa função.
| Regra | Onde | Observação |
| --- | --- | --- |
| Leitura de parâmetro | `core/services.py` | valor da empresa ou, sem ele, o geral (`docs/parametros.md`) |
| Trava de movimentação | `core/services.py` | recusa data na data limite ou antes (`11_configuracoes.md`) |
| Dia útil e feriados | `core/services.py` | (`11_configuracoes.md`); vencimento em dia não útil conta atraso a partir do dia útil seguinte (`03_financeiro.md`) |
| Próximo número do documento | `core/services.py` | `SequenciaDocumento` por empresa e tipo, com `select_for_update()`; número nunca reaproveitado |
| Liberação por outro usuário e notificação | `core/services.py` | (`11_configuracoes.md`, seção 5) |
| Assinar e conferir PDF com certificado digital | `core/services.py` | e-CNPJ da empresa ou e-CPF do usuário; original preservado (`11_configuracoes.md`, dec. 524) |
| Ver custo, margem e resultado | `core/services.py` | opções do usuário, para telas, relatórios, exportações e API |
| Arredondamento e rateio | `core/numeros.py` | `ROUND_HALF_UP`; a soma das partes é igual ao total |
| Busca em cascata (margem, comissão, lucro desejado, desconto) | `cadastros/services.py` | (`02_produtos.md`) |
| Achar produto por código, código de barras ou SKU | `cadastros/services.py` | (dec. 306) |
| Prontidão fiscal do cadastro (produto e cliente) | `cadastros/services.py` | indicador, relatório Pendências fiscais e conferência antes de transmitir (dec. 471, 499) |
| Conversão de embalagem para unidade mínima | `cadastros/services.py` | o saldo nunca é gravado em embalagem |
| Movimentar estoque, custo médio e recálculo desde uma data | `estoque/services.py` | (`05_estoque.md`) |
| Disponível nas outras empresas liberadas ao usuário | `estoque/selectors.py` | só consulta, exceção controlada (2.3, dec. 508); tarefa 10.0 (dec. 554) |
| Custo de entrada (Simples e Mapa de Cotação) | `compras/services.py` | (`06_compras.md`, `12_licitacoes.md`) |
| Preço sugerido, margem de contribuição e bloqueios do pedido | `vendas/services.py` | (`04_vendas.md`) |
| Crédito disponível do cliente e do grupo, em todas as empresas | `financeiro/selectors.py` | exceção controlada (2.3) |
| Pix dinâmico: gerar, cancelar o anterior e baixar ao pagar | `financeiro/services.py` | um só para o pedido, a cobrança e o caixa; `txid` como chave de idempotência (`03_financeiro.md`, dec. 509) |
| Lançamento contábil balanceado | `contabilidade/services.py` | (`16_contabilidade.md`) |

- **Concorrência:** quem confere e muda saldo (estoque, crédito, caixa, numeração) trava as linhas com `select_for_update()` na
  transação, sempre na mesma ordem (ex.: por id), para duas operações ao mesmo tempo não estourarem o saldo.
- **Idempotência:** toda entrada externa (aviso do Inter, botão do Telegram, fila do app do motorista, planilha importada) grava uma
  chave única; processar de novo não duplica nada.

### 2.10 Velocidade de resposta (dec. 456 e 491)
Toda tela é feita para responder rápido ao usuário (metas em `docs/requisitos_nao_funcionais.md`):
- Listagens paginadas no banco, com `select_related` e `prefetch_related`; o teste da listagem confere o número de consultas
  (`django_assert_max_num_queries`, do pytest-django), para não haver uma consulta por linha.
- Índices nos campos usados em filtros, ordenações e buscas; busca por nome com a extensão `pg_trgm` do PostgreSQL (ligada por
  migração), para o autocompletar ficar em até 0,3 segundo.
- O HTMX troca só a parte da tela que mudou; atualizar um total não recarrega a página.
- Cálculo pesado vai para o Celery (relatórios, lotes, integrações) ou é pré-calculado (painéis, Painel 360); a tela mostra o último
  valor e quando foi calculado.
- Chamada a API externa (Inter, BrasilAPI, Telegram, API fiscal) roda em segundo plano, salvo a consulta que o usuário pediu e espera
  na tela (ex.: buscar CNPJ), com tempo limite curto.
- Antes de cada etapa ir para a produção, as metas são medidas com o `seed_volume`.

## 3. Telas (Django templates + HTMX + Alpine.js)

### 3.1 Padrões de tela

| Padrão | Como funciona |
| --- | --- |
| Listagem | Página com filtros no topo; a tabela é um partial recarregado pelo HTMX ao filtrar, ordenar ou paginar (sem recarregar a página). Cada usuário **escolhe e ordena as colunas** e **salva filtros** com nome, um deles como padrão (dec. 319); a exportação sai com as colunas escolhidas |
| Formulário | Página própria para incluir/alterar; erros devolvidos no mesmo partial; botões Salvar, Cancelar, Histórico |
| Abas | Cadastros grandes (ex.: Pessoa) usam abas; cada aba carrega seu conteúdo via HTMX |
| Sub-tabelas | Contatos, endereços, itens de pedido: lista editável com incluir/alterar/remover linha via HTMX |
| Confirmação | Ações destrutivas (inativar, cancelar, estornar) pedem confirmação em modal |
| Avisos | Mensagens de sucesso/erro em toast no canto da tela |
| Busca em campo | Campos de FK com muitos registros (pessoa, produto) usam busca com autocompletar via HTMX; o campo de produto aceita código, código de barras ou SKU (dec. 306) |

- **Identidade visual** (dec. 516): tema com as cores da Mandey, fonte Inter, logos e o uso de cada cor (laranja só para destaque;
  situações pela cor do sentido) em `docs/identidade_visual.md`.
- **Protótipo aprovado** (`prototipos/`, dec. 557): o HTML validado com a equipe da Mandey é o ponto de partida dos templates e dos
  componentes; a tela nova segue o protótipo, sem refazer o layout.
- **Parte 1B** (dec. 555): a busca global, os favoritos e as telas recentes e as colunas e os filtros salvos entram na tarefa 1.43,
  logo depois da virada.
- Alpine.js só para comportamento local (abrir/fechar, mostrar campo condicional, máscaras).
- **Atalhos de teclado padrão** (dec. 281; os do sistema atual, dec. 449), iguais em todas as telas e mostrados no rodapé da tela, para digitar sem o mouse:

  | Tecla | Ação |
  | --- | --- |
  | F2 | Buscar (produto, cliente) |
  | F4 | Histórico do cliente (no orçamento e no pedido) |
  | F6 | Alterar a linha selecionada |
  | F8 | Ação principal do documento (aprovar, faturar, baixar), com confirmação |
  | F9 | Imprimir |
  | F10 | Gravar |
  | Insert | Incluir linha (item, contato, endereço) |
  | Delete | Excluir a linha selecionada, com confirmação |
  | Esc | Fechar janela ou cancelar |
  | Alt+1 a Alt+9 | Ir para a aba do formulário (pedido, cadastros), na ordem das abas |
  | Setas e Enter | Navegar na grade e confirmar |

  F1, F3, F5, F11, F12 e Ctrl+P ficam com o navegador. Uma função única em Alpine.js registra os atalhos da tela.
- Máscaras: CPF/CNPJ, CEP, telefone, valores (R$ 1.234,56), datas (dd/mm/aaaa).
- Valores e datas sempre no formato brasileiro na tela; no banco, `Decimal` e `date`.
- Layout responsivo: usável em notebook e tablet; no **celular**, consultas, separação e conferência (o celular é o coletor)
  e o app do motorista (seções 3.4 e 3.5).
- **Usabilidade** (levantamento 15):
  - **Tela inicial por perfil** (dec. 439): vendedor vê os clientes a contatar hoje, orçamentos vencendo e pedidos pendentes; financeiro,
    vencimentos e conciliações; comprador, sugestões e notas a dar entrada; gestor, os painéis que pode ver.
  - **Busca global** (dec. 440): Ctrl+K, de qualquer tela, acha as telas do menu e cliente, produto, pedido, título ou nota por código, nome, CNPJ ou EAN,
    respeitando permissões e empresa ativa.
  - **Bloqueio que explica** (dec. 441): a mensagem diz o motivo em português simples e traz o botão "Pedir liberação"
    (`11_configuracoes.md`, seção 5).
  - **Empresa ativa sempre visível** (dec. 442): nome e cor da empresa no topo; as telas já vêm com a empresa ativa; aviso claro quando a
    ação mexe em outra empresa. **Ambiente visível** (dec. 371): faixa colorida em Desenvolvimento e Homologação e a versão no rodapé.
  - **Listas** (dec. 443): totais no rodapé, ações na própria linha e abertura já filtrada (ex.: hoje, minha empresa), além das colunas
    e dos filtros salvos (3.2). **Favoritos** no menu e **telas recentes**, por usuário.
  - **Menu lateral recolhível** (dec. 522): à esquerda, com ícone e texto, só com os módulos ligados na empresa e permitidos ao
    usuário; favoritos e recentes no topo. Recolhido, mostra só os ícones, com o nome ao passar o mouse; aberto ou recolhido é
    escolha do usuário, guardada no cadastro dele (vale em qualquer computador). No tablet e no celular, vira gaveta (botão ☰).
    A barra superior fica para o contexto: caminho da tela, empresa ativa, notificações e usuário.
  - **Formulários enxutos** (dec. 444): campos essenciais primeiro e o resto em "mais opções"; orçamento e pedido já nascem em Rascunho,
    e nos demais formulários o que foi digitado fica guardado no navegador até salvar.
  - **Nomes claros** (dec. 446): termos do glossário (Pessoa, Custo médio, Baixa em lote). A ajuda de cada tela fica para o fim do
    projeto (dec. 513, tarefa 11.9).
  - **Tela vazia que orienta** (levantamento 18): lista sem registros diz para que a tela serve e traz o próximo passo (incluir ou
    importar).
  - **Enviar com um clique** (dec. 447): orçamento, pedido, boleto e segunda via por e-mail ou WhatsApp (link com texto pronto, sem API
    paga), com registro na linha do tempo do cliente.
  - **Código de barras em tudo** (dec. 452): leitor USB ou câmera no pedido, no balcão, no inventário, na conferência e na separação.
  - **Segundo plano** (dec. 454): relatórios pesados, notas e boletos em lote, busca de notas na SEFAZ e e-mails rodam no Celery; o
    usuário continua trabalhando e é avisado ao terminar.
  - **Celular** (dec. 445): Painel 360, pedido, aprovações, inventário e conferência funcionam no celular como página instalável (PWA,
    como o app do motorista).

### 3.2 Componentes reutilizáveis (`templates/componentes/`)

tabela com ordenação, paginação e escolha de colunas · barra de filtros com filtros salvos · campo de formulário com erro · modal · toast ·
botão com confirmação · badge de situação (cores) · área de upload · aba · histórico.

**Tela genérica de tabela simples** (dec. 556): uma listagem e um formulário montados a partir do model (campos, filtros, permissão,
exclusão lógica e histórico), usados pelas tabelas só com código, nome e poucos campos (segmento, setor, tipo de endereço, unidade,
marca, motivos, categorias, canais, marcadores, feriados e outras), em vez de uma tela feita para cada uma; tabela com sub-tabela ou
dados por empresa tem tela própria, partindo dos mesmos componentes.

**Colunas e filtros salvos** (dec. 319): `PreferenciaListagem` (usuário, tela, colunas visíveis e ordem) e `FiltroSalvo` (usuário,
tela, nome, filtros, padrão, **datas relativas** como "hoje − 7 dias" e visibilidade só para mim ou para todos — dec. 357). São do usuário e valem em todas as empresas; filtro que cita registro de outra empresa é ignorado.
Colunas de custo, margem e resultado só aparecem para quem tem `ve_custo`, `ve_margem` e `ve_resultado`; a exportação de pessoas
continua exigindo `cadastros.exportar_pessoas`.

### 3.3 Impressão e exportação

- Listagens exportam para Excel (CSV/XLSX) e PDF. Listagens de **pessoas, contatos e motoristas** só exportam com a permissão
  `cadastros.exportar_pessoas` (dec. 301).
- Documentos (pedido, recibo) com template de impressão próprio (HTML → PDF).
- **Relatórios por configuração** (dec. 561, tarefa 1.10): um componente único, em que cada relatório é uma configuração (consulta,
  colunas, filtros, agrupamento com subtotais e totais), em vez de uma tela feita à mão para cada um; tela paginada, os pesados no
  Celery (2.10) e as colunas de custo, margem e resultado pelas opções do usuário. É a base do criador de relatórios da etapa 9.
- **XLSX** (dec. 561): todo relatório exporta em XLSX, com números, datas e totais como valores do Excel (não como texto), e em
  PDF.

### 3.4 Dispositivos e impressão (dec. 253)

| Dispositivo | Uso | Como |
| --- | --- | --- |
| **Celular Android (Chrome)** | Coletor: separação, conferência, contagem; app do motorista | Leitura de código de barras pela **câmera**, com o leitor nativo do Chrome (`BarcodeDetector`); se algum aparelho não suportar, usa a biblioteca **ZXing** (aprovada, dec. 269) |
| **Samsung Galaxy Tab S10** | Depósito e expedição | Mesmas telas do celular, com mais espaço |
| **Elgin L42 Pro Full** | Etiquetas de produto e de volume | PDF no tamanho exato da etiqueta (tamanhos definidos no desenvolvimento, dec. 270), impresso pelo driver da impressora no computador do depósito |
| **Epson TM-T20** | Cupom de 80 mm (balcão, recibo) | Página HTML no formato 80 mm, impressa pelo navegador com o driver da impressora |

- **Fotos** (comprovantes de entrega e anexos tirados pelo celular): reduzidas no próprio aparelho antes do envio
  (lado maior com 1600 px, JPEG, cerca de 300 KB) e **guardadas por 5 anos** (dec. 251); uma rotina mensal apaga as mais antigas.
  Estimativa: 15 a 20 GB de fotos por ano com 3 motoristas.

- **Impressão direta:** nos computadores do depósito e do balcão, o Chrome imprime direto na impressora padrão, sem a janela
  de impressão (atalho do Chrome com a opção `--kiosk-printing`), para etiquetas, pedidos e cupons saírem com um clique.

### 3.5 App do motorista (dec. 250)

- Página instalável no celular (PWA), com login próprio do motorista, que vê só as viagens dele.
- **Funciona sem sinal:** ao carregar a viagem, os dados das paradas ficam no aparelho (IndexedDB); resultados, fotos, assinatura,
  GPS e recebimentos ficam numa fila local e são enviados quando a internet volta, sem duplicar (cada registro tem identificador único).
- Exceção controlada à regra de "mínimo de JavaScript": um service worker e um script próprio pequeno, sem framework.
- **Aba Tarefas** (dec. 320, 472): as tarefas do motorista e da equipe dele (`14_tarefas.md`); sem sinal, o comentário fica na fila.
- Fluxo e regras: `especificacoes/08_logistica.md`.
- **App de força de vendas** (tarefa 11.2, dec. 501): segue o mesmo modelo sem sinal — pacote do dia no aparelho (clientes da
  carteira, catálogo, preços da tabela de cada cliente, limite, títulos em aberto e histórico) e pedidos e visitas numa fila local,
  enviados sem duplicar (`especificacoes/04_vendas.md`, seção 6).

### 3.6 Mapas

Mapa dos clientes na montagem da carga com **Leaflet + OpenStreetMap** (gratuitos, arquivos estáticos, sem chave de API).
A navegação do motorista abre o **Google Maps** por link (sem API paga).

## 4. Integrações externas

| Integração | Uso | Observações |
| --- | --- | --- |
| BrasilAPI / ViaCEP | Busca de CEP e de CNPJ; feriados nacionais | Timeout curto; se falhar, o usuário preenche manualmente |
| API fiscal (escolha na tarefa 4.10; candidatas no levantamento 21, dec. 519 e 520) | NF-e, NFC-e, manifestação do destinatário; MDF-e no futuro (sem NFS-e, dec. 326) | Ver `especificacoes/07_fiscal.md` |
| API de tributação (a própria API fiscal, se tiver, ou outra, na tarefa 4.10) | Tributação indicada pelo NCM no cadastro do produto (dec. 117, 520, 521) | Só sugestão: o grupo tributário validado com o contador continua valendo; chamada só quando o usuário pede |
| Comprasnet.BA | Dispensas novas e resultados | **O App não acessa o portal.** A coleta é feita por uma rotina do Claude no Windows do usuário; o App só importa as planilhas geradas. Ver `especificacoes/12_licitacoes.md` |
| Banco Inter (API) | Boleto, Pix de cobrança, baixa automática, extrato, pagamentos em lote (etapa 3) | Credenciais por empresa, criptografadas. Ver `especificacoes/03_financeiro.md` |
| API própria (Django REST Framework) | Força de vendas e portal B2B (futuro) | Construída com o módulo de vendas; mesmas regras do pedido digitado; cada integração usa um **usuário técnico** com permissão só para a sua tarefa, nunca o login de uma pessoa (dec. 438) |
| E-mail (SMTP) | Recuperação de senha, notificações, envio de documentos | **Hostinger** (dec. 363, no lugar do Google Workspace da dec. 302), com usuário próprio do App e SPF, DKIM e DMARC no domínio; trocar de serviço é só mudar o `.env` |
| Telegram (robô) | Notificações e liberações com os botões Aprovar e Recusar (dec. 355, 427) | Um robô do sistema; o usuário vincula a conta por código gerado no App e é desvinculado ao ser inativado; chamadas à API do Telegram com `httpx` (sem biblioteca nova); desligado na homologação |

Toda integração fica num módulo próprio (`apps/<modulo>/integracoes/`), com interface simples e testes usando respostas simuladas (sem chamar a API real nos testes).

## 5. Dependências previstas

Precisam de aprovação antes de serem adicionadas (regra do `CLAUDE.md`). Lista inicial proposta:

| Pacote | Para quê |
| --- | --- |
| Django 5.2, psycopg | framework e conexão PostgreSQL |
| django-environ | configuração via `.env` |
| django-simple-history | histórico de alterações |
| django-htmx | integração com HTMX |
| Pillow | imagens (fotos, logos, anexos) |
| filetype | validar tipo real de arquivos enviados |
| httpx | chamadas a APIs externas |
| whitenoise, gunicorn | arquivos estáticos e servidor em produção |
| openpyxl / weasyprint | exportar Excel e gerar PDF |
| pytest, pytest-django, factory_boy, ruff | testes e qualidade |
| pytest-xdist | testes em paralelo; com o banco de teste reaproveitado entre as rodadas (`--reuse-db`) e o hash de senha rápido nos testes, mantém o ciclo curto (dec. 563) |
| mypy, django-stubs, pytest-cov | conferência dos type hints e cobertura mínima de 90% nos `services.py`, no CI (dec. 489; o django-stubs é o que faz o mypy entender o Django) |
| drf-spectacular | contrato OpenAPI da API, a partir da etapa 7 (dec. 490) |
| pytest-playwright | testes de navegador dos fluxos principais (pedido, baixa, caixa), no desenvolvimento e no CI (dec. 303) |
| celery + redis | tarefas em segundo plano e rotinas agendadas, **desde a etapa 1** |
| cryptography | guardar criptografados senhas de e-mail, tokens, credenciais do Inter e certificado A1 |
| pyHanko | assinatura digital de PDF no padrão ICP-Brasil (PAdES) e conferência de assinaturas, a partir da etapa 2 (dec. 524) |
| python-barcode, segno | código de barras e QR Code em etiquetas, romaneios e no Pix do pedido, da cobrança e do caixa (dec. 509) |
| num2words | valor por extenso no recibo |
| Chart.js, Leaflet, ZXing (JavaScript, arquivos estáticos) | gráficos dos painéis; mapa da montagem de carga; leitura de código de barras pela câmera quando o leitor nativo falhar (dec. 269) |

Arquivos enviados (anexos, fotos, XMLs) ficam no **disco do próprio servidor** (volume `media`), sem serviço de armazenamento externo.

Tailwind CSS 4 + daisyUI 5: via executável standalone do Tailwind (sem Node.js), com o build rodando no Docker; tema da marca em
`docs/marca/tema_mandey.css` e fonte Inter no próprio servidor, sem CDN (`docs/identidade_visual.md`).

**Lista aprovada pelo dono em 2026-11-17 (dec. 248); Playwright aprovado em 2026-11-18 (dec. 303); pytest-xdist em 2026-11-29 (dec. 563).** Qualquer biblioteca fora dela continua precisando de aprovação.

## 6. Ambientes e publicação

**Decisão (2026-11-15): hospedagem exclusivamente em um servidor Ubuntu, que serve todos os recursos do sistema.**
Não usamos banco gerenciado, armazenamento S3 nem plataformas prontas.

**Decisão (2026-11-15): os três ambientes ficam no mesmo servidor, isolados entre si.**

| Ambiente | Quem usa | Onde roda | Banco e dados |
| --- | --- | --- | --- |
| **Desenvolvimento** | Dono + Claude Code | Usuário Linux `dev`, Docker **rootless** próprio | Banco próprio, **só dados fictícios** (`seed_demo`) |
| **Homologação** | Usuários-chave testando | Pilha `app-homolog` (Docker do sistema), `homologacao.mandey.com.br` (sugerido) | Banco e volumes próprios; pode receber cópia do último backup de produção (6.7) |
| **Produção** | As empresas | Pilha `app-prod` (Docker do sistema), `app.mandey.com.br` | PostgreSQL em container, dados reais |

Caminho do código: desenvolvimento → GitHub → homologação → produção. Nunca se edita código direto em homologação ou produção.

### 6.1 Servidor

- Ubuntu Server 24.04 LTS, VPS com data center no Brasil.
- **Hostinger KVM 4** (dec. 523): **4 vCPU, 16 GB de RAM e 200 GB NVMe**, data center no Brasil, já com os 16 GB que os três
  ambientes juntos pedem na virada (dec. 252: 10 usuários simultâneos e 3 motoristas, somando as empresas).
- **Quando passar para o KVM 8** (8 vCPU, 32 GB, 400 GB, pelo painel, em até 10 minutos, mantendo os arquivos): memória acima de 80%
  por vários dias, disco acima de 70%, telas fora das metas de `docs/requisitos_nao_funcionais.md` por falta de recurso ou mais
  usuários do que o dimensionado. O KVM 8 é o último degrau da Hostinger; depois dele, a mudança é para outro servidor (6.6).
- Tudo roda em Docker Compose. Nada da aplicação é instalado direto no sistema.

### 6.2 Usuários do servidor e isolamento do desenvolvimento

| Usuário Linux | Para quê | Docker | Acesso |
| --- | --- | --- | --- |
| `admin` (com sudo) | Administrar o servidor, produção, homologação, backups | Docker do sistema | Tudo. Usado só para administração, nunca para programar |
| `deploy` | Publicação automática (GitHub Actions) | Docker do sistema | Só as pastas das pilhas `app-homolog` e `app-prod` |
| `dev` (sem sudo) | Programar: VS Code Remote-SSH e Claude Code | **Docker rootless** (daemon próprio do usuário) | Só a própria pasta `/home/dev` |

Só o `admin` e o `dev` são usuários de pessoas (dec. 571): o root entra uma única vez, pela senha, para criar o `admin`, e depois
fica travado, sem senha, sem chave e sem login pelo SSH. O `deploy` está na pergunta 572 (`docs/duvidas_em_aberto.md`).

Regras do isolamento (valem desde o primeiro dia, exceto o limite de recursos):
- O usuário `dev` **não enxerga os containers nem os volumes** de produção e homologação: o Docker rootless é um daemon
  separado, e `dev` não pertence ao grupo `docker` nem tem `sudo`.
- `dev` não tem permissão de leitura nas pastas das pilhas, nos volumes, nos backups nem nos arquivos `.env` de produção e homologação.
- **Limite de CPU e memória** para tudo o que `dev` executa (fatia do systemd), para testes e builds não deixarem a produção lenta.
  **É a única regra que não vale desde o início: o limite é ativado no momento em que a produção entrar no ar** (tarefa 1.42, virada da piloto);
  antes disso, o desenvolvimento usa o servidor sem limite.
- O ambiente de desenvolvimento **não é exposto na internet**: o acesso às telas é por túnel SSH (encaminhamento de porta do VS Code).
- Chaves separadas: `dev` tem a própria chave SSH e a própria chave do GitHub; não conhece senhas nem chaves de produção.
- **Dados reais nunca entram no desenvolvimento.** Se for indispensável, só cópia anonimizada, gerada pelo `admin`.
- O Claude Code roda sempre como `dev`. Ele não tem como alcançar produção, homologação ou backups, mesmo por engano.

### 6.3 Serviços no servidor (pilha de produção)

| Serviço | Função |
| --- | --- |
| `proxy` (Caddy) | Entrada única: HTTPS automático (Let's Encrypt), redireciona para a aplicação |
| `web` (Django + gunicorn) | Aplicação; arquivos estáticos via whitenoise |
| `db` (PostgreSQL 16) | Banco de dados; **nenhuma porta publicada no servidor** (nem em 127.0.0.1): só os containers da própria pilha o alcançam |
| `redis` | Fila e cache; com senha e sem porta publicada no servidor |
| `worker` e `beat` (Celery) | Tarefas em segundo plano e rotinas agendadas (`docs/rotinas.md`) |
| Volumes | `pgdata` (banco), `media` (anexos e XMLs), `backups` |

A pilha de homologação repete `web`, `db`, `redis` e `worker` com volumes próprios, usa o mesmo `proxy`
e tem **limite de memória e CPU**, para que um teste nunca derrube a produção. Pode ficar desligada fora dos períodos de teste.
Como pode conter dados reais, tem acesso restrito (login obrigatório, mesmos cuidados da produção) e uma faixa visível
"HOMOLOGAÇÃO" em todas as telas.

**Usuário de teste `mandey`** (dec. 283): login compartilhado **só na homologação**, para os usuários-chave testarem cada bloco
da etapa 1 enquanto o próximo é construído. Senha forte, perfis limitados ao que está em teste, nunca criado na produção.
Como o login é compartilhado, a auditoria não identifica a pessoa; quando a homologação tiver cópia da produção, usar
`atualizar_homologacao --anonimizar`.

### 6.4 Ambiente de desenvolvimento

- Projeto em `/home/dev/projetos/app`, com Docker Compose rootless: `web`, `db`, `redis`, `worker` e `beat`.
- No computador do dono: apenas VS Code com a extensão Remote-SSH. Nada do projeto fica instalado no Windows.
- Sessões longas do Claude Code (Max recomendado, dec. 553) rodam em `tmux`, para continuarem se a conexão cair.
- **Remote Control** (dec. 558): a sessão de trabalho, no `tmux`, fica ligada ao app Claude do celular do dono, com aviso quando o
  Claude Code precisa de resposta ou termina; a conexão é só de saída (nenhuma porta aberta no servidor), e só aparelhos verificados
  controlam a sessão (Require trusted devices).
- **Cópia de revisão** (dec. 552, tarefa 1.1): `scripts/revisar.sh <branch>` abre o branch de um pull request em
  `/home/dev/projetos/app-revisao` (`git worktree`), com banco próprio (`seed_demo`) e a porta 8001, que o dono abre pelo
  encaminhamento de porta do VS Code; o desenvolvimento segue na pasta principal, sem ser afetado.
- Banco criado e populado com `seed_demo`; pode ser apagado e recriado a qualquer momento.

### 6.5 Segurança do servidor

- Firewall (`ufw`): só as portas 22, 80 e 443.
- SSH só por chave, sem login de root e sem senha; root travado (dec. 571); `fail2ban` ativo.
- Atualizações de segurança automáticas (`unattended-upgrades`).
- HTTPS obrigatório; `DEBUG=False`; `SECRET_KEY` e senhas só em variáveis de ambiente (`.env` fora do Git).
- **Cloudflare** (plano gratuito) na frente do servidor, como DNS e escudo (dec. 433), no fim do desenvolvimento (tarefa 10.2,
  dec. 551); até lá, o HTTPS é do Caddy, direto; banco e Redis nunca expostos à internet.

### 6.6 Backup e recuperação

- **Backup diário completo** do banco (`pg_dump`), no volume `backups`: 7 diários, 4 semanais e 12 mensais (dec. 435).
- **Backup contínuo do banco** (dec. 245): arquivamento contínuo do PostgreSQL (WAL) com ferramenta própria do servidor
  (ex.: pgBackRest), enviado ao Google Drive **a cada 15 minutos**. Se o servidor for perdido, perdem-se no máximo 15 minutos;
  a restauração pode voltar o banco a um horário escolhido (útil após um erro grave de operação).
- **Arquivos** (`media`: anexos, XMLs, fotos): cópia **incremental** para o Drive (só o que mudou), com versões por 30 dias;
  não se copia a pasta inteira todo dia.
- **Cópia externa automática no Google Drive (obrigatória).** Com um servidor único, um backup que fica só nele
  se perde junto com o servidor (falha de disco, invasão, exclusão da conta). Por isso:
  - logo após o backup diário, os arquivos são enviados automaticamente para uma pasta do Google Drive (via `rclone`);
  - os arquivos são **criptografados antes do envio** (contêm dados pessoais e financeiros); a chave fica guardada
    fora do servidor e fora do Drive, em local definido pelo dono;
  - conta Google da empresa, com espaço suficiente e verificação em duas etapas; acesso do servidor restrito à pasta de backup;
  - mesma retenção no Drive: 7 diários, 4 semanais e 12 mensais;
  - **alerta por e-mail se o envio falhar** ou se passar mais de 24 horas sem cópia nova no Drive;
  - o teste mensal de restauração usa a **cópia do Drive**, não a local.
- Snapshot do servidor no provedor, quando disponível.
- Procedimento de restauração escrito e **testado todo mês** (na pilha de homologação).
- **Script de reconstrução do servidor:** a partir de um VPS novo, prepara o sistema (usuários, firewall, Docker, pilhas) e
  restaura o último backup do Drive. Meta: sistema de volta em até **4 horas** (RTO). Testado na etapa 0 e a cada 6 meses.
- Servidor único é ponto único de falha: se ele parar, o sistema para. O tempo de volta depende do backup e do procedimento acima.

### 6.7 Rotina manual: atualizar a homologação com o último backup de produção

Script `atualizar_homologacao`, **disparado manualmente** pelo usuário `admin` (nunca automático, nunca pelo `dev`).
Também pode ser disparado por um botão manual no GitHub Actions, com aprovação do dono.

O que a rotina faz, nesta ordem:
1. Pede confirmação e mostra a data do backup que será usado (o **último backup de produção** concluído com sucesso).
2. Para os serviços `web` e `worker` da homologação.
3. Apaga o banco da homologação e restaura o backup de produção nele; copia também os arquivos (`media`).
4. Aplica as migrações da versão de código que está em homologação.
5. **Neutraliza as integrações**, para a homologação nunca agir no mundo real:
   - fiscal: ambiente forçado para Homologação; certificado e token de produção removidos (nenhuma nota real pode ser emitida);
   - e-mail: envio desviado para uma caixa de teste (nenhum cliente recebe mensagem);
   - bancos, boletos, Pix e demais integrações: desativados ou em modo de teste;
   - Telegram: robô de produção desligado (ninguém recebe aviso nem pedido de liberação);
   - rotinas agendadas que enviam avisos: desativadas.
6. Religa os serviços e registra em log quem executou, quando e qual backup foi usado.

Regras:
- **Sentido único:** produção → homologação. O script recusa qualquer outro destino e nunca escreve em produção.
- Não altera o backup de origem.
- **Mascaramento obrigatório** (dec. 434): logo após restaurar, CPF, telefones e e-mails viram dados fictícios, e certificados e senhas
  são trocados pelos de teste. A opção `--anonimizar` também troca nomes e CNPJs.
- Os dados da homologação passam a ser dados reais: valem as mesmas regras de acesso e de LGPD da produção.
- O teste mensal de restauração (6.6) usa esta mesma rotina, apontando para a cópia do Google Drive.

### 6.8 Publicação e monitoramento

- GitHub Actions: roda testes, ruff, mypy, a cobertura (mínimo de 90% nos `services.py`, dec. 489), `manage.py check --deploy` (configuração segura de produção) e a conferência da documentação
  (`docs/ferramentas/conferir_docs.py`); se passar, publica por SSH
  (usuário `deploy`) primeiro em homologação e, após aprovação do dono, em produção. Só publica o commit da `main` que veio do merge
  de um pull request (a conta do GitHub é gratuita e não protege a `main`, dec. 564); push direto na `main` não é publicado e gera
  aviso ao dono.
- **Alertas de segurança das dependências** pelo próprio GitHub (Dependabot), sem biblioteca nova; atualização aprovada pelo dono.
- **Monitor externo de disponibilidade** (dec. 246), gratuito (ex.: UptimeRobot): consulta o endereço `/saude/` a cada 5 minutos
  e avisa por e-mail se o sistema cair — o próprio servidor não consegue avisar que caiu. `/saude/` confere banco, Redis e Celery.
- Alertas internos: disco acima de 80%, falha no backup ou na cópia para o Drive, rotina agendada com erro; vão por e-mail **e pelo
  Telegram** do administrador, como o aviso de sistema fora do ar do monitor externo (dec. 480); logs com rotação;
  erros 500 enviados por e-mail ao administrador.

### 6.9 O que continua externo (por natureza)

API fiscal (SEFAZ/prefeituras), consulta de CEP e CNPJ, envio de e-mail (Hostinger, dec. 363; servidor de e-mail próprio
não é recomendado, porque as mensagens costumam cair em spam), GitHub (código e publicação),
Google Drive (somente como destino da cópia externa do backup), monitor externo de disponibilidade, Telegram (notificações e
liberações) e Cloudflare (DNS e escudo, a partir da tarefa 10.2).

## 7. Segurança e LGPD

- Dados de pessoas são dados pessoais: acesso só por permissão, histórico de alterações, exportação só com permissão própria
  (dec. 301). Sem anonimização de pessoa física e sem aviso de privacidade no app do motorista (dec. 301).
- Senhas com o hash padrão do Django; nunca registrar senhas ou tokens em log.
- Anexos privados, servidos só por view autenticada.
- Certificado digital A1, senhas de e-mail, credenciais do Inter e token do Telegram guardados criptografados (`cryptography`), com a
  chave fora do banco (no `.env`); nunca exibidos depois de salvos; alteração só com permissão própria e sempre registrada (dec. 432).
- Política de retenção e exclusão de dados definida antes da comercialização.

## 8. Fluxo de trabalho com o Claude Code e Git

- **Aprovação por bloco** (dec. 491, 552; passo a passo em `docs/plano_construcao.md`, "Como trabalhar com o Claude Code"): o plano
  do bloco vai num pull request próprio, em `docs/blocos/`, com as dúvidas no topo, e o merge do dono aprova o bloco inteiro.
- **Um branch e um pull request por tarefa** (ex.: `tarefa/1.17-contatos`), com o commit e o pull request feitos sem pedir, depois do
  `/conferir` e do revisor automático (dec. 560); a tarefa é marcada no plano no próprio pull request. Enquanto a tarefa anterior não tem merge, a seguinte nasce do branch
  dela e aponta para ele, com no máximo 3 pull requests abertos. O dono faz o merge com **merge commit** (squash e rebase desligados no
  repositório); o GitHub apaga o branch e passa o pull request seguinte para a `main`. Depois do merge, a publicação em homologação é
  automática.
- **Travas:** o Claude Code nunca faz merge, push na `main` nem force push. O `.claude/settings.json` bloqueia esses comandos e o
  `sudo` em qualquer modo; o hook `.githooks/pre-push` recusa push na `main`; o token do `gh` abre pull requests, mas não faz merge (para
  o merge, a API do GitHub exige escrita no código, que ele não tem); e o CI só publica o merge de pull request (6.8, dec. 564).
- **Comandos** em `.claude/commands/`: `/bloco` (plano do bloco), `/executar-bloco` (as tarefas do bloco em série, dec. 559),
  `/tarefa` (uma tarefa até o pull request) e `/conferir` (ruff, mypy, testes, cobertura, consultas das listagens e conferência da
  documentação).
- **Subagentes** em `.claude/agents/` (dec. 559, 560): o `implementador` faz uma tarefa até o commit, numa conversa limpa; o
  `revisor`, que não viu o código ser escrito, confere a diferença contra as regras do `CLAUDE.md` (isolamento, `Decimal`,
  `select_for_update`, camadas, permissões, consultas e testes) e só aponta; o que não for corrigido vai no pull request.
- **Hooks do Claude Code** (dec. 545), em `.claude/settings.json` e `.claude/hooks/`: depois de cada arquivo Python editado,
  `ruff format` e `ruff check --fix`; ao encerrar a resposta, com arquivo Python alterado, os testes rápidos (sem os de
  navegador), e a falha volta para o Claude corrigir.
- **Cópia de revisão** (6.4): o dono testa o pull request numa segunda pasta, enquanto o Claude Code segue na tarefa seguinte.
- **Sugestões** em `docs/sugestoes.md`, lidas e respondidas pelo dono uma vez por semana.
- Commits pequenos e descritivos, em português.
- **Roteiro de homologação por bloco** (dec. 548), em `docs/homologacao/`, para os usuários-chave testarem cada bloco.
