# Levantamento 13 — Plano de contas da empresa (2026-11-18)

Modelo enviado pelo dono (5 imagens), em resposta à decisão 317. Transcrito em `docs/dados/plano_financeiro.csv` (antes `plano_contas_modelo.csv`):
**19 grupos e 94 contas** depois de retirar fazenda, terrenos e despesas pessoais (dec. 327), com os códigos atuais.
Situação: **respondido em 2026-11-18** (325 a 333); o modelo do plano de contas chegou e está no levantamento 14.

## Como entra no App (tarefa 1.24)
- Árvore em dois níveis: **grupo** (ex.: 210 Despesas com vendas) e **conta** (ex.: 213 Taxa de cartão). Só a conta recebe lançamento.
- **Os códigos atuais ficam.** Dois números aparecem como grupo e como conta (200 e 220); funciona, porque o código é único dentro do
  mesmo nível e só a conta recebe lançamento.
- Grafias corrigidas: Alimentação (232), Serviços (233), Rescisões (245), Engorda (294), Obtidos (601) e acentos.
- Cada conta tem uma **linha do DRE** proposta (coluna do arquivo), para o contador conferir antes da etapa 9.
- **Contas automáticas** por empresa, em parâmetros: venda (1), compra de mercadorias (200), frete cobrado (61), juros recebidos e
  pagos (52, 262), descontos concedidos e obtidos (263, 53), sobra e falta de caixa (62, 220), taxa de cartão (213), títulos da
  implantação (901, 902) e empréstimos (601, 701).

## Observações
- **Compra de mercadorias (200)** é saída de caixa, mas não é despesa do mês no DRE: a mercadoria vai para o estoque, e o DRE usa o
  custo das mercadorias vendidas. Fica "fora do resultado".
- **Devoluções (218, 227) e perdas e sobras de estoque (219, 63)** vêm dos módulos de vendas e estoque, não de títulos.
- **Impostos com vendas (211, 221, 231)** são deduções da receita no DRE.
- **Retiradas dos sócios (400), investimentos (410), empréstimos (600, 700) e saldo de implantação (900)** ficam fora do resultado.
- **Faltam contas** para comissões (pagas por título a partir da etapa 4) e, para o EBITDA completo, depreciação. Os códigos ficam
  a critério do dono.
- O plano reúne atividades que **não estão no escopo do App** hoje: vendas em sites e marketplaces, serviços, fazenda, terrenos e
  despesas pessoais (perguntas abaixo).

## Resposta do dono: plano financeiro, plano de contas e DRE
O modelo enviado é a **base financeira** (categorias do fluxo de caixa). O sistema precisa ter também **contas de ativo, passivo,
receitas, despesas e resultado**, e o dono vai enviar um **modelo de DRE**. Feito sem objeção:
- **Plano financeiro** (o modelo enviado) para títulos, fluxo de caixa e orçado × realizado.
- **Plano de contas** (ativo, passivo, receita, despesa, resultado), base do DRE e do balanço gerencial. Cada categoria do plano
  financeiro aponta a sua conta (de-para); contas bancárias e caixas apontam uma conta de ativo.
- Proposta de natureza no plano de contas para cada categoria (coluna do arquivo): compra de mercadorias e empréstimos ofertados
  como ativo, empréstimos obtidos como passivo, retiradas dos sócios e saldo de implantação como resultado, impostos e devoluções
  como dedução da receita.
- Sem NFS-e e sem o tipo Serviço no produto (dec. 326).
- Conta de receita no pedido (dec. 328): sugerida por empresa, pode ser trocada; os títulos usam essa conta, e vendas e margem
  podem ser analisadas por ela.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 325 | Vendas em sites e marketplaces | Todas as empresas; integração por API (detalhes nas perguntas 331 a 333) | — |
| 326 | Serviços | Sem NFS-e; só lançamento financeiro | `02_produtos.md`, `07_fiscal.md` |
| 327 | Fazenda, terrenos e despesas pessoais | Retirados do plano | `03_financeiro.md` |
| 328 | Conta de vendas por empresa | Além da empresa, o pedido terá a conta do plano para analisar a operação | `04_vendas.md`, `10_controladoria.md` |
| 329 | Modelo do plano de contas | O dono envia em seguida | `16_contabilidade.md` |
| 330 | Partidas dobradas | Sim, desde a etapa 1 | `16_contabilidade.md`, `plano_construcao.md` |
| 331 | Marketplaces para outros estados | Sim; as empresas são do Simples Nacional | `07_fiscal.md`, `15_marketplaces.md` |
| 332 | Forma de integração | Por um hub | `15_marketplaces.md` |
| 333 | Quando | Etapa posterior à nota fiscal: etapa 7 | `plano_construcao.md` |

## Novas perguntas
329. Plano de contas (ativo, passivo, receita, despesa, resultado): você envia um modelo, talvez o do contador, ou eu monto um padrão
     de distribuidora para você ajustar?
330. Partidas dobradas (cada operação gera débito e crédito, com balancete e balanço gerencial): (a) desde a etapa 1; (b) na
     controladoria (etapa 9), refazendo os lançamentos desde a virada a partir dos documentos; (c) não, só DRE e saldos por módulo?
     Recomendo (b).
331. As vendas nos marketplaces vão para clientes de outros estados? Hoje o App prevê vendas só na Bahia; outros estados mudam a
     parte fiscal e precisam do contador.
332. Integração com os marketplaces: direto com cada plataforma ou por um hub de integração (serviço pago que conecta várias
     plataformas por uma API só)?
333. Quando: logo depois da nota fiscal (fim da etapa 5), já que os marketplaces exigem nota, ou numa etapa depois?

## Perguntas feitas (325 a 328)
325. Vendas em sites e marketplaces (Mercado Livre, Shopee, Amazon, site próprio): qual empresa vende por eles, e o App deve (a) só
     lançar receitas e taxas no financeiro, (b) importar os pedidos por planilha ou (c) integrar com as plataformas (etapa futura)?
326. Serviços (consultoria, tecnologia, softwares, segurança, eventos): são de uma das 6 empresas e vão emitir NFS-e pelo App?
327. Fazenda, terrenos e despesas pessoais dos sócios (pró-labore recebido, farmácia, petshop, mercado...): entram no App? Se sim,
     como uma "empresa" à parte, só com o financeiro e fora do DRE das distribuidoras (pode exigir cadastro com CPF).
328. Vendas por empresa (Vendas Mandey, Racco Salvador, Racco Conquista...): manter uma conta por empresa ou usar uma conta só,
     "Vendas", já que o App separa as vendas por empresa?
