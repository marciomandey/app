# Especificação — Controladoria e painéis (app `controladoria`)

**App Django:** `controladoria` · **Etapas:** 9 (os relatórios de cada módulo nascem com ele)

Transforma os dados operacionais em visão gerencial. Não cria movimentos: só lê os outros módulos, por selectors próprios.
Tudo respeita as empresas liberadas para o usuário; visões consolidadas somam só essas empresas.

## 1. DRE gerencial por competência (decisão 2026-11-15)
- Regime de **competência**: receitas e despesas entram no mês em que ocorreram (data de competência), não no mês do pagamento.
  A visão de caixa continua disponível no fluxo de caixa (`03_financeiro.md`).
- Estrutura montada sobre o plano de contas (`CategoriaFinanceira`), configurável:
  Receita bruta de vendas → (−) devoluções e impostos sobre vendas → **Receita líquida** → (−) **Custo das mercadorias vendidas**
  (custo médio gravado em cada item faturado) → **Lucro bruto** (e a margem bruta, em % da receita líquida) → (−) despesas comerciais (comissões, fretes de entrega,
  bonificações), administrativas → **EBITDA** (resultado antes de juros, impostos sobre o lucro, depreciação e amortização;
  decisão 121) → (−) depreciação e amortização, despesas e receitas financeiras, impostos sobre o lucro → **Resultado**.
  O DRE é montado sobre o **plano de contas** (contas de receita e despesa), no modelo aprovado com ele (dec. 492); as categorias
  do plano financeiro chegam a ele pela conta ligada a cada uma (de-para, `03_financeiro.md`). Vale a linha do DRE de cada conta de
  `docs/dados/plano_de_contas.csv`: receita bruta, deduções (Simples Nacional, devoluções e
  descontos), custos das vendas, despesas com vendas, com entrega e frota, com pessoal, administrativas e tributárias, outras receitas e
  despesas operacionais, EBITDA, depreciação e amortização, receitas e despesas financeiras e tributos sobre o lucro (fora do Simples).
  Contas de ativo, passivo e patrimônio líquido (compra de mercadorias, empréstimos, retiradas dos sócios, saldo de implantação) não
  entram no DRE. As empresas não lançam depreciação (dec. 341): a linha fica zerada, e o EBITDA é igual ao resultado operacional.
  Despesas rateadas entre empresas entram no DRE de cada uma pela sua parte (dec. 336).
  **Sem contar duas vezes:** receita de vendas, custo das mercadorias vendidas, devoluções e sobras e perdas de estoque vêm dos
  módulos de vendas e estoque; os títulos dessas contas (ex.: o título a receber da venda) não entram de novo no DRE.
- Por empresa e consolidado; por mês, com comparação com o mês anterior e o mesmo mês do ano anterior; por centro de custo.
- Cada linha abre o detalhe dos lançamentos que a compõem.
- Ajustes de títulos (acréscimos, descontos, juros, multas) entram nas linhas das suas categorias; principal de empréstimos não entra
  (categorias patrimoniais), só os juros. Orçado × realizado por categoria e centro de custo: `03_financeiro.md`.
- Fechamento mensal: depois de fechado, o mês não aceita lançamentos com competência nele sem permissão própria.

### Detalhe de vendas, custo e lucro bruto (dec. 493 e 497)
No DRE, as linhas **receita bruta**, **deduções**, **receita líquida**, **custo das vendas** e **lucro bruto** têm a opção
**Detalhar por categoria e canal**: cada **categoria** (o micro negócio escolhido em cada venda) com o seu subtotal e, abaixo dela,
os **canais** usados nela, com o **lucro bruto em destaque** em cada linha:
```
Categoria 1          receita líquida   custo   LUCRO BRUTO   margem %
    Canal 1
    Canal 2
Categoria 2
    Canal 1
    Canal 2
```
Colunas: receita bruta, deduções, receita líquida, custo, **lucro bruto**, margem bruta (%) e participação (%).
- **Fonte:** os itens faturados no mês de competência (valor líquido e custo do dia gravados no item), menos as devoluções, que entram
  na categoria e no canal da venda de origem. Item bonificado fica fora (vai para Bonificações concedidas, nas despesas com vendas).
- **Deduções:** devoluções e descontos incondicionais pela venda de origem; o **DAS** é rateado pela receita bruta de cada linha
  (categoria e canal; a alíquota efetiva é a mesma para todos), com os centavos na linha de maior receita.
- **Custo sem venda** (perdas, quebras, sobras, rebates de fornecedor e recálculo de custo) fica na linha **Ajustes de estoque**, sem
  categoria e sem canal. **Fretes cobrados** ficam numa linha própria, na categoria e no canal da venda.
- A soma do detalhe é igual às linhas do DRE; diferença, se houver, aparece em **Sem classificação** e gera aviso ao financeiro.
- Por empresa e consolidado, como o DRE; margem só para quem tem `ve_margem`; exporta para Excel no mesmo formato.
- O marcador do pedido não entra no DRE (dec. 495, 512).


## 2. Rentabilidade e curva ABC
- **Por produto, grupo pai, grupo filho, marca e fornecedor:** quantidade, receita, custo, margem em valor e percentual,
  participação nas vendas, giro e dias de estoque.
- **Por cliente, segmento, rota, vendedor, representante, categoria, canal de venda e operação** (conta de receita do pedido, dec. 328): receita, margem, devoluções, bonificações recebidas, prazo médio,
  inadimplência.
- **Curva ABC** de produtos e de clientes, por receita ou por margem (classes A, B e C com cortes configuráveis; padrão 80/15/5).
  A classe do produto alimenta o inventário rotativo e a sugestão de compra.
- Margem de contribuição por pedido = receita líquida − custo − comissão − frete − bonificações.
- Usa sempre o **custo gravado no dia da venda**; nunca recalcula o passado com o custo de hoje. Quando há **recálculo de custo desde
  uma data** (`05_estoque.md`), o custo do dia da venda corrigido passa a valer em margem, rentabilidade e CMV dos meses não fechados.
- **Quem vê custo, margem e resultado é definido no cadastro de cada usuário** (opções "vê custo", "vê margem" e "vê resultado").
  Sem a opção, as colunas e os relatórios correspondentes não são exibidos nem exportados, qualquer que seja o perfil.

## 3. Painéis (dois painéis separados — decisão 2026-11-15)

### Indicadores de logística (decisão 234)
OTIF (no prazo e completo), taxa de corte, devoluções por motivo e por motorista, reentregas, custo por entrega, por kg e por km,
ocupação média dos veículos (peso e m³), canhotos pendentes. Por empresa, rota, veículo e motorista.

### Painel de Vendas (permissão `controladoria.painel_vendas`)
Vendas do dia e do mês × meta; projeção do mês; ticket médio; número de pedidos e de clientes atendidos; margem média;
**positivação de clientes** (clientes da carteira que compraram no período ÷ total da carteira, geral e por vendedor ou
representante); **giro de estoque** (custo das vendas ÷ estoque médio) e dias de estoque;
vendas por vendedor, rota, canal e grupo de produtos; ranking de produtos e de clientes; pedidos aguardando aprovação, separação
e faturamento; clientes sem compra há mais de `dias_sem_compra_agenda_televendas` dias; devoluções e bonificações do mês; estoque abaixo do mínimo e lotes a vencer.
Como o painel atual (dec. 381): cards com comparação ao período anterior e projeção do mês (faturamento líquido, lucro bruto, margem,
ticket médio, número de vendas); hoje × ontem; 13 meses com o mês atual projetado; vendas por hora e evolução diária; margem dia a dia;
projeção do ano × ano anterior. **Por categoria** (micro negócio) **e por canal de venda**, separados ou somados. Margem (lucro ÷ venda)
e markup (lucro ÷ custo) com o nome certo (dec. 382).

### Painel Financeiro (permissão `controladoria.painel_financeiro`)
Saldo das contas; **margem líquida** e EBITDA do mês; a receber e a pagar hoje, na semana e no mês; fluxo de caixa previsto dos próximos 30 dias; inadimplência
(valor e percentual, por faixa de atraso); prazo médio de recebimento e de pagamento; maiores devedores; cheques a compensar;
promessas de pagamento do dia; resultado do mês (DRE resumido); comissões a pagar.
Também (dec. 410): vencidos a pagar e a receber; último extrato importado; a pagar × a receber por semana nos próximos 30 dias;
saldos por conta, por empresa e consolidado; alertas de conciliação pendente e de títulos a pagar vencidos.

Regras dos painéis:
- Cada painel aparece só para quem tem a permissão; a tela inicial abre o painel que o usuário pode ver (ou nenhum).
- Filtro por empresa (a ativa ou o consolidado das liberadas) e por período. Cada número abre o relatório detalhado.
- Indicadores **pré-calculados a cada 15 minutos** (dec. 455, `minutos_atualizacao_paineis`); o botão atualiza na hora.
- Gráficos desenhados no servidor ou com uma biblioteca leve, a aprovar (regra de dependências do `CLAUDE.md`).

### Criador de relatórios (dec. 510)
`RelatorioPersonalizado` (por usuário): nome, **fonte** (pedidos, itens vendidos, títulos a receber, títulos a pagar, clientes,
estoque, itens comprados), **colunas** escolhidas e ordenadas, **filtros**, **agrupamentos com subtotais**, ordenação,
compartilhado com (usuários ou perfis) e favorito.
- As colunas e os filtros de cada fonte são uma lista fixa no código (selectors do app de origem); nunca SQL digitado.
- Respeita a empresa ativa (ou a soma das liberadas ao usuário), os módulos ligados, a permissão de ver cada fonte e o "vê custo,
  margem e resultado"; quem recebe um relatório compartilhado vê só os dados a que tem acesso.
- Construído sobre o componente de relatório da etapa 1 (tarefa 1.10, dec. 561).
- Resultado na tela, paginado; exporta XLSX e PDF; relatório pesado roda em segundo plano e avisa quando pronto (arquitetura 2.10).
- Modelos prontos para começar: vendas por vendedor, faturamento mensal, inadimplência por cliente e ranking de produtos.
- Criar e compartilhar exigem `controladoria.criar_relatorio`.

## 4. Testes obrigatórios
- DRE por competência: título emitido num mês e pago no seguinte entra no mês da competência.
- Detalhe do DRE: os canais de cada categoria somam o subtotal dela, e as categorias somam as linhas de receita, deduções, custo e
  lucro bruto; a devolução entra na
  categoria e no canal da venda de origem; o DAS rateado fecha com o total, com os centavos na linha de maior receita.
- Custo das mercadorias vendidas = soma do custo gravado nos itens faturados no período, menos o das devoluções.
- Totais do consolidado = soma das empresas liberadas para o usuário; empresa sem acesso não entra.
- Curva ABC: classes somam 100% e respeitam os cortes configurados.
- Rentabilidade usa o custo do dia da venda, mesmo depois de o custo médio mudar.
- Usuário sem a permissão do painel não vê o painel nem os dados por endereço direto.
- Usuário sem "vê resultado" não acessa o DRE; sem "vê margem", os painéis e relatórios omitem margem e custo.
- Mês fechado rejeita lançamento com competência nele sem a permissão.
- EBITDA exclui categorias financeiras, de depreciação/amortização e de imposto sobre o lucro.
- Positivação: cliente com duas compras no período conta uma vez; giro usa o custo gravado nas vendas.
- Criador de relatórios: usuário sem acesso à empresa B não vê dados dela; sem `ve_custo`, as colunas de custo somem; o relatório
  compartilhado mostra a quem recebe só o que ele pode ver; os subtotais são a soma das linhas.

## 5. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
