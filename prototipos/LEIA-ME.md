# Protótipo das telas da etapa 1 (tarefa 0.15)

Rascunho de 2026-11-29 (dec. 547), ampliado no mesmo dia (levantamento 31), para validar com a equipe da Mandey. Abra `index.html` no
navegador (funciona sem internet). Telas estáticas, com dados fictícios e sem banco:

- **Vendas:** orçamento e pedido com as mesmas abas (Pagamento com várias formas, Entrega e frete com o custo interno, Margem sem e
  com impostos) e as últimas compras do item (levantamento 32), listagem de pedidos, fila de liberações, cadastro do cliente e
  relatório de vendas por vendedor (exportação em XLSX e PDF).
- **Estoque:** entrada de mercadoria, saldos e Kardex (custo do dia, custo médio e origem documental) e cadastro do produto.
- **Financeiro:** contas a receber e a pagar (baixa em lote), **encontro de contas** e caixa do balcão.
- **Sistema:** balancete com a conferência contábil × módulos e configurações (tela genérica das tabelas simples).

O CSS vem do tema `docs/marca/tema_mandey.css` (Tailwind 4 e daisyUI 5) e fica em `assets/estilo.css`. Os ajustes aprovados voltam para
as especificações antes da programação.

**Base das telas** (dec. 557): depois de validado com a equipe, este HTML é o ponto de partida dos templates e dos componentes
(tarefas 1.8 e 1.9). As etiquetas laranja marcam o que entra depois da virada: **1B** (logo depois, dec. 555) e **tarefa 10.0**
(antes da segunda empresa, dec. 554). O encontro de contas é da 1A (tarefa 1.27, dec. 565).
Os botões **Colunas** e **Filtros salvos** da listagem são da tarefa 1.43.
