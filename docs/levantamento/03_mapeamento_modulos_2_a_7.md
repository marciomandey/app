# Levantamento 03 — Mapeamento dos módulos 2 a 7 (submódulos e regras críticas)

Data: 2026-11-16. Origem: documento do dono com os módulos Compras e Suprimentos, Estoque e Logística, Comercial e Vendas,
Faturamento e Fiscal, Financeiro, e Controladoria e BI, cada um com submódulos e regras de negócio críticas.
A maior parte já estava especificada; a tabela registra o que foi confirmado, o que entrou e o que foi recusado.
**A implementação segue as especificações** em `docs/especificacoes/`.

| Nº | Tema | Decisão do dono | Onde está especificado |
| --- | --- | --- | --- |
| 99 | Endereçamento (rua, prateleira, nível) | Mantida a decisão: não ter; localização em texto livre | `05_estoque.md` |
| 100 | SPED Fiscal e EFD | Mantida: o App não gera | `07_fiscal.md` |
| 101 | Régua de cobrança automática | Mantida: painel de cobrança interno | `03_financeiro.md` |
| 102 | CNAB | Confirmado: só API do Inter | `03_financeiro.md` |
| 103 | DRE por caixa | Mantida: só competência | `10_controladoria.md` |
| 104 | Custo por lote/FIFO | Mantido o custo médio gravado no dia da venda | `05_estoque.md` |
| 105 | Ponto de pedido | Sim | `06_compras.md`, `02_produtos.md` |
| 106 | Centro de custo no pedido de compra | Sim | `06_compras.md` |
| 107 | Bloqueio por CNPJ do emitente | Sim; aceita outra filial do mesmo fornecedor | `06_compras.md` |
| 108 | Composição do custo de entrada | Mesma lógica do Mapa de Cotação quando a empresa é do Simples Nacional | `06_compras.md` |
| 109 | CT-e de transportadoras | Sim; frete como despesa da venda | `06_compras.md`, `07_fiscal.md` |
| 110 | Validade mínima exigida pelo cliente | **Não precisa** | — |
| 111 | Produtos correlacionados | **Não precisa** | — |
| 112 | Tabela de preço por região ou canal | Sim | `04_vendas.md` |
| 113 | Bonificação automática | Incluir | `04_vendas.md` |
| 114 | Bloqueio por atraso no pedido | Parâmetro por cliente | `04_vendas.md`, `03_financeiro.md` |
| 115 | Desbloqueio automático | Sim (só para bloqueio automático por atraso) | `03_financeiro.md`, `01_cadastro_pessoas.md` |
| 116 | Vendas para fora da Bahia | Só vendem para a Bahia | `07_fiscal.md` |
| 117 | Cálculo de impostos pela API | Interessante para o cadastro do produto, para ver a tributação indicada para a venda | `07_fiscal.md`, `02_produtos.md` |
| 118 | NFC-e (venda de balcão) | Sim | `04_vendas.md`, `07_fiscal.md` |
| 119 | Despesas recorrentes | Sim, com possibilidade de mudança de valores | `03_financeiro.md` |
| 120 | Título conciliado | Sim | `03_financeiro.md` |
| 121 | EBITDA no DRE | Sim | `10_controladoria.md` |
| 122 | Indicadores novos (giro, margem líquida, positivação) | Sim | `10_controladoria.md` |
| 123 | Regime das empresas | Todas as 6 são do Simples Nacional | `06_compras.md`, `07_fiscal.md` |
| 124 | Venda de balcão | Em todas as empresas | `04_vendas.md`, `07_fiscal.md` |
| — | Balcão: consumidor e impressora | Venda com e sem identificação; impressora térmica de 80 mm | `04_vendas.md`, `07_fiscal.md` |
