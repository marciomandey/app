# Levantamento 32 — Tela de orçamento e frete (2026-11-29)

Pedido do dono, ao revisar o protótipo da tela de orçamento:
- condição de pagamento numa aba, em que se informam várias formas de pagamento;
- ao incluir um item, as três últimas compras dele, com quantidade e valor de venda;
- faltou o número do pedido do cliente;
- faltaram as opções do frete: cobrar ou não o frete do cliente e o custo do frete, oculto para o cliente;
- faltou a opção de entrega: escolher entre os endereços cadastrados no cliente ou incluir um novo;
- exibir a margem % e a margem com impostos.

Situação: **respondido em 2026-11-29** (566 a 570).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 566 | Orçamento com as abas do pedido | Sim: abas Pagamento (várias formas; a condição sai do cabeçalho), Entrega e frete e Margem, número do pedido do cliente e as últimas 3 compras do item ao incluí-lo, com quantidade e preço | `04_vendas.md`, `plano_construcao.md` |
| 567 | Frete no orçamento e no pedido | Sim: tipo de entrega, rota e modalidade, cobrar frete do cliente (sim ou não) com o valor cobrado, que soma no total, e o custo do frete, interno, que nunca sai para o cliente | `04_vendas.md`, `plano_construcao.md` |
| 568 | Endereço de entrega | Sim: escolhido entre os endereços do cliente ou incluído na hora, gravado no cadastro dele | `04_vendas.md`, `plano_construcao.md` |
| 569 | Margem na tela do orçamento e do pedido | Sim: margem sem impostos e com impostos (o Simples), em %, nos itens, no rodapé e na aba Margem | `04_vendas.md`, `plano_construcao.md` |
| 570 | Frete na margem | Sim, no orçamento e no pedido: o frete entra só na margem do documento inteiro, não na de cada item (a margem do item da dec. 458 deixa de descontar o frete estimado): frete cobrado, menos o Simples sobre ele, menos o custo do frete; sem custo informado, num pedido CIF, o frete estimado pela rota, a partir da etapa 4 (dec. 233, 242); a comissão não incide sobre o frete | `04_vendas.md`, `plano_construcao.md` |

## Respostas (2026-11-29)
- **566 a 569:** pedidos do dono na revisão do protótipo (acima).
- **570:** "afeta o orçamento e o pedido": o frete entra na margem dos dois, como proposto.

## Feito sem objeção
- **Orçamento e pedido iguais:** são o mesmo documento (`DocumentoVenda`); as abas Pagamento, Entrega e frete e Margem, feitas na
  tarefa 1.34, valem para os dois.
- **Protótipo:** o orçamento ganhou as abas Pagamento (Pix e boleto), Entrega e frete (endereço com "Novo endereço", cobrar frete,
  frete cobrado e custo do frete com cadeado, "não sai para o cliente") e Margem, o número do pedido do cliente, o quadro das últimas
  compras do item e as duas margens no rodapé. O pedido passou a ter a mesma aba Entrega e frete e as duas margens, nos itens e no
  rodapé, com os nomes "sem impostos" e "com impostos".
- **Quem vê o custo do frete:** quem lança o orçamento ou o pedido; ele nunca sai no PDF, no e-mail, no WhatsApp, na impressão nem na
  API para o cliente.

## Pergunta (570)
**570.** **Frete na margem.** Proposta: o frete entra só na margem do documento inteiro (orçamento ou pedido), não na de cada item:
frete cobrado, menos o Simples sobre ele, menos o custo do frete. Sem custo informado, vale o frete estimado pela rota, a partir da
etapa 4 (dec. 233). A comissão não incide sobre o frete. Recomendado; o protótipo já mostra a aba Margem assim.
