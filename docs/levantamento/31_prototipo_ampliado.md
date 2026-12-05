# Levantamento 31 — Protótipo ampliado e encontro de contas (2026-11-29)

Pedido do dono: "sugiro uma atualização no protótipo inserindo mais funcionalidade. Senti falta da opção do encontro de contas nas
contas a receber e a pagar."
Situação: **respondido em 2026-11-29** (565).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 565 | Encontro de contas na etapa 1 | 1A, antes da virada: tarefa 1.27, com o fluxo de caixa e o relatório de vencimentos passando para a tarefa 1.38 e o bloqueio automático por atraso para a 1.35 | `03_financeiro.md`, `16_contabilidade.md`, `plano_construcao.md` |

## Respostas (2026-11-29)
- **565:** 1A.

## Feito sem objeção
- **Lugar na 1A sem renumerar o plano:** o encontro de contas entrou na tarefa 1.27 (caixa e créditos de clientes), logo depois das
  baixas (1.26), de que ele depende. Para a 1.27 não crescer demais, o fluxo de caixa e o relatório de vencimentos foram para a 1.38,
  que passa a reunir os relatórios da virada (o fluxo de caixa usa os pedidos aprovados, que só existem depois da 1.34), e o bloqueio
  automático por atraso foi para a 1.35, junto dos outros bloqueios do cliente.
- **Contabilização:** regra do encontro de contas na tabela da etapa 1 (`16_contabilidade.md`), com o teste; permissão especial de
  encontro entre pessoas passa para a etapa 1 (`docs/permissoes.md`); `EncontroContas` (sugerido) no modelo de dados.
- **Protótipo:** a tela de encontro de contas perdeu a etiqueta "tarefa 3.6".

## O que foi feito
O protótipo (tarefa 0.15) passou de 6 para 16 telas, cobrindo todo o menu:
- **Financeiro:**
  - contas a pagar: categoria e centro de custo, DAE, carência dos dados bancários e pagamento em lote;
  - **encontro de contas**, com o botão nas contas a receber e nas contas a pagar: títulos dos dois lados, compensação pelo menor lado,
    título do saldo e outra pessoa só com a permissão especial e motivo, como na especificação (`03_financeiro.md`, dec. 200);
  - caixa do balcão: recebimento com troco, sangria, suprimento e fechamento cego.
- **Vendas:**
  - fila de liberações: crédito, margem, desconto e cliente bloqueado; liberar, recusar e código de uso único de 10 minutos;
  - cadastro do cliente, em 7 abas;
  - relatório de vendas por vendedor, com subtotais e exportação em XLSX e PDF (dec. 561).
- **Estoque:**
  - cadastro do produto: embalagens, dados por empresa, fiscal e histórico de preço;
  - saldos e Kardex, com o custo do dia, o custo médio e a origem documental (dec. 550).
- **Sistema:** balancete com a conferência contábil × módulos; configurações com a tela genérica das tabelas simples (dec. 556).
- Etiquetas laranja marcam o que entra depois da virada: 1B, tarefa 3.6 e tarefa 10.0.

## Pergunta (565)
**565.** **Encontro de contas na etapa 1.** No plano, ele está na etapa 3 (tarefa 3.6, junto com desdobrar e agrupar títulos,
empréstimos e recorrentes). A etapa 1 tem escopo fechado (dec. 515), mas muda por necessidade da piloto. Opções:
a) **1B**, numa tarefa nova logo depois da virada (recomendado);
b) **1A**, antes da virada, se a Mandey compensa títulos toda semana;
c) manter na etapa 3.
