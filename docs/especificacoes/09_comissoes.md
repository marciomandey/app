# Especificação — Comissões (app `vendas`, com dados do `financeiro`)

**App Django:** `vendas` · **Etapas:** 4

Comissão de vendedores e representantes. Decisões (2026-11-15):
- **Momento da comissão configurável nos parâmetros** (`ParametroEmpresa.comissao_gerada_por`), por empresa:
  - **Por recebimento** (padrão): a comissão só é devida quando o cliente paga, na proporção do que foi pago.
  - **Por venda:** a comissão é devida inteira no faturamento, sem esperar o pagamento.
  Mudar o parâmetro vale só para pedidos faturados a partir da mudança; cada comissão prevista grava a regra usada.
- **Percentual buscado em cascata: produto → grupo filho → grupo pai** (`02_produtos.md`). Em cada nível, se houver um
  percentual **específico da empresa**, ele vale sobre o geral (a comissão pode ou não variar por empresa). Sem valor em nenhum, comissão zero.
- **Vendedor e representante seguem as mesmas regras.**
- **Divisão de comissão** quando a venda é feita pelo televendas e o cliente tem vendedor ou representante ativo na carteira.
  O percentual fica **no cadastro do vendedor ou representante** (dono da carteira); se não estiver preenchido, vale a
  **configuração geral**.
- **Vendedor e representante só vendem para a própria carteira**; por isso não existe divisão entre dois representantes.
- **Base da comissão sem impostos destacados (ICMS-ST, IPI) e sem frete.**
- **Fechamento semanal, toda segunda-feira**, com as comissões da semana anterior (segunda a domingo); **paga na sexta-feira seguinte**.
- **Pagamento fora da folha** (dec. 263): toda comissão, de vendedor, televendas ou representante, é paga por **título a pagar**;
  **sem retenções** por ora (dec. 264). Se um dia houver retenção, o título já prevê os campos (valor bruto, retenções, líquido).

## 1. Divisão televendas × dono da carteira
- No cadastro da pessoa com papel Vendedor ou Representante: `percentual_carteira_na_divisao` (0 a 100) — a parte da comissão
  que fica com **ele** quando o televendas vende para um cliente da sua carteira. O restante vai para o operador do televendas.
- Se o campo estiver vazio, vale o **percentual geral** (`ParametroGeral`: divisão padrão televendas × carteira).
- A comissão prevista grava o percentual usado; mudar o cadastro ou o parâmetro não altera comissões já calculadas.

## 2. Models (`EmpresaModel`)
| Model | Campos | Regras |
| --- | --- | --- |
| ComissaoPrevista | item do pedido faturado, beneficiário (Pessoa), papel (Vendedor da venda, Dono da carteira), base, percentual, valor previsto | Gerada no faturamento; uma linha por beneficiário |
| ComissaoDevida | comissão prevista, baixa do título que a originou, valor, data | Gerada a cada recebimento, proporcional ao valor recebido |
| FechamentoComissao | beneficiário, período, comissões incluídas, estornos, ajustes manuais (com motivo), total, situação (Aberto, Fechado, Pago), título a pagar gerado | |

## 3. Cálculo
1. **No faturamento**, para cada item não bonificado: base = valor líquido do item após descontos, **sem ICMS-ST, sem IPI e
   sem frete**; percentual = cascata do produto (com o valor da empresa, quando houver); comissão prevista = base × percentual.
2. **Quem recebe:**
   - Venda feita pelo dono da carteira: 100% para ele.
   - Venda do televendas para cliente **sem carteira** (base do televendas): 100% para o operador do televendas.
   - **Venda do televendas para cliente com vendedor ou representante ativo na carteira:** a comissão é dividida conforme a
     percentual do cadastro do dono da carteira ou, se vazio, o geral (ex.: 60% para o dono da carteira e 40% para o operador).
   - **Venda do substituto da carteira** (dec. 476), no período definido: dividida como a do televendas (o titular fica com a parte
     da carteira).
   - Vendedor ou representante não vende fora da própria carteira, salvo como substituto (`04_vendas.md`), então não há outro caso.
   - A carteira considerada é a do **momento do pedido** (gravada no pedido); mudar a carteira depois não altera pedidos antigos.
3. **Empresa com comissão por venda:** a comissão devida é gerada no faturamento, pelo valor total previsto, e entra no fechamento
   da semana em que a venda foi faturada. Os passos de estorno abaixo continuam valendo (devolução e cancelamento).
   **Se o cliente não pagar, a comissão é estornada** (decisão 89): título vencido há mais de N dias (`dias_atraso_estorno_comissao`) estorna a
   comissão correspondente, como desconto no fechamento seguinte; se o cliente pagar depois, a comissão volta a ser devida.
   **Empresa com comissão por recebimento:** no recebimento de cada título (baixa): comissão devida = comissão prevista do pedido × (valor principal recebido ÷ valor total
   do pedido). Juros e multa não geram comissão. Pagamento com crédito de devolução não gera comissão nova.
4. **Estornos:** devolução de venda estorna a comissão na proporção do devolvido; estorno de baixa ou cheque devolvido
   estorna a comissão devida correspondente. Se já tiver sido paga, o estorno entra como desconto no fechamento seguinte.
5. **Fechamento semanal:** toda **segunda-feira**, por beneficiário, reúne as comissões devidas e os estornos da semana anterior
   (**segunda a domingo**: recebimentos ou vendas da semana, conforme `comissao_gerada_por`); após conferido por quem tem `vendas.fechar_comissoes`, é fechado e gera
   um **título a pagar** (origem Comissão) para o vendedor ou representante, com vencimento na **sexta-feira seguinte**. Fechamento fechado não muda; ajuste vai para o próximo.

- **Crédito de outra empresa** (dec. 460): venda paga com crédito do cliente gerado em outra empresa comissiona pela empresa que vendeu;
  devolução estorna e bonificação não comissiona (como já previsto).
- **Desconto** só reduz a base (valor líquido do item); não há outra redução nem comissão diferente por tabela de preço (dec. 475).
- **Venda de licitação** (dec. 475): tem a margem própria das licitações e comissiona pelo **lucro da venda**: valor líquido dos itens
  − custo do dia dos itens − Simples (alíquota efetiva da empresa) − **frete e outras despesas lançados no pedido** (dec. 483); lucro
  negativo não gera comissão. Percentual: `percentual_comissao_licitacao`, por empresa. Só há comissão se o pedido tiver vendedor.

## 4. Telas
- Extrato de comissões por beneficiário: previstas, devidas, estornadas, pagas, com o pedido e o título de origem.
- Fechamento do período (conferir, ajustar com motivo, fechar, gerar título).
- Cada vendedor ou representante vê só o próprio extrato; o gestor vê todos (`vendas.ver_comissoes_todos`).
- Relatórios: comissão por vendedor, por produto e por grupo; previsão de comissão a pagar conforme os vencimentos.

## 5. Testes obrigatórios
- Percentual segue a cascata produto → grupo filho → grupo pai; sem valor, comissão zero.
- Item bonificado não gera comissão.
- Venda do televendas para cliente de carteira divide conforme a regra; a soma das partes é igual ao total.
- Venda do próprio representante para cliente da sua carteira não divide; venda do televendas para cliente sem carteira não divide.
- Divisão usa o percentual do cadastro do dono da carteira; vazio, usa o geral; a soma das duas partes é 100%.
- Fechamento de segunda-feira inclui só as comissões devidas de segunda a domingo anteriores; o título vence na sexta-feira seguinte.
- Base da comissão exclui ICMS-ST, IPI e frete.
- Percentual específico da empresa prevalece sobre o geral no mesmo nível da cascata.
- Parâmetro por venda: comissão devida inteira no faturamento; parâmetro por recebimento: nada é devido até a baixa.
- Mudar o parâmetro não altera comissões de pedidos já faturados.
- Comissão por venda: título vencido além do prazo estorna a comissão; pagamento posterior devolve; o estorno não acontece duas vezes.
- Recebimento parcial gera comissão proporcional; a soma das parcelas nunca passa do previsto (arredondamento na última).
- Juros e multa não entram na base.
- Devolução e estorno de baixa estornam a comissão; estorno após pagamento vira desconto no fechamento seguinte.
- Trocar a carteira do cliente não muda a comissão de pedidos já faturados.
- Fechamento fechado não pode ser alterado e gera um título a pagar.
- Vendedor não vê o extrato de outro.

## 6. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
