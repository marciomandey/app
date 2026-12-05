# Levantamento 14 — Plano de contas contábil (2026-11-18)

Modelo enviado pelo dono em resposta à decisão 329: planilha do plano de contas do **sistema atual** (181 linhas). Analisado com as
regras em vigor: Lei 6.404/1976 (arts. 178 a 187), NBC TG 1002 (microentidades, receita até R$ 4,8 milhões), ITG 1000 de 2022
(Anexo 11, modelo de plano de contas do CFC), Orientação Técnica CFC 1/2026 (IBS e CBS) e LC 123/2006, art. 14.
Situação: **respondido em 2026-11-19** (334 a 342 e 348) e pedidos novos (343 a 347); **plano aprovado pelo contador em
2026-11-22** (492), com a ressalva do detalhe do DRE por categoria e canal de venda (493, 494, 496 e 497); status 2 respondido (495); sem campo de origem (498).

## Resultado
- `docs/dados/plano_de_contas.csv`: **291 contas, 192 analíticas (171 ativas)**, na estrutura e na máscara do CFC (N.N.N.NN.NN):
  1 Ativo (circulante e não circulante), 2 Passivo e 2.3 Patrimônio líquido, 3 Resultado (receitas e deduções, custos, despesas
  operacionais, resultado financeiro, tributos sobre o lucro e apuração). Cada conta tem natureza, saldo normal, linha do DRE, se
  exige pessoa, conta de sistema, etapa de uso e situação.
- `docs/dados/plano_financeiro.csv` (antes `plano_contas_modelo.csv`): cada categoria com a conta contábil, a contrapartida do título
  manual e o uso (livre ou só pelos módulos); nova categoria **4 Vendas licitações** (dec. 342).
- Planilha para o contador, `plano_de_contas_proposto.xlsx` (enviada no chat; o CSV é a base do App): plano, análise do modelo
  (23 pontos), de-para do modelo (181 linhas), de-para do plano financeiro, contas de sistema, DRE proposto e 18 exemplos de
  lançamentos, inclusive rateio e conta compartilhada.

## O que muda em relação ao modelo
- O modelo veio de um sistema de **posto**: saíram combustíveis, conveniência, lubrificantes, despesa ambiental e GRL/SODIC (10 linhas).
- **Faltavam** ativo não circulante (frota, equipamentos, intangível), **patrimônio líquido**, obrigações trabalhistas, adiantamentos de
  clientes e passivo de longo prazo: sem eles o balanço não fecha.
- O **DAS** sai das despesas e vira **dedução da receita**; receitas e despesas financeiras vão para o **resultado financeiro**.
- Perdas e sobras de estoque e **rebates de fornecedor** (cashback) ficam no **custo**; sobra e falta de caixa, só no resultado.
- Despesas por função: **vendas** (comissões, marketing, marketplaces, cartões, bonificações), **administrativas** (pessoal, gerais,
  tributárias), **entrega e frota** e outras receitas e despesas operacionais; depreciação em grupo próprio, inativo (dec. 341).
- Receita por canal (B2B e balcão, órgãos públicos, marketplaces, entre empresas do grupo); frete cobrado na receita bruta.
- Contas de **empresas ligadas** (vendas e empréstimos entre empresas) e de **matriz e filiais** (transferências de estoque); contas de **IBS e CBS** e de outros regimes criadas inativas (hoje o IBS e a
  CBS ficam no DAS, dec. 300).

## Feito sem objeção (2026-11-18)
- Natureza **Patrimônio líquido**, além de ativo, passivo, receita, despesa e resultado; contas **redutoras** (nome com "(-)").
- Conta que **exige pessoa** (o "AGE OBR" do modelo): o razão sai por cliente, fornecedor, operadora, sócio ou empresa ligada.
- **Contrapartida por categoria** no título manual (salários, encargos, pró-labore, DAS, taxas, retiradas): o balanço mostra as
  obrigações trabalhistas e fiscais; sem contrapartida, vale Contas a pagar.
- Categorias **só dos módulos** (vendas, compra de mercadorias, sobras e perdas, devoluções, caixa, implantação) não aparecem no título
  manual, para não contar duas vezes.
- **Saldo de implantação** no patrimônio líquido, zerado pelo **balanço de abertura do contador** na virada.
- **Encerramento do exercício** na etapa 9: o resultado vai para lucros ou prejuízos acumulados.

## Respostas e pedidos do dono (2026-11-19)
- A lógica contábil de **débito e crédito vale desde o início** (dec. 330), e **cada conta do plano tem o seu extrato** em tela e
  relatório (343).
- **Kardex** do produto em tela e relatório, com toda a movimentação (344).
- **Tarefas** para o usuário, para cada membro da equipe (uma tarefa por membro) ou para a equipe, que qualquer membro assume (345).
- O dono analisa o plano com o contador e **devolve o modelo aprovado**; ele vira o padrão do sistema e o usuário pode alterá-lo depois
  da liberação (334, 346).
- A **conta corrente** tem as empresas participantes; há contas de todas as empresas, e o relatório delas mostra todas (347).
- Feito sem objeção: na entrada, o **DAE da antecipação parcial** é sugerido pela fórmula, pode ser trocado pelo valor da guia, é rateado
  no custo dos itens e gera o título do DAE (340); as contas de depreciação ficam inativas, para o contador ativar se quiser (341: a
  norma do CFC pede depreciação, mas as empresas não lançam).
- **Resposta 348:** contas compartilhadas, **sem acerto nem devolução de valores** entre as empresas. Cada empresa contabiliza os seus
  movimentos na conta (o saldo de cada uma é gerencial; a soma bate com o banco), e a despesa compartilhada (336) vira **um título
  para cada empresa**, pela parte dela, pago em baixa conjunta pela conta compartilhada; a linha única do extrato é conciliada com
  os movimentos de todas.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 334 | Quem valida o plano de contas | O contador externo atual; o dono devolve o modelo aprovado | `16_contabilidade.md`, `duvidas_em_aberto.md` |
| 335 | Filial entre as empresas | Sim: a conta corrente entre matriz e filiais fica ativa | `16_contabilidade.md`, `11_configuracoes.md` |
| 336 | Despesas compartilhadas | Rateadas entre as empresas no próprio lançamento | `03_financeiro.md`, `16_contabilidade.md` |
| 337 | Retiradas dos sócios | Distribuição de lucros (patrimônio líquido) | `03_financeiro.md` |
| 338 | Categoria 303 Patrimonial | Ignorar a pergunta: fica ligada ao imobilizado | — |
| 339 | Categoria 217 Racco Remessa | Ignorar a pergunta: fica em fretes sobre vendas | — |
| 340 | DAE da antecipação parcial do ICMS | Lançado com a nota de entrada e rateado no custo dos produtos | `06_compras.md`, `16_contabilidade.md`, `parametros.md` |
| 341 | Depreciação | As empresas não lançam (Simples Nacional): contas inativas | `16_contabilidade.md`, `10_controladoria.md` |
| 342 | Vendas a órgãos públicos | Sim: categoria 4 Vendas licitações, ligada à receita do canal | `04_vendas.md`, `12_licitacoes.md`, `parametros.md` |
| 343 | Extrato de cada conta do plano | Consulta em tela e relatório, com débito e crédito desde o início (dec. 330) | `16_contabilidade.md` |
| 344 | Kardex do produto | Tela e relatório com toda a movimentação do produto | `05_estoque.md` |
| 345 | Destino da tarefa | Usuário, cada membro da equipe (uma tarefa por membro) ou a equipe (qualquer membro assume) | `14_tarefas.md`, `estados.md` |
| 346 | Plano de contas padrão | O modelo aprovado vira o padrão; o usuário altera depois da liberação | `16_contabilidade.md` |
| 347 | Conta corrente compartilhada | Empresas participantes (inclusive todas); o relatório mostra todas as empresas | `03_financeiro.md`, `arquitetura.md`, `16_contabilidade.md` |
| 492 | Aprovação do plano de contas | Aprovado pelo contador (2026-11-22); a linha do DRE de cada conta é o modelo do DRE | `16_contabilidade.md`, `10_controladoria.md` |
| 493 | Detalhe do DRE | Vendas, custo e lucro bruto abertos por categoria e por canal de venda | `10_controladoria.md`, `04_vendas.md` |
| 495 | Status 2 da venda | Só para filtrar pedidos, independente dos outros filtros; alterável mesmo com o pedido finalizado; fora do DRE | `04_vendas.md`, `10_controladoria.md` |
| 496 | Cadastro de categoria e canal | Categoria única para todas as empresas, com as empresas em que pode ser usada; canal com as categorias em que pode ser escolhido; cargas iniciais | `04_vendas.md` |
| 498 | Origem do pedido | Não há campo de origem: tudo fica em categoria e canal; cada fluxo automático (licitação, balcão, marketplace) usa sempre a categoria e o canal parametrizados | `04_vendas.md`, `12_licitacoes.md`, `15_marketplaces.md`, `parametros.md` |
| 497 | Formato do detalhe do DRE | Cada categoria com os seus canais abaixo, e o lucro bruto em destaque | `10_controladoria.md` |
| 494 | Categoria, canal e status 2 da venda | Categoria é o micro negócio (não o grupo de produto); em cada venda escolhem-se a categoria, o canal e o status 2, nessa ordem | `04_vendas.md`, `10_controladoria.md` |
| 348 | Contabilidade da conta compartilhada | Usar contas compartilhadas sem acerto nem devolução de valores entre as empresas; rateio com um título por empresa | `03_financeiro.md`, `16_contabilidade.md`, `plano_construcao.md` |

## Aprovação (2026-11-22)
- O contador aprovou o plano proposto (`docs/dados/plano_de_contas.csv`), que vira a carga padrão; o DRE segue a linha de cada conta.
- **Ressalva:** o DRE precisa da opção de detalhar **vendas, custo e lucro bruto por categoria e por canal de venda**. Entendido
  primeiro como grupo de produto; o dono corrigiu (494): **categoria é o micro negócio**, e em **cada venda** escolhem-se a categoria,
  depois o **canal da venda** e o **status 2**. As três ficam no pedido desde a etapa 1; o canal vem sugerido pela origem do pedido
  (o campo que dizia por onde o pedido entrou passou a se chamar `origem`).

## Respostas (2026-11-22)
- **Categoria** (micro negócio): cadastro único para todas as empresas; em cada categoria marcam-se as empresas em que pode ser usada.
  Carga inicial: Pessoa Física B2C, Pessoa Jurídica B2B, Governo (496).
- **Canal**: no cadastro do canal marcam-se as categorias em que ele pode ser escolhido. Carga inicial: Presencial, Televendas, Rota
  Externa, WhatsApp (496). **Sem campo de origem** (498): tudo fica em categoria e canal; o pedido gerado de licitação e a venda direta
  no balcão usam sempre a categoria e o canal dos parâmetros do fluxo, e o marketplace, os do cadastro de cada plataforma.
- **DRE**: cada categoria com os seus canais abaixo, e o lucro bruto em destaque (497).
- **Status 2** (495): opção para filtrar o pedido, independente dos outros filtros; pode ser alterado mesmo com o pedido finalizado;
  não entra no DRE.

## Pergunta feita (495)

**495.** **Status 2 da venda:** o que é, quais as opções, quem escolhe e para que é usado (relatórios, DRE, comissão)? Se houver no
sistema atual, um print ou a lista de opções resolve.

## Pergunta feita (348)

**348.** **Conta compartilhada** (347): a conta é de uma empresa (a titular, dona do CNPJ da conta), e as outras usam? Proposta: cada
movimento fica na empresa da operação, e o extrato e a conciliação mostram a conta inteira; na contabilidade, o que uma empresa paga ou
recebe pela conta da titular vira débito ou crédito entre as empresas, lançado sozinho (exemplos 17 e 18 da planilha), e o relatório de
saldos entre empresas mostra quanto acertar. Assim o balanço de cada CNPJ bate com o banco real. A alternativa (cada empresa com um
"saldo próprio" dentro da conta, sem acerto) é mais simples, mas o balanço de cada CNPJ não bate com o banco. Recomendo a proposta.

## Perguntas feitas (334 a 342)

**334.** Quem valida o plano de contas e os exemplos de lançamento: o contador externo atual? A validação precisa estar pronta antes
da tarefa 1.24; a planilha tem tudo o que ele precisa ver.

**335.** Alguma das 6 empresas é **filial** de outra (mesma raiz de CNPJ)? Se for, ativo a conta corrente entre matriz e filiais; se
não, ela fica inativa.

**336.** **Despesas compartilhadas** (aluguel, folha, sistemas pagos por uma empresa e usados por outras): (a) cada empresa paga as
suas; (b) uma paga e as outras reembolsam, com crédito e débito entre as empresas; (c) não ratear. O modelo tinha a conta "despesas
de rateio".

**337.** **Retiradas dos sócios** (categorias 401 e 402): são distribuição de lucros (patrimônio líquido, fora do DRE) ou pró-labore
(despesa, com INSS e IRRF)? Proponho distribuição de lucros. Acima do lucro presumido, a isenção exige escrituração contábil
(LC 123, art. 14); a retenção de 10% sobre lucros acima de R$ 50 mil por mês (Lei 15.270/2025) ainda está em discussão para o Simples
(dúvida para o contador).

**338.** Categoria **303 Patrimonial**: é compra de bens (móveis, equipamentos, veículos)? Se for, vai para o imobilizado, não para a
despesa; sugiro uma categoria por tipo de bem.

**339.** Categoria **217 Racco Remessa**: o que é? Está ligada, por ora, a Fretes sobre vendas.

**340.** **DAE da antecipação parcial do ICMS** (compras de outros estados): em que categoria é lançado hoje? Proponho uma categoria
própria, ligada a "ICMS a recolher": o valor já está no custo da mercadoria e não entra de novo no DRE.

**341.** **Depreciação** da frota e dos equipamentos: (a) o contador informa o valor do mês e ele é lançado à mão (recomendo, por
ora); (b) cadastro de bens no App com depreciação automática (tarefa nova, etapa 8 ou 9)?

**342.** **Vendas a órgãos públicos** (licitações): criar a categoria "Vendas licitações" no plano financeiro, ligada à receita própria
desse canal? Recomendo, para ver o canal no DRE.
