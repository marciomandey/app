# Levantamento 08 — Revisão da solução e da construção (2026-11-18)

Foco: o que a piloto precisa já na etapa 1 depois da reorganização das etapas, e como construir com menos retrabalho.
Situação: **respondido em 2026-11-18** (275 a 290).

## Corrigido direto
- O título da linha antecipada nasce **ao confirmar** o pedido (não na aprovação): o pedido de cliente bloqueado fica esperando esse
  pagamento. Incluída a transição Aguardando estoque → Cancelado (o pedido de saldo precisa poder ser cancelado).
- Ordem da etapa 1: o **financeiro básico** (plano de contas, títulos, baixas, caixa) passou para **antes** do estoque, da entrada de
  mercadoria e do pedido, que geram títulos. Tarefas renumeradas: financeiro 1.24 a 1.27, estoque 1.28 a 1.31, entrada 1.32,
  orçamento e pedido 1.33 a 1.38.

## Feito sem objeção ("salvo objeção")
- Tarefa 0.14: modelo de dados da etapa 1 (diagrama em Mermaid) revisado pelo dono antes de programar.
- `docs/requisitos_nao_funcionais.md`: metas de desempenho, disponibilidade, navegadores, RPO de 15 min e RTO de 4 h, e um
  "seed de volume" (dados fictícios em quantidade real) para testar desempenho.
- Teste automático que percorre todas as telas e falha se alguma não exigir login, permissão, módulo ligado e empresa liberada.
- CI com `manage.py check --deploy` e alertas de segurança das dependências no GitHub (Dependabot, sem biblioteca nova).
- Pull request por tarefa: o Claude Code abre o PR (com autorização), o dono revisa no GitHub e o merge publica em homologação.
- Script de reconstrução do servidor (novo VPS em até 4 horas a partir do backup), testado uma vez na etapa 0.
- Impressão direta, sem janela de diálogo, nos computadores do depósito e do balcão (etiquetas, pedidos, DANFEs, cupons).
- Cliente padrão "Consumidor não identificado" para as vendas de balcão sem cadastro.
- Troco no caixa: o operador informa o valor recebido e o sistema mostra o troco (confirmado com as respostas 287 a 290).
- **Cancelar e copiar** no pedido faturado, para o ajuste depois de estornar a baixa (proposto com a resposta 290).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 275 | Boletos antes da etapa 3 | Deixar na etapa 3 | `plano_construcao.md` |
| 276 | Nota emitida fora do App | Não precisa | — |
| 277 | Cartão e cheque antes dos módulos | Cartão vai para o financeiro como cartão, com baixa manual; cheque não precisa | `03_financeiro.md` |
| 278 | Prévia de comissão no relatório | Não; comissão só na etapa 4 | `09_comissoes.md` |
| 279 | Tabela de preços em PDF para o cliente | Não precisa | — |
| 280 | Protesto e negativação | Não precisa | — |
| 281 | Atalhos de teclado | Sim | `arquitetura.md` |
| 282 | Protótipo das telas | Sim, antes das etapas 1 e 4 | `plano_construcao.md` |
| 283 | Homologação por blocos | Sim, com o usuário de teste `mandey` | `arquitetura.md`, `plano_construcao.md` |
| 284 | Reportar problema e novidades | Não precisa | — |
| 285 | Internet reserva | Não precisa | — |
| 286 | Várias formas de pagamento no pedido | Sim, na etapa 1; cada forma vai para o financeiro, onde a baixa lança na conta corrente | `04_vendas.md`, `03_financeiro.md` |
| 287 | Formas de pagamento no corte com pedido de saldo | As mesmas formas, na mesma proporção, nos dois pedidos | `04_vendas.md` |
| 288 | Antecipado recebido e pedido cortado | Sim: a sobra paga o pedido de saldo | `04_vendas.md`, `03_financeiro.md` |
| 289 | Antecipado recebido e pedido cancelado | Crédito do cliente; créditos de clientes na etapa 1 | `03_financeiro.md`, `04_vendas.md` |
| 290 | Cancelar pedido faturado com título baixado | A baixa é estornada antes; depois o pedido é ajustado | `04_vendas.md` |
