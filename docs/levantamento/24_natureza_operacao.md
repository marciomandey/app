# Levantamento 24 — Natureza de operação e cópia de pedido (2026-11-27)

Pedidos do dono: um pedido que não movimente estoque nem financeiro e que, faturado, permita emitir o documento fiscal; depois, a
natureza de operação com essas condições (movimenta estoque, gera financeiro, permite documento fiscal) e a função de copiar pedido.
Situação: registrado em 2026-11-27 (525 e 526).

## Como ficou
- **Natureza de operação** (`07_fiscal.md`): as três condições ficam no cadastro, limitadas pelo tipo de operação. A venda sempre
  baixa o estoque e gera o financeiro, porque é o que acontece de fato; as operações sem estoque ou sem financeiro são as que existem
  na prática (simples faturamento e remessa da entrega futura, demonstração e comodato, remessa de bem, complementar e ajuste). Em
  qualquer natureza, o documento fiscal tem os mesmos itens e valores do pedido (dec. 511). Na etapa 5 (tarefa 5.10), com as regras
  validadas pelo contador.
- **Copiar pedido** (`04_vendas.md`): na etapa 1, junto com a digitação rápida, que já repete o último pedido (tarefa 1.34).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 525 | Natureza de operação | Cadastro com movimenta estoque, gera financeiro e permite documento fiscal, pelo tipo de operação; venda sempre com estoque e financeiro; etapa 5 | `07_fiscal.md`, `04_vendas.md` |
| 526 | Copiar pedido | Sim: cópia em rascunho, também para outro cliente, com os preços vigentes ou os originais conferidos | `04_vendas.md` |

## Respostas (2026-11-27)
- Pedido do dono: modelo de pedido que não realize movimentação de estoque nem financeiro, mas que, depois de faturado, permita emitir
  o documento fiscal.
- **525** (pedido do dono): criar a natureza de operação com essas condições — movimenta estoque, gera financeiro e permite emissão de
  documento fiscal.
- **526** (pedido do dono): funcionalidade de clonar o pedido.
