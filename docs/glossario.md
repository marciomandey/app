# Glossário

| Termo | Significado no sistema |
| --- | --- |
| Acerto da viagem | Fechamento do retorno do caminhão: resultado de cada entrega, dinheiro recebido, adiantamento e despesas da viagem |
| Acurácia do estoque | Itens contados com a contagem final dentro da tolerância ÷ itens contados, por inventário e por período (dec. 503) |
| Adiantamento de viagem | Valor entregue ao motorista (ou ao terceirizado de frete variável) na saída, acertado no retorno |
| Alçada | Limite do perfil: nível de desconto (Vendedor ou Gerente), aprovação de compras e liberação de crédito |
| App | Nome do sistema (antes chamado de ERP, dec. 573), escrito com maiúscula; "app Django" é cada módulo de `apps/`. Os nomes técnicos também usam `app`: repositório, pasta `~/projetos/app` e pilhas `app-homolog` e `app-prod` |
| Aprovador de liberações | Usuário marcado no cadastro para liberar ações de outros usuários, desde que tenha a permissão da ação (dec. 353) |
| Assinatura digital | Assinatura de PDF com certificado ICP-Brasil (e-CNPJ da empresa ou e-CPF da pessoa), com validade jurídica plena; o original fica preservado (dec. 524) |
| Assumir tarefa | Membro da equipe pega para si uma tarefa da fila da equipe e vira o responsável |
| Atesto | Assinatura do órgão público na nota, confirmando o recebimento; libera o pagamento do governo |
| Balancete | Saldos de todas as contas do plano de contas num período; base do DRE e do balanço |
| Base do televendas | Clientes sem dono de carteira; qualquer operador do televendas atende |
| Bonificação | Mercadoria dada sem cobrança ao cliente (sai em nota de bonificação); a recebida do fornecedor entra com custo zero |
| Borderô | Lote de títulos a pagar aprovado no App antes de ser enviado ao Inter (dec. 404) |
| Canal de venda | Como a venda foi feita (carga inicial: Presencial, Televendas, Rota Externa, WhatsApp); cadastro único, com as categorias em que pode ser escolhido (dec. 496) |
| Canhoto | Comprovante de entrega assinado; no sistema, a foto da nota assinada |
| Carga / romaneio | Pedidos de uma empresa reunidos para um caminhão e rota, montados antes de faturar |
| Carteira | Clientes de um vendedor ou representante; só ele (e o televendas) vende para eles; vence por falta de venda |
| Categoria de venda | O micro negócio da venda (carga inicial: Pessoa Física B2C, Pessoa Jurídica B2B, Governo); cadastro único, com as empresas em que pode ser usada (dec. 494, 496) |
| Ciclo de compra | Intervalo médio entre as compras do cliente; prevê a próxima compra |
| CIF / FOB | Frete por conta de quem vende (CIF) ou de quem compra (FOB) |
| COD ITEM | Código do item no catálogo do governo da Bahia (`00.00.00.00000000-0`) |
| Compra para | No cadastro fiscal do cliente e no pedido: revenda ou uso e consumo; diz se o cliente é consumidor final na nota e qual regra tributária vale (dec. 537) |
| Conta compartilhada | Conta corrente ou caixa usada por mais de uma empresa (empresas participantes); cada empresa lança os seus movimentos, sem acerto entre elas; o extrato mostra todas |
| Conta redutora | Conta com saldo contrário ao do seu grupo (ex.: depreciação acumulada, deduções da receita); o nome começa com (-) |
| Corte | Item ou quantidade que falta na aprovação ou na separação; vira pedido de saldo ("SALDO PEDIDO N"), com as mesmas formas de pagamento na mesma proporção, ou o pedido aguarda estoque |
| Crédito do cliente | Valor a favor do cliente numa empresa (pagamento antecipado de pedido cancelado ou cortado, devolução, pagamento a maior); usado em novo pedido, para abater títulos ou devolvido em dinheiro com permissão |
| Cubagem | Volume em m³ da embalagem, somado no pedido e na carga |
| Custo do dia | Custo médio na data do movimento; gravado em cada venda e usado em margem, comissão e DRE |
| Demonstrativo de custo | Tela que mostra, movimento a movimento, como o custo médio foi calculado |
| Dia útil | Segunda a sexta, sem feriado nacional, da Bahia ou da cidade da empresa |
| Dispensa / PCE | Compra do governo da Bahia sem licitação completa (processo de compra eletrônica no Comprasnet.BA) |
| Documento gerencial | Documento sem valor fiscal que todo pedido faturado recebe; a NF-e ou NFC-e é um documento a mais, gerado a partir dele (dec. 511) |
| Embalagem e fator | Forma de comprar e vender (CX, FD); o fator diz quantas unidades mínimas ela contém |
| Empresa ativa / padrão | Empresa em que o usuário está trabalhando / em que ele entra ao fazer login |
| Empresa ligada | Outra empresa do mesmo dono; vendas, empréstimos e reembolsos entre elas têm contas próprias, eliminadas no consolidado |
| Encaminhar | Passar a tarefa para outro usuário ou equipe, com motivo; os comentários e o histórico continuam |
| Encontro de contas | Compensação entre títulos a receber e a pagar, com título do saldo |
| Equipe | Grupo de usuários (ex.: Financeiro, Expedição) que recebe tarefas; não é grupo de empresas |
| Espelho da nota | Prévia da nota fiscal no pedido, antes de faturar: CFOP, CSOSN, impostos, mensagens e pendências (dec. 542) |
| Faturar carga | Faturar de uma vez todos os pedidos conferidos de uma carga (com NF-e em lote a partir da etapa 5) |
| FEFO | O lote que vence primeiro sai primeiro |
| Frete fechado / variável | Terceirizado com valor combinado e final / com adiantamento e valor fechado no retorno |
| Grupo de faturamento | Regra de períodos de compra e vencimentos usada na fatura agrupada do cliente (dec. 359) |
| Grupo econômico | Clientes (qualquer CNPJ) com limite de crédito global, além do limite de cada um |
| Grupo pai / filho | Classificação do produto em dois níveis, com margem, comissão e lucro desejado em cascata |
| Grupo tributário | Tributação de um conjunto de produtos: os NCMs (com CEST, quando houver) que fazem parte dele e as regras de cada natureza de operação por destino e tipo de cliente (dec. 529) |
| Hub de integração | Serviço pago que liga o App aos marketplaces e ao site (pedidos, estoque, preço, nota, etiqueta, repasses) por uma API só |
| Implantação | Importação dos dados do sistema atual por planilhas Excel e virada da empresa para o App (`13_implantacao.md`) |
| Inventário de abertura | Contagem geral na véspera da virada; dá o saldo inicial do estoque, pelo custo importado |
| Janela de recebimento | Dias e horários em que o cliente recebe, agendamento e restrição de veículo |
| Kardex | Ficha de estoque do produto: cada movimento com o documento, entrada, saída, saldo e custo, e o painel da origem documental (dec. 550) |
| Lançamento contábil | Registro em partidas dobradas (débitos = créditos) gerado por uma operação; não se apaga, estorna-se |
| Liberação | Autorização dada por outro usuário para uma operação bloqueada; vale só para ela e expira em 10 minutos (dec. 427) |
| Lucro bruto | Receita líquida menos o custo das mercadorias vendidas; a margem bruta é o lucro bruto em % da receita líquida |
| Lucro desejado | Percentual **sobre o custo** para sugerir o preço (custo × (1 + %)) |
| Mapa de Cotação | Painel de custos para licitações; CUSTO T é o preço da cotação |
| Marcador | Etiqueta com cor do pedido, só para filtrar e para subir na fila de separação; trocada em qualquer situação, mesmo com o pedido finalizado, e fora do DRE (dec. 190, 495, 512) |
| Margem | Percentual **sobre o preço** de venda; a margem mínima bloqueia a venda abaixo dela |
| Margem de contribuição | Preço líquido menos custo, Simples, comissão, taxa da forma de pagamento e bonificação, dividido pelo preço líquido; é a que bloqueia o pedido (dec. 458) |
| Marketplace | Plataforma de venda de terceiros (Mercado Livre, Shopee, Amazon); canal de venda da etapa 7 |
| Markup | Lucro dividido pelo custo (o "lucro desejado" é um markup); a margem é sobre a venda (dec. 382) |
| Matriz fiscal | Exportação dos grupos tributários, NCMs e regras para o contador revisar, com o "de acordo" registrado; também serve de carga inicial (dec. 530) |
| Módulo ligado | Módulo habilitado para uma empresa; desligado, some do menu |
| Natureza de operação | O que o pedido faz: se movimenta estoque, se gera financeiro e se permite documento fiscal, com o CFOP do tipo de operação; a venda sempre movimenta estoque e financeiro (dec. 525) |
| Nível de desconto | Vendedor ou Gerente, no perfil; define qual limite de desconto da cascata vale para o usuário (dec. 389) |
| Notas a emitir | Fila dos pedidos faturados que ainda precisam de nota: A combinar ou com a nota rejeitada (dec. 514) |
| OTIF | Entrega no prazo e completa (indicador de logística) |
| Painel 360 | Ficha completa do cliente: vendas, financeiro, ciclo, mix e relacionamento (no levantamento 15, "Visão 360") |
| Painel fiscal do mês | Tela com tudo o que falta no fiscal do mês e os prazos, terminando no pacote do contador (dec. 542) |
| Parada | Uma entrega dentro do romaneio |
| Partidas dobradas | Cada operação lança o mesmo valor a débito e a crédito em contas do plano de contas |
| Pendente Financeiro (PF) | Pedido de cliente bloqueado dentro da carga; trava faturamento e fechamento |
| Pix dinâmico | Pix gerado pela API do Inter com valor e validade, para títulos, pedido ou caixa; pago, baixa sozinho (dec. 509) |
| Plano de contas | Contas de ativo, passivo, patrimônio líquido, receita, despesa e resultado (`docs/dados/plano_de_contas.csv`); o plano financeiro (categorias) aponta para elas |
| Plano financeiro | Categorias do fluxo de caixa usadas nos títulos (modelo do dono, `docs/dados/plano_financeiro.csv`) |
| Ponto de pedido | Quantidade em que o produto precisa ser recomprado |
| Positivação | Cliente que comprou no período (conta uma vez) |
| Processo (workflow) | Sequência de etapas com responsável e prazo; concluir uma etapa abre a tarefa da próxima |
| Pronto para nota | Produto ou cliente com o cadastro fiscal completo para emitir nota; o que falta aparece no relatório Pendências fiscais (dec. 499) |
| Rateio entre empresas | Divisão de uma despesa ou receita entre empresas no próprio lançamento: um título para cada empresa, pela sua parte |
| Razão | Extrato de uma conta contábil no período, lançamento a lançamento, com saldo (tela e relatório) |
| Reentrega | Entrega não feita (cliente ausente) que volta para uma nova carga, sem nova nota |
| Regra de contabilização | Diz, para cada evento (venda, baixa, entrada...), em que contas lançar a débito e a crédito |
| Saldo de implantação | Conta de contrapartida dos saldos de abertura do App; zera com o balanço de abertura do contador |
| Saldo futuro | Saldo em estoque − reservado − em pedidos de venda + comprado a chegar; base do painel de sugestão de compra (dec. 502) |
| Score de pontualidade | Nota de 0 a 100 pelo histórico de pagamento do cliente; só informativa |
| SKU | Código do produto em letras e números (opcional, único); aceito nos lançamentos junto com o código e o código de barras |
| Sócio em comum | Dois clientes com o mesmo sócio na Receita (mesmo CNPJ de sócio, ou mesmo nome e mesmos dígitos visíveis do CPF); gera aviso no cadastro e na liberação de crédito (dec. 507) |
| Status comercial / financeiro | Lead, Prospectado, Ativo, Inativo (automático) / Ativo, Bloqueado, Inativo (crédito) |
| Substituto da carteira | Vendedor que atende a carteira de outro em férias ou afastamento, no período definido; a comissão é dividida (dec. 476) |
| Temperatura de compra | Quente, morno ou frio, conforme o tempo sem comprar comparado com o ciclo do cliente (dec. 418) |
| Tipo de nota | Fiscal, Gerencial ou A combinar; na etapa 1 toda venda é Gerencial |
| Trava de movimentação | Data limite por empresa: nada é lançado ou alterado nela ou antes dela |
| Tributos aproximados | Valor aproximado dos tributos informado nas vendas a consumidor final, pela tabela do IBPT por NCM (Lei 12.741/2012, dec. 530) |
| Venda direta | Tela rápida de balcão, faturada na hora com NFC-e, sem aprovação nem reserva (etapa 5) |
| Venda gerencial | Venda faturada sem nota fiscal (baixa estoque e gera títulos) |
| Venda perdida | Item cortado sem pedido de saldo ou cancelado por falta de estoque; registrado para o relatório e a sugestão de compra (dec. 486) |
| Viagem | Saída de um caminhão com romaneios de uma ou mais empresas |
