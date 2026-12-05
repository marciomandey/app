# Especificação — Contabilidade gerencial em partidas dobradas (app `contabilidade`)

**App Django:** `contabilidade` · **Etapas:** 1 (lançamentos, balancete e extrato); 9 (DRE e balanço)

Decisão 330: **partidas dobradas desde a etapa 1**. O plano de contas padrão é `docs/dados/plano_de_contas.csv`: proposta sobre o
modelo do dono (dec. 329, levantamento 14), na estrutura do CFC para microentidades (ITG 1000, Anexo 11), a validar com o
contador. É a contabilidade **gerencial** do App: não substitui a contabilidade oficial do contador (sem SPED).

## 1. Princípios
- Toda operação com efeito no patrimônio gera um **lançamento contábil** com partidas dobradas (soma dos débitos = soma dos
  créditos), **na mesma transação** da operação, a partir dos eventos de negócio (arquitetura 2.8). Se a contabilização falhar
  (ex.: categoria sem conta contábil), a operação não é gravada, e a mensagem diz o que falta configurar.
- Lançamento **não é apagado nem alterado**: corrige-se com **estorno** (lançamento inverso, ligado ao original). Respeita a trava
  de movimentação.
- Lançamentos são por empresa (`EmpresaModel`); o plano de contas é compartilhado.
- A conta de cada partida vem das **regras de contabilização** (seção 3): da categoria do plano financeiro (de-para), da conta
  financeira (banco ou caixa), da contrapartida do título ou de uma **conta de sistema** da empresa (parâmetros `conta_contabil_*`).
- Relatórios contábeis exigem a permissão do módulo e a opção **"vê resultado"** do usuário (helper único).

## 2. Models
| Model | Campos | Regras |
| --- | --- | --- |
| ContaContabil (`CompartilhadoModel`) — **plano de contas** | codigo (máscara N.N.N.NN.NN, ex.: 1.1.2.01.01), nome, natureza (Ativo, Passivo, Patrimônio líquido, Receita, Despesa, Resultado), conta_pai, analítica, **redutora** (saldo contrário à natureza), linha do DRE (contas de resultado), **exige_pessoa**, ativo | Só a analítica (5º nível) recebe partida. A natureza é de cada conta: no grupo 3, os grupos que juntam receitas e despesas, e a apuração, são Resultado. Conta que exige pessoa recusa partida sem pessoa (razão por cliente, fornecedor, operadora ou sócio). Conta inativa não recebe partida |
| RegraContabil (`CompartilhadoModel`) | evento, descrição, linhas (débito ou crédito, valor de origem, de onde vem a conta), histórico padrão, ativo | Uma regra por evento; padrões na seção 3; alterar exige `contabilidade.configurar` |
| LancamentoContabil (`EmpresaModel`) | número, data (competência), histórico, origem (evento e documento), automático ou manual, estorno_de, estornado, criado_por | As partidas somam zero |
| PartidaContabil | lançamento, conta, débito, crédito, centro de custo (opcional), pessoa (opcional) | Débito ou crédito, nunca os dois; conta analítica |

Ligações em outros módulos: `CategoriaFinanceira.conta_contabil` (de-para) e `conta_contrapartida` (opcional: onde fica o título
manual da categoria, ex.: Salários a pagar, Simples Nacional a recolher), `ContaFinanceira.conta_contabil` (ativo; passivo no tipo
Cartão; na conta compartilhada, a mesma em todas as empresas participantes), `Titulo.rateio` (títulos de cada empresa
ligados pelo rateio, dec. 336), `Titulo.conta_contrapartida` (onde o título fica: Clientes, Outras contas a receber, Fornecedores, Contas a pagar,
Adiantamento de clientes ou a contrapartida da categoria).

### Plano de contas padrão (`docs/dados/plano_de_contas.csv`, tarefa 1.24)
- **Estrutura** (Lei 6.404, arts. 178 a 187; ITG 1000, Anexo 11): 1 Ativo (circulante e não circulante); 2 Passivo (circulante e
  não circulante) e 2.3 Patrimônio líquido; 3 Resultado: 3.1 receitas e deduções, 3.2 custos, 3.3 despesas operacionais (vendas,
  administrativas, entrega e frota, depreciação, outras), 3.4 resultado financeiro, 3.8 tributos sobre o lucro (inativo no Simples)
  e 3.9 apuração do resultado.
- **Modelo aprovado** (dec. 334, 346, 492): o contador aprovou a proposta em 2026-11-22; `docs/dados/plano_de_contas.csv` é a carga
  padrão de cada instalação, e a linha do DRE de cada conta é o modelo do DRE.
- **Alteração pelo usuário** depois da liberação (dec. 346), com `contabilidade.configurar`: incluir contas, renomear, mudar a linha
  do DRE, exigir pessoa e inativar. Conta com partidas não é excluída (só inativada) e não muda de código, de natureza nem de
  analítica para sintética; conta de sistema em uso, ligada a categoria ou a conta financeira ativa, não é inativada. Toda alteração
  fica no histórico.
- Bancos: uma analítica por banco, criada na implantação. Contas de outros regimes e opções (IBS e CBS fora do DAS, ICMS normal,
  IRPJ e CSLL) e as de depreciação (as empresas não lançam depreciação, dec. 341) vêm inativas; o contador pode ativá-las.
- Colunas do arquivo: `conta_sistema` (parâmetro que aponta a conta, inclusive os das etapas seguintes), `etapa` (quando a conta
  passa a receber lançamentos; "manual" = só lançamento do contador) e `linha_dre` (proposta até o modelo de DRE do dono).
- **Saldo de implantação** (2.3.9.01.01, no patrimônio líquido): contrapartida da abertura; zera com o **balanço de abertura do
  contador**, lançado à mão na virada.
- **Encerramento do exercício** (etapa 9): zera receitas e despesas contra a apuração do resultado e leva o resultado a lucros ou
  prejuízos acumulados.

### Conta compartilhada e rateio entre empresas (dec. 336, 347 e 348)
Entram na tarefa 10.0, antes da segunda empresa (dec. 554).
- Cada empresa contabiliza só as suas operações: a sua parte do título rateado (um título por empresa) e os seus movimentos na conta
  compartilhada, contra a conta contábil da conta financeira. **Não há lançamento entre empresas nem acerto ou devolução de valores**
  (dec. 348).
- O saldo da conta compartilhada na contabilidade de cada empresa é gerencial e pode ficar negativo; a soma das empresas bate com o
  banco.
- Créditos e débitos com empresas ligadas ficam para o **crédito do cliente usado em outra empresa** (dec. 374, tarefa 10.0) e para as
  vendas e os empréstimos entre empresas de CNPJ diferente (etapa 5 e lançamento manual); a conta corrente entre matriz e filiais (dec. 335), para as transferências de estoque entre elas (etapa 5) e o crédito do cliente usado entre elas (etapa 1).
  A pessoa da partida é a outra empresa (`Empresa.pessoa`).

## 3. Regras de contabilização da etapa 1 (padrão)
| Evento | Débito | Crédito |
| --- | --- | --- |
| Título **manual** a pagar criado (na competência) | Conta da categoria | Contrapartida da categoria (padrão: Contas a pagar) |
| Título **manual** a receber criado | Contrapartida da categoria (padrão: Outras contas a receber) | Conta da categoria |
| Título gerado por módulo (venda, entrada, antecipado) | — (quem contabiliza é o módulo) | — |
| Baixa de título a receber | Banco ou caixa (e Descontos concedidos, se houver) | Contrapartida do título (e Juros recebidos, se houver) |
| Baixa de título a pagar | Contrapartida do título (e Juros pagos, se houver) | Banco ou caixa (e Descontos obtidos, se houver) |
| Estorno de baixa, cancelamento de título | Lançamento inverso do original | |
| Pedido faturado — receita | Clientes (parte a prazo e à vista), Adiantamento de clientes (parte antecipada já contabilizada), Créditos de clientes (crédito usado) | Conta de receita do pedido (de-para da conta de receita, dec. 328) e Frete cobrado |
| Pedido faturado — custo | CMV (itens vendidos) e Bonificações concedidas (itens bonificados) | Estoque (custo do dia) |
| Cancelamento de pedido faturado | Inverso dos lançamentos do faturamento | |
| Recebimento antecipado (antes do faturamento) | Banco ou caixa | Adiantamento de clientes |
| Pedido não faturado cancelado com antecipado recebido (dec. 289) | Adiantamento de clientes | Créditos de clientes |
| Crédito do cliente devolvido em dinheiro | Créditos de clientes | Contas a pagar (título ao cliente) |
| Crédito do cliente usado em outra empresa (dec. 374, tarefa 10.0) | Na que aceitou: Créditos com empresas ligadas (pessoa: a de origem); na de origem: Créditos de clientes | Na que aceitou: Clientes (o título abatido); na de origem: Débitos com empresas ligadas (pessoa: a que aceitou). Entre matriz e filial, a conta corrente entre elas |
| Entrada de mercadoria | Estoque (com frete, despesas e o DAE da antecipação rateados) | Fornecedores (valor da nota) e ICMS a recolher (DAE da antecipação parcial das compras de outros estados, dec. 340) |
| Item bonificado pelo fornecedor (custo zero) | — | — |
| Ajuste de estoque e inventário | Perdas de estoque (perda) ou Estoque (sobra) | Estoque (perda) ou Sobras de estoque (sobra) |
| Recálculo de custo desde uma data | Estorno e novo lançamento do custo das vendas e dos movimentos afetados, nas datas deles | |
| Transferência entre contas | Conta de destino | Conta de origem |
| Encontro de contas (dec. 200, 565) | Conta dos títulos a pagar compensados (ex.: Fornecedores), pelo valor compensado | Conta dos títulos a receber compensados (ex.: Clientes); o título do saldo fica na conta do lado maior, sem lançamento novo |
| Título rateado entre empresas e baixa na conta compartilhada (dec. 336, 348, tarefa 10.0) | Cada empresa lança a sua parte pelas regras do título manual e da baixa | Sem lançamento entre empresas |
| Ajuste manual de conta financeira | Conta financeira ou conta escolhida | Conta escolhida ou conta financeira |
| Fechamento de caixa com diferença | Caixa (sobra) ou Falta de caixa | Sobra de caixa ou caixa (falta) |
| Implantação: contas, estoque de abertura, títulos importados | Bancos, caixas, Estoque, Clientes; Saldo de implantação (títulos a pagar) | Saldo de implantação; Fornecedores e Contas a pagar |
| Balanço de abertura do contador (lançamento manual) | Imobilizado, Saldo de implantação e demais saldos devedores | Depreciação acumulada, empréstimos, obrigações, capital e lucros acumulados; o Saldo de implantação termina zerado |

As etapas seguintes acrescentam as suas regras: cartão (recebíveis e taxa), cheques, devoluções, comissões, empréstimos,
vendas entre empresas, marketplaces e IBS e CBS (se a empresa sair do DAS). Exemplos de cada lançamento: planilha
do levantamento 14.

## 4. Relatórios (etapa 1)
**Diário** e **balancete** por período, por empresa e consolidado das empresas liberadas, com o caminho até o documento de origem.
**Extrato da conta** (razão, dec. 343): consulta em tela e relatório (PDF e Excel) de qualquer conta, analítica ou sintética (soma das
filhas), aberto pelo plano de contas e pelo balancete: saldo anterior, cada partida (data, lançamento, histórico, documento de origem
com link, pessoa, centro de custo, débito, crédito e saldo após), totais e saldo final; filtros por período, empresa ou consolidado,
pessoa e centro de custo. Na conta compartilhada, o consolidado mostra a conta inteira, com a coluna empresa. O **DRE** (no modelo aprovado, com o detalhe por categoria e canal de venda, dec. 492 e 493, `10_controladoria.md`) e o **balanço gerencial**, com o encerramento do
exercício, ficam na etapa 9 (o balancete já mostra os saldos desde a etapa 1).

## 5. Conferência contábil × módulos (rotina diária)
Compara os saldos das contas de sistema com os módulos: Clientes e Contas a receber × títulos a receber em aberto; Fornecedores e
Contas a pagar × títulos a pagar em aberto; Estoque × valor do estoque (saldo × custo médio); bancos e caixas × saldos das contas
financeiras; Adiantamento e Créditos de clientes × antecipados e créditos em aberto; na conta compartilhada, o saldo contábil de cada empresa ×
o saldo dela na conta financeira. Diferença gera aviso ao administrador.

## 6. Permissões
- `contabilidade.configurar`: plano de contas, de-para, contas de sistema e regras de contabilização.
- `contabilidade.lancar_manual`: lançamento manual e estorno, com motivo (`LogAcaoSensivel`).
- Relatórios: permissão de ver do módulo e a opção "vê resultado".

## 7. Testes obrigatórios
- Todo lançamento tem débitos iguais aos créditos; partida com débito e crédito ao mesmo tempo é rejeitada; conta sintética não
  recebe partida.
- Faturar pedido com Pix antecipado e boleto lança a receita, Clientes, a baixa do Adiantamento e o CMV contra o Estoque pelo
  custo do dia; item bonificado vai para Bonificações concedidas.
- Baixa com juros e com desconto lança cada valor na sua conta.
- Estornar uma baixa ou cancelar um pedido faturado gera o lançamento inverso ligado ao original; nada é apagado.
- Título manual de despesa lança a despesa na competência contra a contrapartida da categoria (ex.: salários em Salários a pagar;
  sem contrapartida, Contas a pagar); a baixa só mexe nessa conta e no banco.
- Categoria sem conta contábil impede gravar o título, com mensagem clara.
- Entrada de mercadoria lança Estoque contra Fornecedores e, na compra de outro estado, a diferença de ICMS em ICMS a recolher; item
  bonificado não gera lançamento.
- Conta que exige pessoa recusa partida sem pessoa; conta inativa ou sintética não recebe partida.
- A carga do plano padrão confere: código único, mãe sintética, máscara N.N.N.NN.NN e contas de sistema existentes.
- Implantação seguida do balanço de abertura deixa o Saldo de implantação zerado.
- Encontro de contas: débito na conta dos títulos a pagar e crédito na dos títulos a receber, pelo valor compensado; o título do
  saldo não gera lançamento novo; o estorno inverte tudo.
- Rateio entre empresas (tarefa 10.0): cada empresa contabiliza só o seu título (a soma das partes é o total); a baixa na conta compartilhada lança
  em cada empresa a sua parte no banco; não há lançamento entre empresas.
- Extrato da conta: saldo anterior + débitos − créditos = saldo final (conta devedora), igual ao balancete; conta sintética soma as filhas.
- Plano alterado pelo usuário: conta com partidas não é excluída nem muda de código ou de natureza; conta de sistema em uso não é
  inativada.
- Perda e sobra de inventário vão para as suas contas pelo custo do dia.
- Recálculo de custo estorna e refaz o CMV das vendas afetadas, nas datas delas.
- Conferência: Clientes = títulos a receber em aberto; Estoque = valor do estoque; bancos = contas financeiras; diferença gera aviso.
- Lançamento com data na trava de movimentação é recusado; usuário sem "vê resultado" não vê balancete nem razão.
- Isolamento entre empresas.

## 8. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
