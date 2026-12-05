# Especificação — Financeiro (app `financeiro`)

**App Django:** `financeiro` · **Etapas:** 1 (básico); 3 (Inter, conciliações e financeiro completo); 4 (cheques)

Controle de contas a pagar e a receber, contas bancárias, caixa, cheques, cobrança, integração bancária e fluxo de caixa.
Comissões ficam em `09_comissoes.md`; DRE e painéis, em `10_controladoria.md`.
**Movimentos são por empresa** (`EmpresaModel`); **tabelas de apoio são compartilhadas entre todas as empresas** (`CompartilhadoModel`).
Todo valor em `Decimal(15,2)`; toda operação que altera saldo dentro de `transaction.atomic()`;
**nada financeiro é apagado** — corrige-se com estorno ou cancelamento, sempre com motivo.

## 1. Tabelas de apoio (`CompartilhadoModel`)

| Model | Campos | Regras |
| --- | --- | --- |
| CategoriaFinanceira — **plano financeiro** | codigo, nome, natureza (Receita/Despesa, na conta), categoria_pai, **conta do plano de contas** (de-para), **contrapartida** (opcional), **uso** (Livre ou Só pelos módulos), **centro de custo padrão** (dec. 402), **empresas** (vazio = todas), ativo | Categorias do fluxo de caixa, do orçado × realizado e dos títulos, montadas a partir do **modelo do dono** (`docs/dados/plano_financeiro.csv`, dec. 317, com conta, contrapartida e uso de cada categoria): grupos e contas com os códigos atuais. Só a conta (sem filhas) recebe lançamento; por isso o código é único **entre as categorias do mesmo nível** (ex.: 220 é grupo e também conta). Cada conta aponta a sua conta do plano de contas. **Contrapartida:** conta onde fica o título manual da categoria até a baixa (ex.: salários em Salários a pagar, DAS em Simples Nacional a recolher, retiradas em Lucros a pagar); vazia = Contas a pagar ou Outras contas a receber. **Só pelos módulos:** categorias lançadas pelos módulos (vendas, compra de mercadorias, sobras e perdas de estoque, devoluções, sobra e falta de caixa, implantação) não aparecem no título manual, para não contar duas vezes. Conta com empresas marcadas só aceita lançamento nelas |
| ContaContabil — **plano de contas** | ver `16_contabilidade.md` | Ativo, passivo, patrimônio líquido, receita, despesa e resultado (`docs/dados/plano_de_contas.csv`); base dos lançamentos contábeis, do DRE e do balanço. Contas bancárias e caixas apontam uma conta de ativo; a do tipo Cartão (cartão de crédito da empresa), uma de passivo |
| CentroCusto | nome, **centro_pai**, ativo | **Obrigatório** nos títulos e lançamentos (dec. 402): no manual, o usuário escolhe; no automático, vem da categoria ou do parâmetro `centro_custo_padrao` da empresa. **Em árvore** (decisão 208), só os sem filhos recebem lançamentos |
| RegraRateio | nome, linhas (centro de custo, percentual), ativo | Decisão 208; soma = 100%. Escolhida no lançamento, divide o valor entre os centros (`TituloRateio`); arredondamento no último |
| FormaPagamento | nome, tipo (Dinheiro, Pix, Boleto, Cartão crédito, Cartão débito, Transferência, Cheque, Outros), dias_compensacao, taxa_percentual, **concede_credito** (bool), ativo | Taxa usada para prever o líquido de cartão. `concede_credito`: a forma consome o limite do cliente (boleto, duplicata, cheque pré). A conta sugerida nos títulos e na baixa (dec. 286) é a da empresa, em `FormaPagamentoEmpresa` |
| CondicaoPagamento | (já criada no cadastro) + parcelas | Ver abaixo |
| CondicaoPagamentoParcela | condicao, numero, dias, percentual | Soma dos percentuais = 100%; diferença de arredondamento vai para a última parcela |

`FormaPagamentoEmpresa` (`EmpresaModel`, levantamento 17): forma, **ativa na empresa** (padrão sim) e **conta sugerida** (conta
corrente ou caixa da empresa, ou conta compartilhada de que ela participa). Forma inativa na empresa não aparece no pedido nem na
baixa dessa empresa; cada empresa tem as suas contas, por isso a conta sugerida não fica na forma.

**Contas automáticas** (dec. 317): os lançamentos que o sistema faz sozinho usam a conta definida em parâmetro por empresa
(`docs/parametros.md`): título da venda faturada, da entrada de mercadoria, juros e multa recebidos e pagos, desconto concedido e
obtido, frete cobrado, sobra e falta de caixa, taxa de cartão, títulos importados na implantação, empréstimos e comissões.
Cada operação também gera o seu **lançamento contábil** em partidas dobradas (`16_contabilidade.md`, dec. 330).

## 2. Movimentos (`EmpresaModel`)

### ContaFinanceira (`CompartilhadoModel`, dec. 347)
**empresa titular**, **empresas participantes** (uma, várias ou todas; botão "marcar todas"), banco (código e nome), agencia, conta,
tipo (Corrente, Poupança, Caixa, Aplicação, Cartão), saldo_inicial (da titular), data_saldo_inicial, **conta do plano de contas**
(ativo; passivo no tipo Cartão), **limite de cheque especial** e se ele entra no fluxo de caixa (FC07), ativo.
- Cada empresa tem a sua conta no Inter (dec. 399); as compartilhadas seguem as regras abaixo.
- **Na etapa 1, a conta é só da empresa titular:** as empresas participantes, o extrato e a conciliação com todas entram na tarefa
  10.0, antes da segunda empresa (dec. 554).
- Só as empresas participantes lançam na conta (o título de uma empresa só é baixado em conta em que ela participa); a titular
  sempre participa; empresa nova não entra sozinha.
- Cada movimento guarda a **empresa da operação**. Saldo da conta = saldo inicial + movimentos de todas as empresas; a tela mostra
  também o saldo de cada empresa.
- **Extrato e conciliação da conta compartilhada** mostram todas as empresas participantes (coluna empresa e totais por empresa) para
  quem tem acesso a todas elas; quem não tem vê só as suas, com aviso de saldo parcial, e não concilia.
- Cada empresa contabiliza os seus movimentos na conta, **sem acerto nem devolução de valores entre as empresas** (dec. 348): o saldo
  de cada empresa na conta é gerencial e pode ficar negativo; a soma bate com o banco (`16_contabilidade.md`).

### Titulo (contas a pagar e a receber num model só)
| Campo | Tipo | Regra |
| --- | --- | --- |
| tipo | Pagar / Receber | obrigatório |
| numero | sequencial por empresa e tipo | automático |
| pessoa | FK Pessoa | obrigatório; cliente para Receber, fornecedor para Pagar |
| documento | texto | nº da nota, boleto, contrato |
| parcela, total_parcelas | inteiros | ex.: 2 de 3 |
| data_emissao, data_vencimento | datas | vencimento ≥ emissão |
| valor | Decimal | > 0 |
| categoria | FK CategoriaFinanceira | obrigatória; tipo compatível (Receita para Receber) |
| conta_contrapartida | FK ContaContabil | onde o título fica no patrimônio (Clientes, Outras contas a receber, Fornecedores, Contas a pagar, Adiantamento de clientes), definida pela origem; no título manual, a contrapartida da categoria, se houver; usada na contabilização da baixa (`16_contabilidade.md`) |
| centro_custo | FK CentroCusto | **obrigatório** (dec. 402): escolhido no manual; nos gerados, o da categoria ou o padrão da empresa |
| forma_pagamento_prevista, conta_prevista | FKs | opcionais |
| origem | Manual, Venda, Compra, Nota fiscal, Renegociação, Comissão, Cheque devolvido, **Encontro de contas, Fatura, Desdobramento, Agrupamento, Empréstimo** | + referência ao documento de origem |
| data_competencia | data | padrão = data de emissão; usada no DRE por competência |
| boleto / cobrança Pix | dados da cobrança bancária (nosso número, linha digitável, código Pix, situação) | preenchidos pela integração com o banco |
| situacao | Aberto, Parcial, Quitado, Cancelado, Renegociado | **calculada** pelas baixas e cancelamentos |
| saldo | Decimal | calculado: valor − soma das baixas ativas (principal) |
| observacao | texto | opcional |

### Baixa (pagamento ou recebimento de um título)
titulo, data, valor_principal, juros, multa, desconto, valor_total (calculado),
conta_financeira, forma_pagamento, estornada (bool), motivo_estorno, estornada_por, estornada_em.
- Permite **baixa parcial** (situação vira Parcial) e várias baixas no mesmo título.
- **Baixa dos títulos do pedido** (dec. 286): cada forma de pagamento do pedido vira títulos próprios, com a conta prevista; o
  financeiro baixa um a um ou **em lote por forma e data** (ex.: todos os Pix do dia na conta do banco, todo o dinheiro do dia no
  caixa), e cada baixa gera o movimento na conta corrente ou no caixa escolhido (sugerido pela conta prevista).
- Baixa maior que o saldo é rejeitada.
- **Estorno** não apaga: marca a baixa como estornada, gera movimento contrário e recalcula a situação.
- A baixa publica o evento `titulo_baixado` e o estorno, `baixa_estornada` (arquitetura 2.8).
- **Baixa conciliada** (decisão 120): baixa já conciliada com o extrato bancário não pode ser estornada nem alterada. É preciso
  antes **desfazer a conciliação**, com a permissão `financeiro.desfazer_conciliacao` e motivo; tudo entra na auditoria de ações sensíveis.

### MovimentoFinanceiro (extrato da conta)
conta, **empresa da operação** (`EmpresaModel`), data, tipo (Crédito/Débito), valor, descricao, origem (Baixa, Transferência, Ajuste,
Estorno), referência à origem, conciliado (bool).
- Saldo da conta = saldo_inicial + créditos − débitos até a data.
- **Transferência** entre contas gera dois movimentos ligados, da mesma empresa (inclusive de ou para uma conta compartilhada).
- **Ajuste manual** exige `financeiro.ajustar_conta` e motivo.

### Conciliação bancária
- Extrato **via API do Banco Inter** (ver Integração bancária). Sem importação de OFX: só o Inter é usado (dec. 400).
- O sistema sugere o pareamento com movimentos do mesmo valor e data próxima.
- Usuário confirma, cria lançamento para o que não existir ou ignora.
- Uma linha do extrato pode ser conciliada com vários movimentos (ex.: baixa conjunta dos títulos de um rateio, de empresas
  diferentes na conta compartilhada).

### Rateio entre empresas (dec. 336 e 348)
Entra na tarefa 10.0, antes da segunda empresa (dec. 554).
`RegraRateioEmpresas` (`CompartilhadoModel`): nome, linhas (empresa, percentual), ativo; soma = 100%.
`RateioTitulo` (`CompartilhadoModel`): regra (opcional), descrição, valor total, criado_por; cada título da parte guarda `rateio` e
`percentual`.
- O título manual pode ser **rateado entre empresas no lançamento** (regra cadastrada ou percentuais digitados), só entre empresas
  liberadas para o usuário: o sistema cria **um título para cada empresa**, pela parte dela, com o mesmo fornecedor (ou cliente),
  documento, categoria e vencimentos, ligados pelo rateio. Cada empresa tem a sua despesa (ou receita) e a sua obrigação; não há
  lançamento nem acerto entre empresas (dec. 348).
- A soma das partes é igual ao total; os centavos ficam na empresa que lançou.
- **Baixa conjunta** dos títulos do rateio numa **conta compartilhada** em que todas as empresas participam: cada título gera o
  movimento da sua empresa, e a conciliação junta esses movimentos com a linha única do extrato.
- Alterar ou cancelar o rateio: só sem baixa em nenhum dos títulos; refaz as partes.

### CreditoCliente e UsoCredito (créditos de clientes — etapa 1, dec. 289)
`CreditoCliente`: cliente, origem (pagamento antecipado de pedido cancelado — dec. 289; sobra de pagamento antecipado no corte —
dec. 288; devolução de venda — etapa 4; pagamento a maior; ajuste), valor, saldo, data, documento de origem, situação.
`UsoCredito`: crédito, pedido ou título abatido, valor, situação (Reservado, Usado, Liberado), data.
- O crédito vale **em qualquer empresa** (dec. 374; antes, só na de origem). O saldo do cliente em todas as empresas é uma consulta
  entre empresas, num selector próprio (exceção controlada, como o crédito disponível).
- **Uso em outra empresa** (tarefa 10.0, antes da segunda empresa, dec. 554): o pedido ou o título da empresa que aceitou é abatido pelo crédito, e o service lança, na mesma transação:
  na que **aceitou**, um **empréstimo concedido** à empresa de origem (título a receber dela, origem Empréstimo); na de **origem**, o uso
  do crédito e um **empréstimo obtido** da que aceitou (título a pagar a ela). As pessoas dos títulos são as empresas (`Empresa.pessoa`);
  entre matriz e filial, a conta é a conta corrente entre elas (`16_contabilidade.md`). O lançamento na empresa de origem é feito pelo
  sistema, mesmo que o usuário não tenha acesso a ela, e só mostra a ele o valor usado.
- A comissão da venda é da empresa que vendeu (dec. 460).
- Usar crédito num pedido o **reserva** na confirmação; o faturamento marca o uso; cancelar o pedido libera a reserva.
  Saldo disponível = saldo − reservas; uso acima do disponível é rejeitado. No corte, a reserva é dividida na mesma proporção do
  pedido (dec. 287), e a **sobra de pagamento antecipado** vira crédito já reservado para o pedido de saldo (dec. 288).
- O crédito também abate títulos em aberto do cliente, total ou parcialmente; cada uso é registrado. Se o título da venda devolvida
  ainda estiver em aberto, o crédito da devolução abate primeiro esse título.
- **Devolução em dinheiro** só com `financeiro.devolver_credito`: gera título a pagar ao cliente. Crédito lançado à mão (origem
  ajuste) exige `financeiro.ajustar_credito` e motivo. As duas ações gravam `LogAcaoSensivel`.
- Crédito com fornecedor (`CreditoFornecedor`): mesmo conceito, gerado por devolução de compra já paga.

### Cheque
Até a etapa 4 (dec. 277), cheque é apenas uma forma de pagamento: o título é baixado manualmente quando o cheque compensa.
A custódia descrita abaixo entra na tarefa 4.9.
banco, agência, conta, número, emitente (nome e CPF/CNPJ), valor, data de emissão, **bom para**, cliente que entregou,
títulos que ele paga, situação (Em custódia, Depositado, Compensado, Devolvido, Reapresentado, Repassado a fornecedor, Resgatado).
- Receber com cheque registra o cheque e baixa o título como "a compensar": o saldo bancário só muda na compensação.
- **Cheque devolvido** reabre a dívida do cliente (novo título de origem Cheque devolvido), registra o motivo (alínea)
  e conta para o bloqueio por atraso.
- Cheque de terceiros pode ser repassado a fornecedor para pagar um título.
- Agenda de cheques por data "bom para"; cheques pré-datados entram no fluxo de caixa previsto.

### Caixa (recebimentos em dinheiro)
`CaixaSessao`: conta financeira do tipo Caixa, operador, abertura (data, hora, saldo inicial), fechamento (data, hora,
valor contado, valor esperado, diferença, justificativa), situação (Aberto, Fechado, Conferido).
- Só se recebe em dinheiro com um caixa aberto pelo operador; cada operador tem o seu.
- Movimentos do caixa: recebimentos, **sangria** (retirada para o banco ou cofre) e **suprimento** (reforço de troco).
- **Troco:** na baixa em dinheiro, o operador informa o valor recebido e o sistema mostra o troco; o caixa registra só o valor
  baixado. Valor recebido menor que o devido é baixa parcial.
- Fechamento: o operador informa o valor contado **sem ver o esperado** (fechamento cego); a diferença exige justificativa.
- Conferência do fechamento por quem tem `financeiro.conferir_caixa`. Caixa fechado não aceita novos movimentos.

### Recebíveis de cartão (maquininha)
Taxas por adquirente (Inter Granito, Cielo), bandeira, modalidade e número de parcelas, com vigência (dec. 385); o Pix recebido pelo
Inter não tem taxa. A conciliação compara NSU, valor e data e avisa quando a taxa cobrada difere da cadastrada (dec. 417).
**Até a etapa 3** (dec. 277): a venda com cartão gera o título com a forma Cartão, baixado **manualmente** quando a operadora
paga. Esse título **não consome o crédito do cliente** e não entra na cobrança nem no bloqueio por atraso (o cliente já pagou).
Na etapa 3 entra o controle de recebíveis abaixo.

`RecebivelCartao`: título(s) de origem, operadora (adquirente), bandeira, tipo (débito, crédito à vista, crédito parcelado),
número de parcelas, NSU/autorização, valor bruto, **taxa**, valor líquido, **data prevista do crédito** de cada parcela,
situação (A receber, Recebido, Antecipado, Cancelado/Chargeback).
- Receber com cartão baixa o título do cliente (ele já pagou) e cria os recebíveis contra a operadora.
- Operadoras usadas hoje: **Inter (Granito)** e **Cielo**; o cadastro de operadoras permite incluir outras.
- Taxas e prazos por operadora, bandeira e tipo ficam num cadastro (`TaxaCartao`), com vigência; a diferença entre bruto e
  líquido é lançada como despesa financeira (taxa de cartão).
- O saldo bancário só muda quando o crédito da operadora cai na conta; os recebíveis entram no fluxo de caixa previsto.
- Conferência: relatório de recebíveis previstos × créditos no extrato; antecipação e chargeback com lançamento próprio.
- A comissão do vendedor considera o pagamento com cartão como recebido na data da venda.

### Integração bancária — Banco Inter, por API
Decisão 2026-11-15: **as integrações bancárias ficam centralizadas no Inter**. Só o Inter é usado (dec. 400): não há
importação de OFX; uma conta de outro banco, se surgir, é lançada e conciliada à mão.
- **Boleto e Pix de cobrança** emitidos direto do título a receber; a linha digitável e o código Pix vão no pedido, na nota e no e-mail.
- **Pix dinâmico** (dec. 509): Pix gerado pela API do Inter, com valor e validade (`horas_validade_pix`), para **um ou mais títulos do
  mesmo cliente** (cobrança do financeiro), para o **pedido** (`04_vendas.md`) e para o **caixa do balcão** (validade
  `minutos_validade_pix_caixa`). Sempre pode ser gerado de novo: o novo cancela o anterior no banco. Pago, os títulos são baixados
  sozinhos, do vencimento mais antigo ao mais novo, com os juros e a multa que o usuário lançou ao gerar (dec. 406); pagamento a mais
  vira crédito do cliente (dec. 374). O QR Code (`segno`), o Pix copia e cola, o valor e a validade saem na impressão (pedido,
  segunda via, aviso de cobrança) e vão no envio com um clique (dec. 447).
  Cada Pix gerado é uma `CobrancaPix` (`EmpresaModel`): cliente, origem (Pedido, Cobrança ou Caixa), títulos com o valor, os juros e
  a multa de cada um (`CobrancaPixTitulo`), valor total, validade, `txid` (chave de idempotência), situação (Ativa, Paga, Cancelada,
  Expirada), EndToEndId e data do pagamento. Gerar, cancelar a anterior e baixar ficam num service único (arquitetura 2.9).
- **Baixa automática:** o banco avisa o pagamento e o sistema baixa o título, com juros e multa recebidos.
- **Extrato automático** para a conciliação.
- **Pagamentos** a fornecedores pela API, em lote, com aprovação final no app do Inter (seção Pagamento em lote).
- Credenciais e certificado da API **por empresa**, guardados criptografados; ambiente de testes usado em desenvolvimento e homologação.
- A integração fica isolada em `financeiro/integracoes/inter/`, atrás de uma interface comum, para permitir outros bancos depois.
- A rotina `atualizar_homologacao` desliga esta integração na homologação.

### Ajustes no título aberto (decisão 201)
`AjusteTitulo`: título, tipo (Acréscimo, Desconto, Juros, Multa, Ajuste), valor, **categoria** (vai para o DRE na linha dela), motivo, usuário.
- Atualiza o saldo do título na hora; o histórico do título mostra valor original, ajustes e baixas.
- Desconto e ajuste a menor exigem `financeiro.ajustar_titulo`; todos gravam `LogAcaoSensivel`. Estorno do ajuste volta o saldo.

### Encontro de contas (decisão 200; na etapa 1, tarefa 1.27, dec. 565)
Tela "Encontro de contas": seleciona títulos a **receber** e a **pagar**, da mesma pessoa **ou de pessoas diferentes**.
- O sistema mostra o total de cada lado e a diferença; a compensação baixa os títulos pelo menor total (baixas com forma "Compensação",
  sem movimento bancário) e **gera um título do saldo** para quem ficou devendo, ligado aos originais.
- Entre pessoas diferentes, exige a permissão especial `financeiro.encontro_entre_pessoas` e motivo (sem anexo).
- Estorno do encontro desfaz todas as baixas e cancela o título de saldo (se não tiver baixa).

### Desdobrar e agrupar títulos (decisão 209)
- **Desdobrar:** um título aberto vira vários (valores e vencimentos informados, soma igual ao saldo); o original fica "Desdobrado".
- **Agrupar:** vários títulos abertos da mesma pessoa e tipo viram um; os originais ficam "Agrupado".
- Os dois guardam o vínculo com os originais e podem ser desfeitos enquanto os novos não tiverem baixa.

### Empréstimos e adiantamentos (decisão 202)
`Emprestimo` (`EmpresaModel`): tipo (**Obtido**, **Concedido**, **Adiantamento a fornecedor**, **Vale de funcionário**, **Adiantamento de viagem**
— acertado no retorno da viagem, `08_logistica.md`), pessoa, conta,
data, valor, juros (percentual ou valor), cronograma de devolução (parcelas), observação, situação.
- **Obtido:** entra na conta e gera títulos a pagar das parcelas. **Concedido / vale / adiantamento:** sai da conta e gera títulos a receber
  das parcelas (ou crédito com o fornecedor, abatido na entrada da nota — `06_compras.md`).
- Principal usa categorias marcadas como **patrimoniais** (não entram no DRE); **só os juros** entram no DRE, como receita ou despesa financeira.
- Vale de funcionário descontado em folha: a baixa é feita manualmente no financeiro (folha fica fora do App).

### Recibo (decisão 203)
**Opcional:** a baixa é feita normalmente; na consulta do título ou da operação (baixa, encontro, empréstimo) há o botão "Imprimir recibo"
(PDF com empresa, pessoa, valor por extenso, forma, referência e campo de assinatura). Reimpressão sempre disponível.

### Pagamento em lote (borderô) pelo Inter (decisão 204)
- **Borderô** (dec. 404, 405) — `Bordero` (`EmpresaModel`): número, conta de pagamento, data de pagamento (sempre a data combinada com o fornecedor, o vencimento do título, dec. 487), itens (`BorderoTitulo`:
  título e valor), total, situação (`docs/estados.md`), aprovado por e em. Os títulos (boleto lido pelo código de barras ou linha
  digitável, Pix copia e cola ou chave) são escolhidos na consulta de títulos a pagar; o borderô é aprovado no App por quem tem
  `financeiro.aprovar_pagamento` antes de ir ao Inter. Título com dados bancários em carência (dec. 428) não entra.
- Na consulta de títulos a pagar, seleciona os títulos (boleto com linha digitável ou Pix com chave) e **envia o lote ao Inter** pela API.
  O App só envia: **a aprovação final é feita no app do Inter** por quem tem a alçada no banco. O retorno baixa os títulos pagos.
- Exige `financeiro.aprovar_pagamento` para enviar; envio grava `LogAcaoSensivel`.
- **Notas com duplicata sem título:** as notas recebidas pela manifestação trazem as duplicatas; nota com duplicata sem título a pagar
  lançado gera aviso na central de notificações, com botão "Lançar título". (DDA retirado do escopo.)

### Dados para pagamento no título a pagar (decisão 210)
No título a pagar, bloco **Pagamento**: forma (Boleto, Pix, Transferência), **linha digitável ou código de barras** (leitura por leitor ou
digitação), **chave Pix** e tipo da chave, ou banco, agência, conta e CPF/CNPJ do favorecido. A conta cadastrada do fornecedor é sugerida.
Validações ao salvar:
- **Boleto:** dígitos verificadores da linha digitável (pega erro de digitação); **valor e vencimento** contidos na linha comparados com o
  título (diferença gera aviso); banco emissor exibido.
- **CNPJ do beneficiário do boleto:** a linha digitável **não traz o CNPJ** de quem recebe. A conferência só é possível pela consulta do
  boleto registrado que o banco faz antes de pagar. Se a API do Inter devolver o beneficiário nessa consulta, o sistema compara com o
  CNPJ do fornecedor (mesma raiz aceita filial) e **bloqueia o envio** quando for diferente; se não devolver, a conferência é a do app do
  Inter na aprovação, onde aparece o beneficiário. Confirmar na tarefa da integração.
- **Pix:** chave do tipo CNPJ ou CPF é comparada direto com o documento do fornecedor (diferente = bloqueia; só envia quem tem `financeiro.liberar_pagamento_divergente`). Para chave
  e-mail, telefone ou aleatória, a consulta da chave no banco devolve o nome e parte do documento do dono; se a API do Inter oferecer,
  o sistema mostra e compara antes do envio.
- Alterar os dados de pagamento de um título já aprovado grava `LogAcaoSensivel` (proteção contra fraude de troca de boleto).

### Painel de conciliação de conta corrente (decisão 205)
Substitui a conciliação simples. Por conta e período:
- **Duas grades lado a lado:** lançamentos do sistema × extrato (API do Inter). O painel principal mostra **só os pendentes**;
  a **consulta de conciliação** mostra todos, inclusive os já conciliados, com quem conciliou e quando.
- **Sugestão automática** por valor, data próxima e nome no histórico do extrato (ex.: "PIX FULANO" × título do cliente Fulano);
  o usuário confirma. Conciliar um com vários (ex.: um depósito que paga três títulos) é permitido quando os totais batem.
- **Registrar débito / Registrar crédito:** seleciona a linha do extrato, escolhe a **categoria** (conta do plano), centro de custo e
  histórico; o sistema cria o lançamento e já o concilia (tarifas, juros, rendimentos).
- **Transferência:** a partir de uma linha do extrato, registra a transferência entre contas próprias, já conciliada.
- **Pix:** conciliação pelo identificador da transação (EndToEndId) com os recebimentos Pix do sistema; Pix sem cobrança identifica o
  cliente pelo CPF ou CNPJ do pagador e sugere a baixa dos títulos dele (dec. 401).
- **Regras de classificação do extrato** (dec. 401) — `RegraExtrato` (`EmpresaModel`): texto que o histórico contém, tipo (Débito ou
  Crédito), valor máximo (opcional), categoria, centro de custo e histórico. A linha que casa com uma regra já vem classificada para o
  usuário confirmar (ex.: "TARIFA" → Despesas bancárias). Substitui o "tipo de débito e crédito" do sistema atual.
- **Cartão:** painel no mesmo formato, recebíveis × créditos da operadora (Inter Granito e Cielo), com totais **equivalentes,
  divergentes e sem par**.

### Orçado × realizado (decisão 207)
`Orcamento` (`EmpresaModel`): ano, mês, categoria e/ou centro de custo, valor orçado. Painel mensal com orçado, realizado (por competência),
diferença e percentual usado; ao passar de 100% (e, se configurado, de um percentual de alerta) gera aviso ao responsável.

## 3. Regras de negócio

- **Vencimento em dia não útil** (levantamento 18): o título que vence em sábado, domingo ou feriado (service de dia útil) pode ser
  pago no primeiro dia útil seguinte sem atraso; dias em atraso, juros, multa, bloqueio por atraso e estorno de comissão contam a
  partir desse dia. O vencimento gravado não muda.
- **Gerar títulos a partir de uma condição de pagamento:** valor dividido pelos percentuais; vencimento = emissão + dias.
- **Renegociação:** seleciona títulos em aberto do mesmo cliente, marca como Renegociado e gera novos títulos
  (origem Renegociação), ligados aos originais.
- **Cancelamento:** só sem baixas ativas; exige motivo e `financeiro.cancelar_titulo`.
- **Título em duplicidade** (dec. 484): título a pagar com o mesmo fornecedor, valor e vencimento de outro título em aberto gera
  aviso e pede confirmação, que fica registrada; a mesma linha digitável ou o mesmo Pix copia e cola em dois títulos ativos é recusado.
- **Crédito do grupo econômico** (decisão 125, `01_cadastro_pessoas.md`): cliente que pertence a um grupo é conferido também
  contra o limite global do grupo (títulos em aberto de todos os membros, em todas as empresas). Função única no service de crédito.
  O bloqueio automático por atraso de um membro bloqueia todo o grupo, e a quitação desbloqueia todos (decisão 147).
- **Crédito disponível do cliente (todas as empresas):** limite de `PessoaFinanceiro` − soma dos saldos de títulos a receber
  em aberto **em todas as empresas** − **pedidos aprovados ainda não faturados**, na parte a prazo (dec. 459). Esta é uma consulta entre empresas, feita num selector específico
  que soma todas as empresas (exceção controlada e explícita ao filtro por empresa).
- **Bloqueio automático por atraso:** rotina diária; se `bloqueia_por_atraso` e houver título a receber vencido há
  mais de `dias_para_bloqueio` dias em qualquer empresa, o status da pessoa vira BLOQUEADO
  com motivo automático. A mesma conferência é feita **na hora do pedido** (`04_vendas.md`). O parâmetro é por cliente.
- **Desbloqueio automático** (decisão 115): quando o bloqueio foi **automático por atraso** (o sistema marca a origem do bloqueio)
  e o cliente fica sem nenhum título vencido além do limite, em nenhuma empresa — por exemplo, na baixa instantânea de um Pix
  ou boleto —, o status volta sozinho para ATIVO, com registro no histórico. **Bloqueio feito manualmente nunca é desfeito
  pelo sistema**: só uma pessoa com permissão desbloqueia.
- **Juros e multa lançados à mão** na baixa de título vencido (dec. 406): a tela mostra os dias de atraso e não calcula valores. O boleto
  do Inter sai **sem juros e multa** (dec. 482: as empresas não cobram juros).

### Despesas e receitas recorrentes (decisão 119)
`LancamentoRecorrente` (`EmpresaModel`): tipo (pagar ou receber), pessoa, descrição, categoria, centro de custo, **valor base**,
periodicidade (mensal, bimestral, trimestral, semestral, anual), dia do vencimento, início, fim (opcional), conta e forma previstas, ativo.
- Exemplos: aluguel, folha, contador, internet, mensalidades de sistemas, seguros.
- O sistema gera os **títulos previstos** dos próximos meses (horizonte em `horizonte_recorrentes_meses`), que entram no fluxo de caixa previsto.
- **Os valores podem mudar:** cada título gerado pode ter o valor ajustado antes de ser pago (ex.: conta de energia), sem afetar os
  demais. Alterar o **valor base** vale para os títulos ainda não pagos a partir de uma data escolhida (reajuste), com histórico.
- Título previsto é identificado como tal até ser confirmado (valor conferido); a confirmação pode ser em lote, no início do mês.
- Encerrar ou pausar a recorrência cancela os títulos previstos futuros ainda não confirmados.
- Dia de vencimento que não existe no mês (31) usa o último dia; vencimento em fim de semana pode ser ajustado conforme parâmetro.

### Painel de cobrança (time interno)
Decisão 2026-11-15: **não haverá régua automática de avisos**; a cobrança é feita por um time interno, num painel próprio.
- **Fila de cobrança:** clientes com títulos vencidos, ordenados por prioridade (valor em atraso, dias de atraso, promessas vencidas).
  Mostra todas as empresas liberadas para o cobrador.
- **Ficha do cliente em cobrança:** títulos vencidos e a vencer por empresa, total devido, limite e status, contatos do setor
  financeiro (com WhatsApp), histórico de pagamentos e de contatos anteriores.
- **Registro de contato** (`ContatoCobranca`): data, cobrador, canal (telefone, WhatsApp, e-mail, visita), contato falado, resultado
  (sem contato, promessa de pagamento, contestação, renegociação, recusa), **data e valor prometidos**, observação, próxima ação e data.
- **Promessas de pagamento:** promessa vencida sem pagamento volta ao topo da fila.
- Distribuição da carteira de cobrança entre cobradores (por cliente, rota ou faixa de atraso).
- **Vendedor e representante** veem a fila e a ficha de cobrança só dos clientes da própria carteira e registram contatos (dec. 408).
- Atalhos: gerar segunda via de boleto ou Pix, abrir o WhatsApp do contato, iniciar renegociação, bloquear ou desbloquear o cliente.
- Indicadores: total vencido por faixa de atraso (1–15, 16–30, 31–60, 61–90, acima de 90 dias), valor recuperado por cobrador e por
  período, promessas cumpridas × quebradas.

## 4. Telas
- Contas a receber e Contas a pagar: listagem com filtros (pessoa, período, situação, categoria, conta),
  totais no rodapé, seleção múltipla para baixa em lote.
- Cadastro de título, com geração de parcelas pela condição de pagamento.
- Tela de baixa (individual e em lote) e de estorno.
- Contas financeiras com saldo atual (e de cada empresa, na conta compartilhada); **extrato por conta e período em tela e relatório**,
  com todas as empresas participantes na conta compartilhada (dec. 347).
- **Títulos rateados** (tarefa 10.0): as partes de cada empresa na tela do título e a baixa conjunta pela conta compartilhada.
- Transferência entre contas; conciliação (API do Inter).
- **Painel de cobrança**, cheques (custódia e agenda), caixa (abertura, movimentos, fechamento, conferência), créditos de clientes.
- Emissão de boleto e Pix a partir do título; acompanhamento das cobranças bancárias.
- **Fluxo de caixa:** realizado + previsto, por dia/semana/mês e **por categoria do plano financeiro** (o realizado por categoria,
  mês a mês, é a visão de caixa do resultado; o DRE continua por competência, `10_controladoria.md`); o previsto soma títulos, recorrentes, **pedidos aprovados não
  faturados** (pela condição de pagamento) e o **saldo a entregar de contratos e empenhos** de licitações ganhas (dec. 409), e mostra o
  limite de cheque especial das contas marcadas; por empresa e **consolidado** das empresas às quais o usuário tem acesso (`financeiro.ver_fluxo_consolidado`).
- Relatórios: títulos por vencimento, inadimplência por cliente e por faixa de atraso, cheques por situação, fechamentos de caixa.
  DRE e painéis: `10_controladoria.md`.

## 5. Integrações futuras
Outros bancos além do Inter (hoje só o Inter, dec. 400); arquivos CNAB só se algum banco exigir. (Pagamento em lote pelo Inter já está no escopo, decisão 204.)

## 6. Testes obrigatórios
- Parcelamento 100/3 gera 33,33 + 33,33 + 33,34.
- Baixa parcial muda situação para Parcial; baixas que completam o valor quitam o título.
- Baixa maior que o saldo é rejeitada.
- Estorno recalcula situação e saldo da conta; nada é apagado.
- Saldo da conta confere com a soma dos movimentos.
- Transferência gera débito e crédito do mesmo valor.
- Título cancelado com baixa ativa é rejeitado.
- Crédito disponível soma títulos de todas as empresas, inclusive as que o usuário não acessa (ele vê só o total).
- Fluxo consolidado soma apenas as empresas liberadas para o usuário.
- Fluxo de caixa realizado por categoria: a soma das categorias no mês é igual às entradas menos as saídas das contas; transferência
  entre contas próprias não entra.
- Bloqueio automático acontece só após os dias configurados.
- Usuário da empresa A não vê títulos da empresa B.
- Devolução gera crédito do cliente; o crédito abate primeiro o título da venda devolvida; uso acima do saldo é rejeitado.
- Crédito reservado num pedido não pode ser usado em outro; cancelar o pedido libera a reserva; faturar marca o uso.
- Devolver crédito em dinheiro sem `financeiro.devolver_credito` é recusado; com a permissão, gera título a pagar ao cliente.
- Troco = valor recebido − valor baixado; o caixa registra só o valor baixado.
- Cheque recebido não altera o saldo bancário até compensar; cheque devolvido reabre a dívida e conta para o bloqueio.
- Não é possível receber em dinheiro sem caixa aberto; fechamento calcula a diferença entre contado e esperado; caixa fechado não aceita movimentos.
- Aviso de pagamento do banco baixa o título uma única vez (mesmo que o aviso chegue repetido).
- Promessa de pagamento vencida volta ao topo da fila de cobrança; contato registrado aparece no histórico do cliente.
- Painel de cobrança mostra só as empresas liberadas para o cobrador.
- Baixa conciliada não pode ser estornada sem desfazer a conciliação; desfazer exige permissão e motivo.
- Bloqueio automático por atraso é desfeito sozinho quando os títulos vencidos são pagos; bloqueio manual não é desfeito pelo sistema.
- Recorrência mensal gera os títulos do horizonte; ajustar o valor de um título não muda os outros; mudar o valor base altera só os não pagos a partir da data; encerrar cancela os previstos futuros.
- Crédito de devolução da empresa A não pode ser usado na empresa B.
- Recebimento com cartão baixa o título, cria os recebíveis com taxa e data prevista e não altera o saldo bancário até o crédito cair.
- Ajuste no título muda o saldo e entra no DRE pela categoria; estorno volta o saldo.
- Encontro de contas baixa pelo menor total e gera título do saldo; entre pessoas diferentes exige a permissão especial; estorno desfaz tudo.
- Desdobrar e agrupar mantêm a soma; desfazer só sem baixa nos títulos novos.
- Empréstimo obtido credita a conta e gera títulos a pagar; principal fora do DRE, juros no DRE.
- Rateio 100 em 3 centros (33,33/33,33/33,34) soma o valor do título; regra com soma diferente de 100% é rejeitada.
- Centro de custo com filhos não recebe lançamento.
- Título ou lançamento sem centro de custo é rejeitado; o automático recebe o da categoria ou o padrão da empresa.
- Crédito gerado numa empresa e usado em outra: a que aceitou fica com título a receber da de origem e a de origem com título a pagar à
  que aceitou, no mesmo valor e na mesma transação; o saldo do crédito baixa uma vez só; se uma parte falhar, nada grava.
- Borderô não vai ao Inter sem aprovação; título com conta em carência fica fora.
- Regra de classificação do extrato sugere categoria e centro de custo; nada é lançado sem confirmação.
- Vendedor vê na cobrança só os clientes da própria carteira.
- Título a pagar com a mesma linha digitável ou o mesmo Pix de outro título ativo é recusado; mesmo fornecedor, valor e vencimento
  pede confirmação.
- Registrar débito pelo extrato cria o lançamento já conciliado; desfazer a conciliação exige permissão.
- Envio de pagamento em lote não baixa nada até o retorno do banco confirmar o pagamento.
- Recibo mostra valor por extenso igual ao valor da baixa.
- Linha digitável com dígito errado é rejeitada; valor ou vencimento diferentes do título geram aviso.
- Chave Pix CNPJ diferente do fornecedor bloqueia o envio; mesma raiz de CNPJ (filial) é aceita.
- Baixa em lote por forma e data lança o total na conta escolhida, com um movimento por título baixado.
- Título com forma Cartão não conta no crédito, na fila de cobrança nem no bloqueio por atraso do cliente.
- Categoria só pelos módulos não aparece no título manual; título manual de categoria com contrapartida fica nela (ex.: salários em
  Salários a pagar).
- Conta compartilhada (tarefa 10.0): empresa não participante não lança na conta; o extrato completo mostra os movimentos de todas as participantes
  a quem tem acesso a todas; quem não tem vê só os seus, com aviso.
- Rateio entre empresas (tarefa 10.0) cria um título por empresa (soma = total, centavos na empresa que lançou); a baixa conjunta na conta
  compartilhada gera um movimento por empresa, conciliado com a linha única do extrato; título não é baixado em conta em que a
  empresa não participa.
- Forma de pagamento inativa numa empresa não aparece no pedido nem na baixa dela; a conta sugerida é a da empresa do título.
- Título que vence num sábado e é pago na segunda-feira útil não tem atraso, juros nem bloqueio; pago na terça, tem 1 dia de atraso
  contado da segunda.
- Pix dinâmico de dois títulos, pago, baixa os dois; gerar de novo cancela o anterior no banco; pagamento a mais vira crédito do
  cliente; o mesmo aviso do banco nunca baixa duas vezes.

## 7. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: previsão de saldo negativo (dec. 206), calendário de dias de pagamento (dec. 487), CNAB, OFX e DDA.
