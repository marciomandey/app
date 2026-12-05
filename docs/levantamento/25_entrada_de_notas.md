# Levantamento 25 — Entrada de notas: XML pela tela de manifesto e nota digitada (2026-11-27)

Pedidos do dono: na entrada de nota, importar o XML pela tela de manifesto; e ter lançamento de nota manual "do tipo 1".
Situação: registrado em 2026-11-27 (527 e 528). "Tipo 1" entendido como a nota digitada sem XML, como a nota em papel modelo 1 ou
1-A (a confirmar com o dono).

## Como ficou
- **XML pela tela de manifesto** (527): a nota recebida (busca das notas emitidas contra o CNPJ, pela API fiscal) ganha a ação
  **Dar entrada**, que abre a entrada com fornecedor, itens, valores e impostos do XML, com o vínculo dos itens do fornecedor. Vem na
  etapa 5, junto com a tela de manifesto (tarefa 5.7), e não só na etapa 6, como estava; finalizar registra a confirmação da operação.
- **Nota digitada** (528): a entrada simples da etapa 1 já é digitada; ganha o **modelo do documento** — NF-e (55), com a chave
  obrigatória e conferida; nota em papel (1 ou 1-A) e de produtor (4), sem chave e sem repetir fornecedor, modelo, número e série. As
  digitadas sem XML saem num relatório próprio no pacote do contador.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 527 | Entrada pela tela de manifesto | Dar entrada a partir da nota recebida, importando o XML, na etapa 5 (tarefa 5.7) | `06_compras.md`, `07_fiscal.md` |
| 528 | Nota manual (tipo 1) | Entrada digitada com o modelo do documento: NF-e com chave obrigatória e conferida; nota em papel modelo 1 ou 1-A e de produtor, sem chave; etapa 1 | `06_compras.md`, `07_fiscal.md` |

## Respostas (2026-11-27)
- Pedido do dono: na entrada de nota, ser possível importar de XML pela tela de manifesto; também precisamos ter lançamento de nota
  manual do tipo 1.

## Confirmação (2026-11-29)
- A nota manual "tipo 1" é a nota em papel modelo 1 (dec. 528 mantida).
