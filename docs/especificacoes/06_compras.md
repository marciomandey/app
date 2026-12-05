# Especificação — Compras (app `compras`)

**App Django:** `compras` · **Etapas:** 1 (entrada simples); 6 (compras completas)

Da necessidade à entrada da mercadoria. Movimentos por empresa (`EmpresaModel`).
Ao receber, a compra gera entrada de estoque (em unidade mínima) e títulos a pagar.
Fluxo (revisto em 2026-11-21): **sugestão → cotação (opcional) → pedido → recebimento**, sem solicitação interna (dec. 414: o
comprador faz o pedido direto); a compra também pode
começar direto no pedido.

## 1. Documentos (`EmpresaModel`)

| Model | Campos principais | Regras |
| --- | --- | --- |
| SugestaoCompra | data, parâmetros usados (período de análise, dias de cobertura), itens (produto, saldo em estoque, reservado, em pedidos de venda, comprado a chegar, saldo futuro, venda média diária, estoque mínimo, prazo do fornecedor, quantidade sugerida, quantidade ajustada) | Gerada pelo sistema; o comprador ajusta e transforma em cotação ou pedido |
| Cotacao | numero, sugestão de origem (opcional), data_limite, fornecedores convidados, situacao | |
| CotacaoResposta | cotacao, fornecedor, item, embalagem, preco, prazo_entrega, condicao_pagamento, frete | Mapa comparativo lado a lado (sempre convertido para custo por unidade mínima); escolha por item |
| PedidoCompra | numero, fornecedor, **numero_pedido_fornecedor**, **vendedor_fornecedor**, data, previsao_entrega, condicao_pagamento, **pagamento_antecipado** (bool), **centro_custo**, frete, totais, situacao (Rascunho, Aprovado, **Rejeitado**, Parcialmente recebido, Recebido, **Encerrado com saldo**, Cancelado), motivo_rejeicao | Aprovação acima de valor configurável exige `compras.aprovar_pedido` |
| PedidoCompraItem | pedido, produto, **embalagem**, quantidade (na embalagem), quantidade_recebida, preco (da embalagem), total | |
| Recebimento | pedido (opcional), fornecedor, nota fiscal (número, série, chave de acesso, data), data_entrada, itens, situacao (Aguardando conferência, Conferindo, Divergente, Finalizado, Estornado) | Pode vir da importação do XML |
| RecebimentoItem | recebimento, produto, embalagem, quantidade da nota, **quantidade conferida**, lote e validade (se o produto controla), custo_unitario (por unidade mínima), item do pedido vinculado | |
| DevolucaoFornecedor | numero, fornecedor, recebimento de origem, motivo, itens (produto, lote, quantidade, custo), situacao (Rascunho, Emitida, Cancelada), nota fiscal de devolução | |

## 2. Regras

### Painel de sugestão de compra (dec. 502)
Uma linha por produto ativo na empresa, com as colunas nesta ordem (quantidades na unidade mínima; a sugestão também na embalagem
de compra):

| Coluna | Como é calculada |
| --- | --- |
| Saldo em estoque | físico na empresa, em todos os locais |
| Reservado | reservas ativas dos pedidos aprovados (`05_estoque.md`) |
| Em pedidos | itens de pedidos de venda que ainda não reservaram: Aguardando aprovação e Aguardando estoque, inclusive pedidos de saldo (rascunho e orçamento não entram) |
| Comprado a chegar | saldo a receber dos pedidos de compra Aprovado e Parcialmente recebido |
| **Saldo futuro** | saldo em estoque − reservado − em pedidos + comprado a chegar |
| Média de vendas | venda média por dia no período selecionado no filtro (padrão `sugestao_periodo_analise_dias`), **contando só os dias com estoque** (dec. 506): fica fora o dia que começou e terminou sem saldo na empresa |
| **Sugestão de compra** | média de vendas × (prazo de entrega do fornecedor + dias de cobertura, `sugestao_dias_cobertura`, ajustável no filtro) + estoque mínimo − saldo futuro; negativa não sugere |

- **Estoque máximo:** quando o produto tem estoque máximo na empresa, a sugestão é limitada para que saldo futuro + sugestão não passe
  do máximo.
- Arredonda para cima na **embalagem de compra** do fornecedor (ex.: caixas fechadas).
- **No topo:** valor da sugestão (quantidade sugerida × último custo, só para quem tem `ve_custo`) e quantos itens estão no ponto
  de pedido; o painel **exporta para Excel**, para mandar ao fornecedor (levantamento 17).
- **Ponto de pedido** (decisão 105): para cada produto e empresa, o sistema calcula
  ponto de pedido = média de vendas (a do painel) × prazo de entrega do fornecedor + estoque mínimo. Quando o **saldo futuro** cai até esse
  ponto, o produto entra em destaque no painel e gera aviso na central de notificações para o comprador. O ponto de pedido é
  recalculado todo dia e aparece na aba "Por empresa" do produto.
- Ao abrir a linha: giro, dias de estoque restantes, dias sem estoque no período, último custo e fornecedor da última compra, e as **vendas perdidas** por falta de
  estoque no período (dec. 486). Filtros por fornecedor, grupo e marca, e o período da média.
- A sugestão é só uma proposta: nada é comprado sem o comprador confirmar.

### Entrada simples de mercadoria — etapa 1 (tarefa 1.32)
Antes do módulo de compras completo (etapa 6), a entrada é feita no mesmo model `Recebimento`, com fluxo reduzido
(**Digitado → Finalizado**), sem pedido de compra, sem conferência cega e sem XML (a entrada pela nota recebida chega na etapa 5, dec. 527):
- Cabeçalho: fornecedor, **modelo do documento** (NF-e, modelo 55; nota em papel, modelo 1 ou 1-A; nota de produtor, modelo 4 —
  dec. 528), número e série da nota, chave de acesso, data de emissão e de entrada, condição de pagamento, frete e outras despesas.
- Na NF-e, a chave de acesso é obrigatória e conferida (44 dígitos, dígito verificador e CNPJ do emitente igual ao do fornecedor) e
  não se repete na empresa; nota em papel não tem chave, e o mesmo fornecedor, modelo, número e série não entram duas vezes.
- Itens: produto, embalagem, quantidade, valor unitário, IPI % e ICMS % (para o custo do Simples, seção "Composição do custo de
  entrada"), lote e validade quando o produto controla, marcação **bonificado**.
- Finalizar (`transaction.atomic()`): entrada no estoque em unidade mínima com o custo calculado (frete e despesas rateados),
  atualização do custo médio e do último custo, títulos a pagar pela condição (itens bonificados não entram no título).
- **Bonificação de fornecedor** (dec. 261): item bonificado entra com **custo zero** e dilui o custo médio. Nota inteira de
  bonificação não gera título.
- **DAE da antecipação parcial do ICMS** (dec. 340): nas compras de outros estados, a entrada traz o valor do DAE, sugerido pela
  diferença de ICMS da fórmula do custo e editável para o valor da guia. O valor é **rateado no custo dos itens**, na proporção da
  diferença de cada um (sem diferença calculada, pelo valor dos itens; centavos no item de maior valor), e gera o **título a pagar do
  DAE** à Secretaria da Fazenda (`pessoa_sefaz`), com vencimento pelo parâmetro `vencimento_dae_antecipacao`, na categoria de compra
  de mercadorias e com contrapartida ICMS a recolher (`16_contabilidade.md`).
- Estorno: só sem baixa nos títulos e com estoque suficiente; respeita a trava de movimentação.

### Compra em embalagem
- O pedido e a nota são lançados na embalagem de compra (ex.: 10 CX); o estoque entra em unidades (10 × fator).
- Custo unitário = custo da embalagem ÷ fator, mais frete e despesas da nota **rateados pelo valor dos itens** (como na NF-e;
  centavos no item de maior valor). Item bonificado (valor zero) não recebe rateio e continua com custo zero.

### Operações do pedido de compra (decisão 185)
- **Envio ao fornecedor** por e-mail, em PDF, da própria tela (dec. 412); cada item mostra o **último custo** e a diferença.
  Aprova quem tem a permissão, dentro da alçada do perfil.
- **Rejeitar** com motivo obrigatório (aprovador); o comprador ajusta e reenvia.
- **Juntar pedidos** do mesmo fornecedor ainda sem recebimento; **quebrar** um pedido em dois (ex.: entregas em datas diferentes).
- **Encerrar saldo remanescente:** pedido parcialmente recebido cujo restante não virá; situação Encerrado com saldo, com motivo; o saldo
  sai da sugestão de compra e dos pedidos em aberto.
- **Pagamento antecipado:** na aprovação, gera o título a pagar ligado ao pedido; depois de pago, vira **adiantamento ao fornecedor**.
- **Bloqueio por documento vencido** (decisão 170): fornecedor com anexo marcado "bloqueia compra se vencido" e vencido não tem pedido
  aprovado; liberar exige `compras.resolver_divergencia`, com motivo.

### Adiantamento a fornecedor abatido na entrada (decisão 186)
- Adiantamento pago (do pedido antecipado ou lançado no financeiro, `03_financeiro.md`) fica como **crédito com o fornecedor**.
- Ao finalizar o recebimento, o sistema mostra os adiantamentos em aberto do fornecedor (o do pedido primeiro) e abate dos títulos
  a pagar gerados; a sobra continua como crédito, a falta continua como título.

### Entrada de mercadorias
- **Importar XML da NF-e de compra:** lê fornecedor (cadastra se não existir, com confirmação), itens, valores e impostos;
  reconhece produto e embalagem pelo código do fornecedor (`ProdutoFornecedor`) ou pelo código de barras; itens não
  reconhecidos são vinculados manualmente (e o vínculo fica salvo para as próximas notas).
- **Conferência tributária da nota de compra** (etapa 5, dec. 530): na entrada pelo XML, o sistema compara, item a item, o NCM e o
  CEST do fornecedor com os do produto e a substituição tributária da nota (ICMS-ST retido ou CSOSN/CST de substituição) com o
  grupo do produto; diferença vira pendência fiscal ("NCM diferente do fornecedor", "fornecedor recolheu ST e o grupo é
  tributado"), sem travar a entrada. Fornecedor marcado para ignorar a conferência (`01_cadastro_pessoas.md`) não gera pendência.
- **Pela tela de manifesto** (etapa 5, dec. 527): na nota recebida, a ação **Dar entrada** abre a entrada com os dados do XML, sem
  precisar do arquivo, e a nota fica ligada ao recebimento. Na etapa 6, a mesma importação ganha o pedido de compra e a conferência
  cega.
- **Conferência cega:** o conferente recebe a lista dos produtos **sem as quantidades da nota** e digita (ou lê por código de
  barras) o que contou, em embalagens + unidades, com lote e validade quando o produto controla. Só depois o sistema compara.
- **Divergência** (quantidade, produto que não veio, produto a mais, validade curta): o recebimento fica Divergente e segue
  para decisão de quem tem `compras.resolver_divergencia`: aceitar o contado, recontar ou devolver ao fornecedor.
- Divergência de preço × pedido acima da tolerância (`tolerancia_preco_recebimento_percentual`) também exige aprovação.
- **Finalizar recebimento** (`transaction.atomic()`): entrada de estoque pela quantidade **conferida**, com custo e lote →
  atualiza custo médio e **último custo** do produto na empresa → títulos a pagar pela condição de pagamento (origem Compra)
  → atualiza quantidade recebida e situação do pedido.
- Chave de acesso da NF-e única por empresa (impede lançar a mesma nota duas vezes).
- **CNPJ do emitente × fornecedor do pedido** (decisão 107): a nota só é aceita se o emitente for o fornecedor do pedido de compra
  ou **outra filial dele** (mesma raiz de CNPJ, os 8 primeiros dígitos). Emitente diferente bloqueia a entrada; liberar exige
  `compras.resolver_divergencia`, com motivo.
- O **centro de custo** do pedido de compra é levado para os títulos a pagar gerados (decisão 106).

### Composição do custo de entrada (decisão 108)
- **As 6 empresas são do Simples Nacional** (confirmado em 2026-11-16), então esta é a regra em uso.
- **Empresa do Simples Nacional:** o custo de entrada segue a mesma lógica do Mapa de Cotação (`12_licitacoes.md`, 3.1):
  valor + IPI + diferença de ICMS com o fator de desconto (`aliquota_icms_bahia` e `fator_desconto_icms`) + frete, dividido
  pelas unidades da embalagem. A diferença de ICMS só entra na compra de fornecedor **de fora da Bahia** (pela UF do fornecedor,
  dec. 539): compra dentro da Bahia não tem antecipação parcial, mesmo com ICMS menor que a alíquota interna na nota. Não há
  impostos recuperáveis a descontar. A partir da etapa 5, a alíquota interna vem do grupo tributário do produto (padrão
  `aliquota_icms_bahia`, dec. 539), e o produto com substituição tributária comprado de fora sem retenção paga a **antecipação
  total**, pelo valor da guia (o tipo vem do grupo). Na entrada, a diferença de ICMS entra pelo valor do DAE
  informado (sugerido pela fórmula, dec. 340).
- **Empresa de outro regime** (Lucro Presumido ou Real): a composição do custo, com os impostos recuperáveis, é definida com
  o contador antes de a empresa usar o módulo. Até lá, o sistema não finaliza recebimentos nessas empresas. Hoje nenhuma
  empresa está nesse caso; a trava fica como proteção se uma empresa mudar de regime ou se o App for vendido a outro cliente.
- O regime vem do cadastro da empresa; a função de custo é única (`compras/services.py`) e é a mesma usada pelo Mapa de Cotação.
- É regra fiscal de custo: alterar a fórmula exige confirmação do dono.

### Conhecimentos de frete — CT-e de transportadoras (decisão 109) — **implantação futura** (decisão 213)
Por ora o frete da transportadora é lançado manualmente no despacho (`08_logistica.md`), como despesa da venda só em pedido CIF.
O que segue fica preparado para quando a importação de CT-e for implantada:
- Importação do XML do CT-e (ou busca pela manifestação, quando a API oferecer): lê transportadora, valor, notas transportadas e datas.
- Gera o **título a pagar** para a transportadora (origem CT-e), com centro de custo e categoria de frete.
- **O frete do CT-e é lançado como despesa da venda** (frete sobre vendas): é ligado às notas fiscais de venda transportadas e
  rateado entre elas, para entrar na rentabilidade por pedido, cliente e rota e no DRE. **Não entra no custo do produto.**
- CT-e sem nota de venda correspondente fica pendente de vínculo. Chave do CT-e única por empresa.
- O frete destacado na nota de compra continua sendo rateado no custo de entrada, como já definido.
- **Estorno do recebimento:** só se os títulos não tiverem baixa e o estoque permitir a saída.

### Devolução ao fornecedor
- Parte de um recebimento finalizado; total ou parcial; informa o motivo.
- Ao emitir (`transaction.atomic()`): baixa o estoque pelo custo da entrada original → gera a **nota fiscal de devolução**
  (`07_fiscal.md`) → abate o título a pagar em aberto ou, se já pago, gera um **crédito com o fornecedor** (valor a recuperar).
- Não pode devolver mais do que foi recebido menos o que já foi devolvido.

### Notas emitidas contra o CNPJ (manifestação do destinatário)
- Busca automática das notas emitidas contra cada empresa e registro da manifestação (ciência, confirmação, desconhecimento,
  operação não realizada), **por API** — avaliar se a API fiscal escolhida cobre ou se será uma API externa separada (`07_fiscal.md`).
- As notas encontradas aparecem numa fila "Notas a receber" (tela de manifesto), de onde a ação **Dar entrada** inicia a entrada com
  os dados do XML, sem precisar do arquivo (etapa 5, dec. 527); finalizar a entrada registra a manifestação de confirmação.

## 3. Telas
- **Painel de sugestão de compra** (gerar, ajustar, transformar em cotação ou pedido).
- Listagens de cotações, pedidos, recebimentos e devoluções, com filtros.
- Mapa comparativo da cotação.
- Pedido de compra com impressão e envio ao fornecedor.
- Recebimento: importar XML ou digitar; vínculo de itens; **tela de conferência cega** (própria para tablet ou coletor);
  tela de divergências.
- **Notas a receber** (tela de manifesto): notas emitidas contra a empresa, com a manifestação e a ação **Dar entrada** (dec. 527).
- Fila "Notas a receber" (manifestação do destinatário).
- Relatórios: compras por fornecedor, produto e período; pedidos pendentes de entrega; divergências por fornecedor; devoluções.

## 4. Testes obrigatórios
- Painel de sugestão: saldo futuro = saldo − reservado − em pedidos + comprado a chegar; sugestão = média × (prazo + cobertura) +
  mínimo − saldo futuro; arredonda para embalagem fechada; não sugere quantidade negativa; pedido de venda em rascunho não entra em
  "em pedidos".
- Compra de 10 caixas de fator 12 entra como 120 unidades com custo unitário correto, incluindo frete rateado.
- Frete de R$ 10,00 numa nota com itens de R$ 60,00 e R$ 40,00 soma R$ 6,00 e R$ 4,00 ao custo; a soma do rateio é igual ao frete.
- Conferência cega não exibe as quantidades da nota; quantidade conferida diferente gera divergência.
- Estoque entra pela quantidade conferida, não pela da nota, após a divergência ser resolvida.
- Recebimento finalizado gera entrada de estoque, último custo e títulos a pagar corretos, numa transação só.
- Produto com controle de lote exige lote (e validade) na conferência.
- Mesma chave de NF-e não pode ser lançada duas vezes na mesma empresa.
- Recebimento parcial atualiza a situação do pedido para Parcialmente recebido.
- Devolução baixa o estoque, gera nota de devolução e abate o título; com título pago, gera crédito com o fornecedor.
- Compra de fornecedor da Bahia não soma diferença de ICMS ao custo nem sugere DAE (dec. 539).
- Devolução acima do recebido é rejeitada.
- Estorno bloqueado se algum título tiver baixa.
- Ponto de pedido = venda média × prazo + estoque mínimo; produto que atinge o ponto gera aviso uma única vez até ser reposto.
- Sugestão nunca leva o estoque acima do estoque máximo do produto na empresa.
- Nota com emitente diferente do fornecedor do pedido é bloqueada; de outra filial do mesmo fornecedor (mesma raiz) é aceita.
- Centro de custo do pedido aparece nos títulos gerados.
- Custo de entrada em empresa do Simples confere com a fórmula do Mapa de Cotação; empresa de outro regime não finaliza recebimento sem a regra definida.
- Entrada de outro estado com DAE de R$ 160,00: o valor é rateado no custo dos itens (a soma dá 160,00), gera o título do DAE e o
  lançamento credita ICMS a recolher.
- CT-e gera título a pagar e despesa de venda rateada entre as notas; não altera o custo médio; chave repetida é rejeitada.
- Isolamento entre empresas.
- Pedido rejeitado exige motivo; encerrar saldo tira o restante dos pedidos em aberto e da sugestão.
- Juntar e quebrar pedidos mantém a soma dos itens e das quantidades.
- Pedido com pagamento antecipado gera título na aprovação; na entrada da nota, o adiantamento abate o título gerado.
- Fornecedor com documento obrigatório vencido não tem pedido aprovado sem liberação.
- Entrada simples finalizada gera estoque, custo médio e títulos numa transação; item bonificado entra com custo zero e fica fora do título.
- Valor da sugestão = soma de quantidade sugerida × último custo; usuário sem `ve_custo` não vê o valor.
- Média de vendas conta só os dias com estoque: produto que ficou 15 de 30 dias sem saldo tem a média sobre 15 dias; o dia que
  começou sem saldo e recebeu mercadoria conta.
- NF-e digitada sem chave, com chave inválida ou de outro CNPJ é recusada; nota em papel (modelo 1 ou 1-A) entra sem chave, e o
  mesmo fornecedor, modelo, número e série não entram duas vezes.
- Dar entrada pela nota recebida preenche fornecedor, itens e valores do XML; item sem vínculo pede o produto uma vez, e a nota
  seguinte do mesmo fornecedor já o reconhece; finalizar registra a manifestação de confirmação.
- Nota de compra com NCM diferente do produto, ou com ST num produto de grupo tributado, gera pendência fiscal; do fornecedor
  marcado para ignorar a conferência, não.

## 5. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: teto de verba na sugestão de compra (dec. 184) e solicitação interna de compra (dec. 414).
