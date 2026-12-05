# Levantamento 27 — Margem com a alíquota do mês e limite do Simples (2026-11-28)

Perguntas do dono depois da resposta 530 (alíquota do Simples informada mês a mês): como ficam os pedidos já lançados quando a
alíquota do mês muda a margem; e se as empresas com sócios em comum somam receita para o limite do Simples (para ele, não).
Situação: **respondido em 2026-11-28** (532 e 533).

## Como ficou
- **Alíquota que muda a margem** (`04_vendas.md`, `07_fiscal.md`): a alíquota de um mês sai da receita dos 12 meses anteriores e pode
  ser informada no início do mês; até lá vale a do último mês informado, como provisória. Orçamento e pedido ainda não aprovado
  recalculam a margem com a alíquota vigente ao salvar e ao aprovar (abaixo da mínima, liberação); pedido aprovado não volta para
  liberação; o faturamento grava a margem com o custo e a alíquota do momento, a alíquota usada e a marca de provisória; pedido
  faturado não se recalcula, e a comissão prevista também não muda. O resultado do mês usa o DAS real (`10_controladoria.md`).
- **Aba Margem no pedido** (pedido do dono): o detalhe da margem de contribuição de cada item e do pedido, parcela por parcela, com a
  **margem sem o Simples** e a **margem com o Simples**. "Quem tem permissão" é quem tem a opção "vê margem" no próprio cadastro
  (o custo, só com "vê custo"), como no resto do sistema. A margem mínima continua conferida na margem com o Simples (dec. 458).
  Entra na etapa 1 (tarefa 1.34), por ser pedido do dono para a piloto e usar a mesma conta da margem.
- **Sócios em comum** (`07_fiscal.md`): na alíquota, cada empresa usa a própria receita. Para o limite de R$ 4,8 mi, a LC 123/2006
  (art. 3º, § 4º, III) soma a receita bruta global das empresas do Simples que têm a mesma pessoa física como sócia, com qualquer
  percentual. O dono decidiu que o sistema não terá aviso dessa soma nem do sublimite de R$ 3,6 mi do ICMS; o acompanhamento é do
  contador. O aviso da receita de 12 meses de cada empresa (dec. 468) continua.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 532 | Margem quando a alíquota do Simples do mês muda | Aba Margem no pedido, com a margem sem e com o Simples, para quem vê margem; pedido aberto recalcula, aprovado não volta para liberação, o faturamento grava a alíquota usada (marcada quando provisória) e o faturado não se recalcula | `04_vendas.md`, `07_fiscal.md`, `plano_construcao.md` |
| 533 | Limite do Simples com sócios em comum | Sem aviso da receita somada das empresas com sócio em comum nem do sublimite; o aviso de cada empresa continua, e a soma fica com o contador | `07_fiscal.md` |

## Respostas (2026-11-28)
- **532:** no pedido, uma aba Margem que detalha toda a margem para quem tem permissão, com a margem sem considerar o Simples Nacional
  e a margem considerando o Simples Nacional. O restante da proposta, sem objeção.
- **533:** não precisa desse aviso.

## Perguntas feitas (532 e 533)

**532.** **Margem quando a alíquota do mês muda:** orçamento e pedido ainda não aprovado recalculam a margem com a alíquota vigente ao
salvar e ao aprovar (abaixo da mínima, liberação, como hoje); pedido aprovado não volta para liberação, e o faturamento grava a margem
com o custo e a alíquota daquele momento, a alíquota usada e a marca de provisória; pedido faturado não se recalcula, nem a comissão
(nem a de licitação, que usa o lucro); o resultado do mês já sai certo, porque o DRE e o lucro bruto usam o DAS real rateado pela
receita. A alternativa, recalcular as vendas do mês quando a alíquota chegar, mexe em comissão e em liberação já dada. Recomendado.

**533.** **Aviso do limite com sócios em comum** (etapa 5): sócios no cadastro da empresa, ligados ao cadastro de pessoas; o aviso do
limite mostra cada empresa e a soma das que têm sócio em comum, pela receita do ano (vendas faturadas, com ou sem nota, menos
devoluções); o aviso também acompanha o sublimite de R$ 3,6 mi (acima dele o ICMS sai do DAS e passa ao regime normal, e o App só
emite com CSOSN); valores dos limites em parâmetros, com o percentual de aviso que já existe. Recomendado; confirmar com o contador.

## Fontes
- [Simples Nacional: efeitos da participação societária e faturamento (Contábeis)](https://www.contabeis.com.br/noticias/14904/simples-nacional-efeitos-da-participacao-societaria-e-faturamento/)
- [Sócio de empresa do Simples pode ser sócio de outra do mesmo regime? (Jus)](https://jus.com.br/artigos/51139/socio-de-uma-empresa-do-simples-nacional-pode-ser-socio-ou-administrador-em-outro-negocio-do-mesmo-regime-tributario)
- [Sublimite de ICMS e ISS no Simples é mantido para 2026 (Contábeis)](https://www.contabeis.com.br/noticias/73986/sublimite-de-iss-e-icms-no-simples-e-mantido-para-2026/)
