# Especificação — Comercial e Vendas (app `vendas`)

**App Django:** `vendas` · **Etapas:** 1 (orçamento e pedido); 3 (fatura agrupada); 4 (separação e devoluções); 5 (balcão com NFC-e); 7 (CRM e políticas comerciais)

Distribuidoras atacadistas com foco em **venda B2B**: do orçamento ao faturamento, com televendas, representantes,
políticas comerciais, bloqueios e devoluções. Movimentos por empresa (`EmpresaModel`); tabelas de preço compartilhadas
(`CompartilhadoModel`). Ao faturar, a venda gera sempre o **documento gerencial**, os títulos a receber (financeiro) e a baixa de
estoque; o **documento fiscal** (NF-e ou NFC-e) é um documento a mais, gerado a partir do faturado (dec. 511). Separação, romaneio e entrega: `08_logistica.md`. Comissões: `09_comissoes.md`.

## 0. Implantação por etapas (dec. 243, 272, 273, 274)
- **Etapa 1 — orçamento e pedido completo, com faturamento gerencial** (tarefas 1.33 a 1.38): orçamento, pedido com carteira,
  bloqueios e fila de liberações, reserva, corte e Aguardando estoque, como descrito nesta especificação. Nesta etapa ainda não há
  separação nem carga: o pedido **aprovado é faturado direto**, com tipo de nota **Gerencial** (baixa o estoque com o custo do dia,
  grava custo e margem, gera os títulos **de cada forma de pagamento** e imprime o pedido). O pedido aceita **várias formas de
  pagamento** (dec. 286); o financeiro baixa cada título e lança na conta corrente ou no caixa. O frete entra na margem do pedido
  inteiro pelo custo informado (dec. 570); o frete estimado pela rota, para o pedido sem custo informado, entra na etapa 4.
- **Balcão até a etapa 5** (dec. 272): as vendas de balcão são lançadas como pedido e faturadas como gerencial, com recebimento
  à vista no caixa. A **venda direta** (tela rápida de balcão, faturada na hora) entra na **etapa 5**, já com NFC-e (seção 5, dec. 274).
- **Etapa 2:** o botão "Gerar pedido de venda" das licitações cria um pedido em Rascunho, que segue o fluxo da etapa 1.
- **Etapa 3:** grupo de faturamento e fatura agrupada (dec. 359).
- **Etapa 4:** separação, conferência, carga e app do motorista entram entre Aprovado e Faturado; devoluções e comissões.
- **Etapa 5:** nota fiscal (faturar carga emite as NF-e em lote) e venda direta de balcão com NFC-e.
- **Etapa 7:** CRM, Painel 360, promoções, regras de tabela e campanhas de bonificação.

## 1. Preços e políticas comerciais

### TabelaPreco (`CompartilhadoModel`)
| Model | Campos | Regras |
| --- | --- | --- |
| TabelaPreco | nome, ativo, vigencia_inicio, vigencia_fim (opcional), **formas_pagamento** (M2M), **perfis_permitidos** (M2M) | Fora da vigência não é sugerida. Decisão 173: com formas preenchidas, a tabela só vale quando o pedido usa uma delas (ex.: tabela Pix); com perfis preenchidos, só usuários desses perfis a escolhem. Vazio = sem restrição. Trocar a forma de pagamento recalcula os preços |
| TabelaPrecoItem | tabela, produto, **embalagem**, preco (Decimal 15,2), desconto_maximo_percentual | Único por (tabela, produto, embalagem) |

**Preço sugerido no item**, para a embalagem escolhida: tabela de preço do cliente (se tiver o item) → valor da embalagem
na empresa (`ProdutoEmbalagemPreco`) → valor de venda da unidade na empresa × fator → sem preço = produto bloqueado para venda.
Sobre esse preço entram, nesta ordem (dec. 457 e 474): **desconto por quantidade** da embalagem ou **promoção vigente**, o que der o
**menor preço** (não somam); **desconto manual** dentro do limite do usuário (sobre item em promoção, só com liberação); conferência
da **margem mínima** (o item em promoção não passa por ela); e, se não passar, **pedido de liberação**.
Em pedido ligado a contrato ou ata, vale o preço do contrato (`12_licitacoes.md`).

### Desconto por quantidade (no cadastro do produto, aba Embalagens)
`FaixaQuantidade` (`02_produtos.md`): por embalagem, a partir de X embalagens, Y% de desconto. Aplicado automaticamente no item
conforme a quantidade; aparece identificado e **não consome o limite de desconto** do vendedor (é política comercial cadastrada).

### Promoções por período — `Promocao` (`EmpresaModel`)
nome, vigência (início e fim, com hora), alcance (produtos e embalagens, grupo filho, grupo pai ou marca), preço promocional ou
percentual de desconto, limite por cliente ou total (opcional), restrição por segmento, rota ou tabela (opcional), ativo.
- Aplicada sozinha dentro da vigência; fora dela, some. O item mostra o preço normal e o promocional.
- Vale sempre o **menor preço** entre o da promoção e o que o cliente já teria. Vale em **todas as vendas** (pedido, balcão, site e
  marketplaces, dec. 392).
- Desconto manual sobre item em promoção **só com liberação** (dec. 474). O item em promoção não passa pelo bloqueio de margem: a
  promoção cadastrada já foi aprovada, e o cadastro dela **avisa** quando o preço promocional fica abaixo da margem mínima.
- **Lote perto do vencimento:** o sistema lista lotes a vencer dentro de N dias (`dias_lote_perto_vencimento`) e sugere uma promoção
  **vinculada ao lote**, com o desconto padrão (`desconto_lote_perto_vencimento`); quem tem permissão confirma. A venda nessa promoção baixa aquele lote.

### Tabela de preço por região ou canal (decisão 112)
Além da tabela ligada ao cliente, regras automáticas escolhem a tabela — `RegraTabelaPreco` (`CompartilhadoModel`):
critério (**rota**, **cidade**, **segmento** ou **canal de venda**), valor do critério, tabela de preço, empresa (opcional:
vazio = todas), prioridade, vigência, ativo.
- Ordem de escolha da tabela no pedido: **tabela do cadastro do cliente** (se houver) → primeira regra que se aplica, pela
  prioridade → sem tabela (vale o preço do produto na empresa).
- O pedido mostra qual tabela foi usada e por quê. Trocar a tabela manualmente exige permissão e fica registrado.

### Pedido mínimo
Valor mínimo do pedido, definido na **rota**, na **condição de pagamento** e no parâmetro `pedido_minimo_geral` da empresa; vale o **maior** entre os
que se aplicam. Pedido abaixo do mínimo recebe o bloqueio **Pedido mínimo** e vai para aprovação (`vendas.liberar_pedido_minimo`).
Pedidos de saldo, bonificações e pedidos de contrato público não entram na regra.

### Formação de preço e reajuste em massa
- **Formação de preço:** simula o preço de venda a partir do custo (médio, último ou informado), impostos estimados,
  despesas e margem desejada; mostra a margem resultante e compara com a margem mínima. Grava no produto por empresa.
- **Simulador** (dec. 390): custo médio + alíquota efetiva do Simples do mês (`AliquotaSimplesMensal`, `07_fiscal.md`) + frete + comissão + taxa da forma de
  pagamento + margem alvo = preço sugerido (preço = custo ÷ (1 − soma dos percentuais sobre a venda)); aplicar no produto e
  **replicar para outras empresas** escolhidas.
- **Reajuste em massa:** aplica percentual ou novo markup a um conjunto de produtos (por grupo pai, grupo filho, marca ou
  fornecedor), por empresa, com **pré-visualização** antes de confirmar e histórico de quem reajustou, quando e quanto.
  Pode ser agendado para uma data de vigência.

### Desconto máximo por nível (dec. 389)
- Cada item tem dois limites, buscados na cascata produto → grupo filho → grupo pai, com os valores da empresa quando houver (`02_produtos.md`, dec. 477): **desconto máximo do
  vendedor** e **do gerente**. O nível do usuário (Vendedor ou Gerente) vem dos perfis (`Perfil.nivel_desconto`; vale o maior).
- Desconto do item, ou o geral rateado, acima do limite do nível do usuário não é aplicado direto: vira **pedido de liberação**
  (`11_configuracoes.md`, seção 5) para um aprovador de nível Gerente cujo limite cubra o desconto; acima do limite do gerente, só
  quem tem `vendas.liberar_desconto`. Usuário sem nível só dá desconto com liberação.
- Se o item da tabela de preço do cliente tiver desconto máximo, ele também limita (vale o menor).
- Desconto por quantidade, promoção e campanha não consomem o limite (são política cadastrada).
- Toda liberação fica registrada (quem pediu, quem liberou, percentual, motivo).

### Margem mínima
- **Margem de contribuição do item** (dec. 458) = (preço líquido − custo médio do momento − Simples pela alíquota efetiva da empresa
  − comissão − taxa das formas de pagamento do pedido, proporcional ao valor − custo dos itens bonificados do pedido, rateado pelo valor)
  ÷ preço líquido; o frete não entra na margem do item, só na do documento inteiro (dec. 570, abaixo). É sobre a venda (dec. 382);
  nos relatórios, o lucro ÷ custo aparece como **markup**. O **preço líquido** já desconta o **desconto geral do
  pedido, rateado entre os itens pelo valor** (centavos no item de maior valor); a comissão usa a mesma base.
- **Margem do documento inteiro** (orçamento e pedido, dec. 192, 570) = (soma das margens de contribuição dos itens, em valor
  + frete cobrado − Simples sobre o frete cobrado − custo do frete) ÷ (valor líquido dos itens + frete cobrado). O frete entra só
  aqui, não na margem de cada item, e a comissão não incide sobre ele. Sem frete cobrado (`cobrar_frete` = não), entra só o custo.
  Sem custo do frete informado, num pedido CIF, vale o **frete estimado** pela rota, a partir da etapa 4 (decisões 233 e 242, nos
  bloqueios do pedido, abaixo); até lá, sem custo informado, o custo do frete fica zero.
- **Alíquota do Simples do mês** (dec. 532): a margem usa a alíquota do mês (`AliquotaSimplesMensal`); sem a do mês, a do último
  mês informado, como **provisória** (`07_fiscal.md`). Orçamento e pedido ainda não aprovado recalculam a margem com a alíquota
  vigente ao salvar e ao aprovar (abaixo da mínima, liberação); pedido aprovado não volta para liberação; o faturamento grava a
  margem com o custo e a alíquota do momento, a alíquota usada e a marca de provisória; pedido faturado não se recalcula, e a
  comissão prevista também não muda (`09_comissoes.md`). O resultado do mês usa o DAS real (`10_controladoria.md`).
- **Item com substituição tributária** (a partir da etapa 5, dec. 539): o Simples da margem usa a alíquota do mês sem a parte do
  ICMS, porque a receita com ST já paga não tem ICMS no DAS (`07_fiscal.md`).
- Margem mínima buscada **em cascata: produto → grupo filho → grupo pai** (`02_produtos.md`). Sem valor em nenhum, não bloqueia.
- Item abaixo da margem mínima: o pedido vai para **liberação** (`vendas.liberar_margem`), com motivo registrado. O item em promoção
  não passa por esta conferência (dec. 474).
- Custo e margem são exibidos só para o usuário que tem as opções **"vê custo"** e **"vê margem"** marcadas no próprio cadastro
  (parametrização no nível do usuário, `docs/arquitetura.md`).

### Bonificações
- Item marcado como **bonificado**: sai sem cobrança, baixa o estoque, não gera título nem comissão, e vai em nota fiscal
  de bonificação. Pode ser um pedido só de bonificação ou itens bonificados num pedido de venda.
- Exige a permissão `vendas.bonificar`; acima do percentual do pedido em `limite_bonificacao_percentual`, exige aprovação.
- Relatório de bonificações por cliente, vendedor, produto e período, com o custo bonificado.
- **Bonificação automática por campanha** (decisão 113) — `CampanhaBonificacao` (`EmpresaModel`): nome, vigência, produto e
  embalagem comprados, quantidade mínima, produto e embalagem bonificados, quantidade bonificada, **acumula** (a cada 10 ganha 1,
  a cada 20 ganha 2…) ou não, limite por pedido e por cliente, restrição por segmento, rota ou tabela (opcional), ativo.
  - Aplicada sozinha quando o pedido atinge a quantidade: o sistema inclui o item bonificado, identificado com o nome da campanha.
  - Não precisa da permissão `vendas.bonificar` nem conta para o limite de bonificação manual, porque é política cadastrada.
  - Segue as mesmas regras do item bonificado: baixa estoque, nota de bonificação, sem título e sem comissão.
  - Se a quantidade do item comprado diminuir abaixo do mínimo, o bônus é retirado. Sem estoque do bônus, o pedido avisa e segue sem ele.
  - Relatório do custo de cada campanha e das vendas que ela gerou.

### Metas de vendas
`MetaVenda`: empresa, vendedor ou representante (ou meta geral), período (mês), valor da meta (e, opcionalmente, por grupo de
produtos ou por margem). Acompanhamento: realizado × meta, percentual atingido, projeção do mês e ranking.

## 2. Documentos (`EmpresaModel`)

### Orçamento e Pedido (mesmo model `DocumentoVenda`, com `tipo`)
| Campo | Tipo | Regra |
| --- | --- | --- |
| tipo | Orçamento / Pedido | orçamento pode ser convertido em pedido |
| numero | sequencial por empresa e tipo | automático |
| cliente | FK Pessoa (papel Cliente) | obrigatório; status financeiro ATIVO |
| vendedor | FK Pessoa (Vendedor ou Representante) | **quem fez a venda**; preenchido com o usuário logado quando ligado a um vendedor. Quem tem `vendas.lancar_para_outro_vendedor` (ex.: o vendedor interno que lança os pedidos dos representantes, dec. 296) escolhe o vendedor do pedido; carteira e comissão são as dele, e `criado_por` guarda quem lançou. Vendedor e representante só vendem para clientes da **própria carteira**; o televendas vende para qualquer cliente (seção 3) |
| representante_carteira | FK Pessoa | copiado do cadastro do cliente no momento do pedido (dono da carteira) |
| categoria_venda | FK `CategoriaVenda`: a **categoria**, que é o **micro negócio** — cadastro único para todas as empresas: nome, **empresas em que pode ser usada** (marcadas no cadastro; empresa nova não entra sozinha), ativo; carga inicial: Pessoa Física B2C, Pessoa Jurídica B2B, Governo | **1ª escolha** do cabeçalho, obrigatória para aprovar (dec. 189, 494, 496); só aparecem as categorias liberadas para a empresa do pedido; na tela, vem com a do último pedido do cliente; nos **fluxos automáticos** vem sempre do parâmetro do fluxo (pedido gerado de licitação: `fluxo_licitacao_categoria`; venda direta no balcão: `fluxo_balcao_categoria`) e, no marketplace, do cadastro da plataforma (dec. 498); base do DRE e dos relatórios por categoria |
| canal_venda | FK `CanalVenda`: o **canal da venda** — cadastro único: nome, **categorias em que pode ser escolhido**, presença do comprador na nota (dec. 538), ativo; carga inicial: Presencial, Televendas, Rota Externa, WhatsApp | **2ª escolha**, obrigatória para aprovar (dec. 494, 496); só aparecem os canais liberados para a categoria escolhida; na tela, vem com o do último pedido do cliente, se valer para a categoria; nos fluxos automáticos, do parâmetro do fluxo (`fluxo_licitacao_canal`, `fluxo_balcao_canal`) ou da plataforma (dec. 498); escolhido antes dos itens, porque a regra de tabela por canal usa ele; base do DRE (dentro de cada categoria) e do painel por canal |
| conta_receita | FK CategoriaFinanceira (contas de receita de vendas do plano financeiro) | **operação da venda** (dec. 328): sugerida pelo parâmetro da empresa (`categoria_financeira_venda`; no pedido gerado de licitação, `categoria_financeira_licitacao`, dec. 342), pode ser trocada; os títulos da venda usam essa conta, e vendas, margem e rentabilidade podem ser vistas por ela |
| marcador | FK `MarcadorPedido` (cadastro: nome, cor, **sobe na fila de separação** (sim ou não), ativo; carga inicial: Urgente, que sobe na fila, VIP e Separação especial) | dec. 190 e 512 (unificado com o antigo status 2); opcional; não muda a situação nem valores; serve para **filtrar pedidos** na listagem e na expedição, sozinho ou com os outros filtros; pode ser trocado em **qualquer situação, inclusive com o pedido faturado ou finalizado** (dec. 495), por quem pode alterar pedidos, sem passar pela trava de movimentação; a troca fica no histórico do pedido; **não entra no DRE** |
| natureza | FK `NaturezaOperacao` (`07_fiscal.md`) | padrão Venda (etapa 5, dec. 525); diz se o pedido movimenta estoque, gera financeiro e permite documento fiscal; natureza sem estoque não reserva nem mostra o semáforo; sem financeiro, não pede formas de pagamento nem passa pelo crédito; só a natureza de venda entra nas vendas, na comissão e na margem; a lista oferece só as naturezas liberadas para os perfis do usuário (dec. 531) e com regra tributária para todos os itens já lançados, e o item sem regra para a natureza escolhida avisa na hora, sugere outra natureza ou separar o item em outro pedido e abre pendência para o fiscal (dec. 529); natureza sem documento fiscal não passa por essa conferência |
| entrega_so_com_pagamento | booleano | decisão 225; sugerido pelo cliente; o motorista só entrega com o pagamento |
| anexos | arquivos (PDF e imagens, até 10 MB) | decisão 191; aceite do cliente, comprovantes; privados, mesmas regras dos anexos da pessoa |
| data_emissao, validade (orçamento), data_entrega_prevista | datas | |
| endereco_entrega | FK Endereco do cliente | padrão: principal; escolhido entre os endereços do cliente ou incluído na hora pelo botão "Novo endereço", que grava no cadastro do cliente (dec. 568) |
| contato | FK Contato do cliente | opcional |
| compra_para | Revenda / Uso e consumo | dec. 537; vem do cadastro fiscal do cliente e pode ser trocado no pedido; não contribuinte é sempre Uso e consumo |
| numero_pedido_cliente | texto (até 15) | opcional (dec. 538); número do pedido de compra do cliente, exigido por redes e grandes compradores; sai no documento gerencial e na nota fiscal |
| rota | FK Rota | sugerida pelo cadastro do cliente |
| tipo_entrega | Frota própria, Transportadora, Terceirizado, Cliente retira | define o caminho na expedição (`08_logistica.md`) |
| pedido_origem | FK DocumentoVenda | preenchido nos **pedidos de saldo** gerados por corte |
| copia_de | FK DocumentoVenda | preenchido no pedido criado por **Cancelar e copiar** (abaixo) |
| tabela_preco | FK | sugerida pelo cadastro do cliente |
| pagamentos | uma ou mais linhas de `PagamentoDocumento` (abaixo) | **várias formas de pagamento no mesmo pedido** (dec. 286) |
| tipo_nota | Fiscal / Gerencial / A combinar | sugerido pelo cadastro do cliente; diz se o documento fiscal sai junto com o faturamento (Fiscal), não sai (Gerencial) ou fica para decidir depois (A combinar), dec. 511 |
| desconto_geral, frete, outras_despesas | Decimal | `frete` é o valor cobrado do cliente (dec. 567) |
| cobrar_frete | booleano | dec. 567; sim: o frete cobrado soma no total e sai no orçamento, no pedido e, a partir da etapa 5, na nota; não: frete zero |
| custo_frete | Decimal(15,2) | dec. 567; custo do frete para a empresa (transportadora, terceirizado ou frota); **interno**: nunca sai no PDF, no e-mail, no WhatsApp, na impressão nem na API para o cliente |
| credito_utilizado | Decimal(15,2) | crédito do cliente usado como pagamento, reservado na confirmação (`03_financeiro.md`, dec. 289) |
| totais (produtos, descontos, bonificado, total, peso, **volume em m³**, margem) | Decimal | calculados no `services.py` |
| aliquota_simples, aliquota_simples_provisoria | Decimal e booleano | alíquota efetiva do Simples usada na margem (`AliquotaSimplesMensal`, `07_fiscal.md`), gravada no faturamento; provisória quando foi a do último mês informado (dec. 532) |
| situacao | Rascunho, Aguardando aprovação, Aprovado, **Aguardando estoque**, Em separação, Faturado, Cancelado (pedido); Aberto, Convertido, Perdido, Vencido (orçamento) | transições controladas |
| bloqueios | lista: Crédito, Cliente bloqueado, Desconto, Margem, Bonificação, Pedido mínimo | cada bloqueio tem a sua liberação, por quem tem a permissão |
| observacao, observacao_interna | texto | a interna não sai na impressão |
| endereco_cobranca | FK Endereco do cliente | opcional; padrão: principal; sai no boleto e na nota |
| modalidade_frete | CIF (por conta do emitente) / FOB (por conta do destinatário) | só para transportadora e terceirizado (padrão CIF); nas outras formas de entrega, a nota usa a modalidade da forma (dec. 538) |
| motivo_perda | FK MotivoPerda + observação | **obrigatório ao marcar o orçamento como Perdido** (preço, prazo, concorrente, sem estoque, desistiu, outros — lista cadastrada) |

**Dados de venda ao governo** (opcional, aba própria): órgão, número do processo, modalidade (Dispensa, Pregão, outras),
número da dispensa/licitação, número da nota de empenho, data do empenho, valor empenhado, unidade gestora, **frete** e **outras
despesas** da venda (valor e descrição, ex.: taxas, garantia), lançados pelo usuário para o cálculo da margem e da comissão de
licitação (dec. 483).
Saldo do empenho = valor empenhado − pedidos faturados vinculados ao mesmo empenho.
O pedido pode ser ligado a um **contrato, ata ou empenho** do módulo de licitações (`12_licitacoes.md`): nesse caso os dados acima
vêm do contrato, o preço é o contratado e o pedido consome o saldo do contrato.

**Itens avulsos no orçamento** (decisão 188): o orçamento aceita linhas sem produto cadastrado (descrição, unidade, quantidade,
valor). Não reservam estoque nem calculam margem. Para **converter em pedido**, cada item avulso precisa ser trocado por um produto
cadastrado (ou removido); a tela oferece buscar o produto ou abrir o cadastro.

### Digitação rápida (dec. 362, 450 a 452)
- Ao escolher o cliente aparece o **lembrete de venda** do cadastro (dec. 362), e o pedido já vem com tabela, condição de pagamento,
  vendedor da carteira, tipo de entrega e endereço do **último pedido** dele (dec. 451).
- Item por código, EAN ou parte do nome + quantidade + Enter; **bipar o EAN da caixa** lança a embalagem com o fator dela (dec. 452).
- **Repetir o último pedido**, **sugerir os itens atrasados no ciclo** do cliente (dec. 419, 423) e **colar uma lista** de código e
  quantidade (do WhatsApp ou do Excel), com a lista do que não foi reconhecido.
- Orçamento e pedido enviados por e-mail ou WhatsApp com um clique (dec. 447).

### Copiar pedido (dec. 526)
- Ação **Copiar** em qualquer pedido, inclusive faturado ou cancelado: cria um pedido novo em Rascunho, na empresa ativa, com o mesmo
  cliente ou outro escolhido na hora, os itens, quantidades e embalagens, condição e formas de pagamento, categoria, canal, marcador,
  natureza, endereço de entrega e observações. Não copia número, datas, situação, reservas, documentos, títulos, anexos, liberações
  nem histórico.
- **Preços:** os da tabela vigente para o cliente; a opção "manter os preços do pedido original" passa pelas mesmas conferências de
  margem mínima, desconto máximo e crédito, com liberação quando preciso.
- Produto inativo, sem preço ou que não pode ser vendido na empresa fica de fora, com a lista do que não entrou; produto sem estoque
  entra com o semáforo, como na digitação.
- O pedido novo registra no histórico "copiado do pedido N". Quem copia precisa poder incluir pedido; o vendedor só copia para clientes
  da própria carteira (regra de carteira).

### PagamentoDocumento — formas de pagamento do orçamento e do pedido (dec. 286)
| Campo | Tipo | Regra |
| --- | --- | --- |
| documento | FK DocumentoVenda | obrigatório |
| forma_pagamento | FK FormaPagamento | só formas ativas e, se o cliente restringe, só as autorizadas (dec. 128) |
| condicao_pagamento | FK CondicaoPagamento | parcelas e prazos desta forma (ex.: boleto 30/60) |
| valor | Decimal(15,2) | > 0 |
| antecipado | booleano | pagamento antes da entrega (ex.: Pix antecipado); usado no cliente bloqueado (dec. 169) |

- A primeira linha vem do cadastro do cliente (forma e condição sugeridas) com o valor total; o usuário divide entre as formas
  (ex.: R$ 300,00 em dinheiro + R$ 700,00 em boleto 30/60).
- **Soma das linhas = total do pedido − crédito utilizado**; com diferença, o pedido não é aprovado nem faturado.
- **Crédito:** só as formas que concedem prazo ao cliente (`FormaPagamento.concede_credito`: boleto, duplicata, cheque pré-datado)
  entram no bloqueio de crédito; dinheiro, Pix e cartão não consomem o limite.
- **Faturamento:** cada linha gera os **seus títulos a receber**, pela condição dela, com a forma e a **conta prevista** (a conta
  sugerida da forma na empresa, `FormaPagamentoEmpresa`). O financeiro faz a **baixa** de cada título, e a baixa lança o valor na conta corrente ou no caixa (`03_financeiro.md`).
- Linha **antecipada** gera o título **ao confirmar o pedido** (antes de faturar; o faturamento não gera outro); o pedido de cliente
  bloqueado segue sozinho quando esse título é baixado (dec. 169).
- Converter orçamento em pedido copia as formas. A impressão do pedido mostra as formas, as parcelas e os vencimentos.
- No orçamento e no pedido, as formas ficam na aba Pagamento; a condição não é campo do cabeçalho (dec. 566).
- **Pix do pedido** (dec. 509): o botão "Gerar Pix" funciona em qualquer situação, até o pedido estar todo pago. Usa a linha Pix do
  pedido; sem ela, o usuário informa o valor (padrão: o que falta pagar) e a linha de onde ele sai, e o sistema cria a linha Pix
  (registrado no histórico). A linha vira antecipada e gera o título na hora (regras de antecipado, dec. 288 e 289); o Pix é o desse
  título (Pix dinâmico, `03_financeiro.md`). A impressão do pedido traz o QR Code, o Pix copia e cola, o valor e a validade.
- **Corte com pedido de saldo** (dec. 287): o pedido original e o de saldo ficam com **as mesmas formas, na mesma proporção** do
  pedido inicial, inclusive o crédito utilizado (ex.: 30% em dinheiro e 70% em boleto 30/60 nos dois). A diferença de centavos do
  arredondamento fica na última linha.
- **Antecipado e corte** (dec. 288): o que já foi recebido acima do novo valor da linha antecipada do pedido original vira **crédito
  do cliente reservado para o pedido de saldo** e entra nele como crédito utilizado. O que ainda não foi recebido é tirado do título
  antecipado (ajuste automático, registrado no histórico do título); o pedido de saldo gera o seu título antecipado quando passar
  de novo pelas validações.
- **Antecipado e cancelamento** (dec. 289): cancelar pedido **não faturado** com pagamento antecipado já recebido transforma o valor
  recebido em **crédito do cliente** (`03_financeiro.md`); a parte ainda não recebida é cancelada. Cancelar o pedido de saldo libera
  o crédito reservado para ele.

### DocumentoVendaItem
documento, produto, descricao (copiada, editável), **embalagem**, quantidade (na embalagem), quantidade em unidades (calculada),
preco (da embalagem), desconto_percentual/valor, bonificado (bool), total (calculado),
lote (quando o produto controla; sugerido por FEFO), **custo_unitario_na_venda** e margem (gravados no faturamento).
- Só entram produtos **ativos na empresa e com valor de venda** (`02_produtos.md`), em embalagens marcadas para venda.
- A quantidade é validada contra o estoque **disponível** (físico − reservado), convertido para a embalagem.
- **Semáforo de estoque** em cada linha: **verde** = o disponível atende e continua acima do estoque mínimo; **amarelo** = atende,
  mas o saldo fica no mínimo ou abaixo; **vermelho** = não atende a quantidade pedida.
- **Forma de pagamento:** se o cliente restringe as formas (decisão 128), só as autorizadas aparecem; outra forma é rejeitada.
- Quantidade fracionada rejeitada se a unidade não aceita fração.
- Excluir item de pedido já aprovado exige `vendas.excluir_item_aprovado` e fica na auditoria de ações sensíveis.

### DevolucaoVenda (devolução e troca de clientes)
numero, cliente, pedido/nota de origem, motivo (avaria, erro de pedido, validade, desistência, outros), itens (produto, lote,
quantidade, valor), destino do estoque (volta ao estoque, avaria/descarte), situação (Rascunho, Aprovada, **Em conferência** — retorno conferido no depósito, dec. 230 —, Concluída, Cancelada).
- Parte sempre de uma venda faturada; total ou parcial; não devolve mais do que foi vendido menos o já devolvido.
- **Prazo e produto** (dec. 257): só até **7 dias** da entrega (parâmetro `prazo_devolucao_dias`) e só de produtos com
  `aceita_devolucao`. Fora disso, a devolução exige `vendas.devolucao_fora_regra`, com motivo (`LogAcaoSensivel`).
- Ao concluir (`transaction.atomic()`): entrada no estoque pelo **custo da venda original** (ou em local de avaria) →
  nota fiscal de devolução (`07_fiscal.md`) → **crédito para o cliente** (`CreditoCliente`), abatendo antes o título da venda
  se estiver em aberto → estorno proporcional da comissão.
- **Troca** = devolução (gera crédito) + novo pedido pago com o crédito.
- Exige aprovação de quem tem `vendas.aprovar_devolucao`. Relatório por motivo, produto, cliente e vendedor.

## 3. Televendas e relacionamento (CRM simples)

### Histórico do cliente na tela do pedido
Painel lateral ao escolher o cliente, no orçamento e no pedido (dec. 566): últimas compras (data, valor, vendedor), **produtos mais comprados** e o que costuma
comprar e não está neste pedido, **últimas 3 compras de cada item ao incluí-lo** (data, quantidade, embalagem, preço e forma de pagamento — decisão 187), títulos em aberto e vencidos, limite e crédito
disponível, créditos de devolução, datas especiais, dias desde a última compra, observações do cadastro.
Botão "repetir último pedido".

### Agenda de contatos
- **Lista do dia:** clientes a contatar hoje, montada por dia de visita, rota, tempo sem comprar (`dias_sem_compra_agenda_televendas`) e retornos agendados.
  Cada operador vê a sua lista; o gestor vê todas.
- **Registro de contato** (`ContatoComercial`): cliente, data e hora, operador, canal (telefone, WhatsApp, e-mail, visita),
  resultado (fez pedido, sem interesse agora, não atendeu, retornar), motivo de não compra, observação, **data do próximo contato**. Na visita registrada pelo app, também **latitude e longitude** do
  aparelho (dec. 501).
- Do contato, abre-se orçamento ou pedido com um clique. Indicadores: contatos por operador, taxa de conversão, clientes sem
  compra há mais de `dias_sem_compra_agenda_televendas` dias, clientes novos e reativados.

### Painel 360 do cliente (decisão 132)
Tela própria, aberta do cadastro, da listagem, da agenda e do pedido. Só leitura, com atalhos.
- **Cabeçalho:** nome, CNPJ, status comercial, status financeiro, dono da carteira, grupo econômico.
- **Indicadores (12 meses):** vendas em R$, ticket médio, vendas em kg (peso dos itens), quantidade de pedidos.
- **Gráfico:** vendas mês a mês, ano atual × ano anterior.
- **Ciclo:** ciclo médio de compra, última compra, previsão da próxima (regras abaixo).
- **Atalhos:** títulos em atraso (total), limite e crédito disponível (do cliente e do grupo), orçamentos em aberto, pedidos
  recentes, arquivos do cadastro.
- **Interações:** registrar anotação, tarefa ou contato; linha do tempo.
- Mostra os dados da **empresa ativa**; o usuário pode somar as outras empresas **liberadas para ele** (nunca as demais).
  Margem e custo só para quem tem as opções `ve_margem` e `ve_custo`. Vendedor e representante só abrem clientes da própria carteira.
- **Ampliação** (levantamento 15, dec. 418 a 426): curva ABC do cliente e posição no ranking; **temperatura** de compra (quente até 1
  ciclo sem comprar, morno até 2, frio acima; fatores em `fator_ciclo_quente` e `fator_ciclo_morno`); gráfico alternando valor, pedidos, peso e margem; financeiro com em
  atraso, a vencer, limite usado, crédito disponível, crédito do cliente, dias do título vencido mais antigo e **prazo médio real de
  pagamento**; vendas ao cliente **por vendedor e por fabricante**; **top 50 produtos** (última data, quantidade, último preço, % do mix
  da marca) e **oportunidades** (o que clientes do mesmo segmento compram e ele não, e o que ele parou de comprar); vendedores da
  carteira, contatos, orçamentos, pedidos e títulos, com ações rápidas (novo orçamento, novo pedido, segunda via de boleto, registrar
  contato); para órgãos públicos, licitações ganhas, empenhos e entregas pendentes; devoluções, preço praticado × tabela e canal.
- Indicadores calculados de madrugada e ao faturar (dec. 455), para abrir na hora. Antes da etapa 7, a versão resumida (últimas
  compras, títulos e crédito disponível em todas as empresas) é o painel do cliente na tela do pedido.

### Ciclo de compra e previsão de recompra (decisão 133)
- **Ciclo médio do cliente** = média dos intervalos entre as últimas compras faturadas (quantidade de compras consideradas é
  parâmetro, **padrão 6**; mínimo de 3 compras para calcular). **Previsão** = última compra + ciclo médio.
- O mesmo cálculo é feito **por produto e cliente**, para sugerir o que repor ("costuma comprar a cada 20 dias; está há 31").
- **Cliente atrasado no ciclo:** passou da previsão mais a tolerância (percentual do ciclo, parâmetro, **padrão 20%**). Entra na lista do dia da agenda
  e gera aviso ao dono da carteira (ou ao televendas) na central de notificações, uma vez por atraso.
- Calculado na rotina diária, com as vendas de todas as empresas (como a carteira); o histórico não é recalculado.
- Também **por grupo de produto** (dec. 419): mostra em que grupo o cliente está atrasado para comprar.
- **Queda de compras** (dec. 425): média mensal dos últimos 3 meses 30% ou mais abaixo da média dos 12 meses anteriores
  (`percentual_queda_compras_aviso`) gera aviso ao dono da carteira, uma vez por mês.
- Relatório: clientes atrasados no ciclo e produtos com recompra prevista, por vendedor.

### Tarefas, anotações e linha do tempo (decisão 134)
- **Tarefa:** é a tarefa do módulo de tarefas (`14_tarefas.md`, etapa 2), vinculada ao cliente; aparece na
  linha do tempo e no Painel 360. Tarefa vencida avisa o responsável.
- **Anotação** (`AnotacaoCliente`): cliente, texto livre, autor, data. Não é apagada; pode ser corrigida, com histórico.
- **Linha do tempo:** ordem cronológica de contatos, tarefas, anotações e eventos automáticos (orçamento, pedido, faturamento,
  devolução, bloqueio e liberação, mudança de status comercial, mudança de carteira), com filtro **Equipe × Automáticas**.
- Como o cliente e a carteira são os mesmos em todas as empresas, tarefas e anotações são cadastros compartilhados; os eventos
  de movimentos mostram só os das empresas liberadas para o usuário.

### Voz para texto (decisão 135)
Botão de microfone nos campos de anotação, tarefa e registro de contato: o usuário dita e o texto aparece no campo para revisar
antes de salvar. Usa o **reconhecimento de voz do próprio navegador** (Chrome ou Edge), sem custo e sem biblioteca nova.
O áudio é processado pelo serviço do navegador (Google) e não fica guardado no App. Em navegador sem o recurso, o botão não aparece.

### Cobertura da carteira no dia (decisão 136)
Painel do gestor, por vendedor, representante e operador: clientes **planejados para hoje** (lista do dia), **atendidos**
(com contato registrado ou pedido no dia), **não atendidos** e percentual de cobertura; pedidos e valor do dia. Atualiza sozinho. Visitas registradas pelo app mostram a hora e a distância até o endereço do cliente
(dec. 501).
Cada vendedor vê só a sua linha; quem tem `vendas.gerir_carteiras` vê todas.

### Aniversariantes do dia (decisão 145)
Lista do dia (e dos próximos dias) com os contatos aniversariantes e as datas especiais dos clientes, para o dono da carteira ou o
televendas, com o **botão de WhatsApp** e um texto pronto, editável. Sem envio automático. Marcar "felicitado" entra na linha do tempo.

### Funil de negócios (decisão 137)
Não haverá funil em etapas: o **orçamento** (Aberto, Convertido, Perdido, Vencido), com motivo de perda, cumpre esse papel.

### Orçamentos parados (decisão 194)
Orçamento Aberto há mais de **7 dias** (`orcamento_parado_dias`) sem conversão nem contato registrado gera aviso ao vendedor na central de
pendências e entra na lista do dia. Relatório de orçamentos parados por vendedor.

### Tarefas por setor (decisão 195)
Atendido pelo módulo de tarefas (`14_tarefas.md`): os setores são **equipes** (Comercial, Logística,
Administrativo, Financeiro), o cliente é vínculo opcional, e os gestores veem as tarefas das equipes no painel de tarefas.

### Metas diárias de execução (decisão 196)
`MetaExecucao`: vendedor ou operador, contatos por dia, positivações por dia, vigência. O painel de cobertura mostra realizado × meta
do dia; no horário do aviso (`horario_aviso_metas_diarias`), quem estiver abaixo gera aviso ao gestor na central de notificações.

### Fatura agrupada e grupo de faturamento (decisões 193, 359 e 407) — etapa 3
Para clientes que pagam por período (ex.: órgãos, redes e contratos mensais).
- **Grupo de faturamento** — `GrupoFaturamento` (`CompartilhadoModel`): nome, tabela de preço (opcional) e, por empresa e forma de
  pagamento, os **períodos de compra** com o vencimento de cada um (dia inicial e final; vencimento em dia fixo ou em dias depois do
  fechamento; ou semanal). Ex.: compras de 1 a 15 vencem no dia 30; de 16 ao fim do mês, no dia 15 do mês seguinte. Botão **testar
  vencimento**, que simula uma data de compra.
- No cliente: **grupo de faturamento** (vazio = não fatura agrupado) e se a fatura **junta matriz e filiais** dele (mesma raiz de
  CNPJ, dec. 407).
- Pedidos desse cliente são faturados normalmente (nota e estoque), mas os títulos nascem como **"em fatura aberta"**, sem boleto,
  e já consomem o crédito.
- **Painel de faturamento:** lista as faturas abertas por cliente; o usuário confere, ajusta vencimento e gera a **Fatura** — um título único
  com boleto ou Pix, ligado aos títulos de origem, e o **relatório da fatura** (cada venda, nota, data e itens) em PDF para o cliente conferir.
- **Consulta de faturas** com reverter: cancela a fatura sem baixa, devolve os títulos de origem para "em fatura aberta" e permite refaturar.
  Fatura com baixa não é revertida.
- Comissão por recebimento considera o pagamento da fatura, rateado entre as vendas de origem (etapa 4, com as comissões).

### Carteira de clientes e quem pode vender (decisão 2026-11-15)
- **Vendedor e representante só podem vender para clientes da própria carteira.** Tentar abrir orçamento ou pedido para
  cliente de outra carteira, ou sem carteira, é bloqueado. A carteira é a mesma em todas as empresas.
- **O televendas pode vender para qualquer cliente da base.** Se o cliente tiver vendedor ou representante ativo na carteira,
  a comissão é dividida (`09_comissoes.md`).
- **A carteira vence:** cliente há mais de **N dias sem venda** (`dias_sem_venda_carteira_vencer`) sai da carteira do vendedor ou representante e
  passa para a **base do televendas** (fica sem dono de carteira). Rotina diária; a mudança fica no histórico do cliente,
  com o motivo "carteira vencida por falta de venda".
- Aviso na central de notificações para o dono da carteira, N dias antes (`dias_aviso_carteira_vencer`), com a lista dos clientes prestes a sair.
- Cliente da base do televendas pode voltar para uma carteira só por atribuição manual de quem tem `vendas.gerir_carteiras`.
- **Os N dias contam qualquer venda faturada para o cliente**, feita por qualquer vendedor, em qualquer empresa.
- **Cliente novo:** nasce na base do televendas. Exceção: se o cadastro for feito por um usuário ligado a um **vendedor ou
  representante**, o cliente já entra na carteira de quem cadastrou.
- Comissões de pedidos já faturados continuam com o antigo dono depois que a carteira vence.
- O operador de televendas é um vendedor marcado como **televendas** no cadastro (`Pessoa.eh_televendas`).
- **Substituto da carteira** (dec. 476) — `SubstitutoCarteira`: titular, substituto, início, fim e motivo (férias, afastamento),
  definido por quem tem `vendas.gerir_carteiras`. No período, o substituto vê e vende para os clientes do titular, e a comissão é
  dividida como na venda do televendas (`09_comissoes.md`). A carteira continua do titular.

## 4. Fluxo e regras

1. **Orçamento** → impressão/envio em PDF → **Converter em pedido** (copia tudo; orçamento fica Convertido).
2. **Pedido** → ao confirmar, o sistema avalia os bloqueios:
   - cliente com status BLOQUEADO ou INATIVO → bloqueio de cliente;
   - **atraso conferido na hora** (decisão 114): se o cliente tem "bloqueia por atraso" marcado no cadastro e, neste momento,
     existe título vencido há mais dias que o limite dele, em qualquer empresa, o pedido é bloqueado e o cliente passa a
     BLOQUEADO — sem esperar a rotina diária. O parâmetro continua **por cliente**;
   - total a prazo (formas que concedem crédito) > crédito disponível (somando todas as empresas) → bloqueio de crédito (`vendas.liberar_credito`).
     **Pedido ligado a empenho** (aba Governo ou módulo de licitações) não tem bloqueio de crédito: o valor fica limitado ao saldo do
     empenho (dec. 298);
   - cliente com CNPJ não ATIVO na Receita e forma a prazo → bloqueio de cadastro (`vendas.liberar_credito`, dec. 485);
   - desconto acima do limite do nível do usuário ou do máximo da tabela → bloqueio de desconto;
   - item abaixo da margem mínima → bloqueio de margem (`vendas.liberar_margem`);
   - **margem do pedido inteiro** abaixo da margem mínima do pedido (`margem_minima_pedido_percentual`, decisão 192) → bloqueio de margem do pedido.
     A margem do pedido inteiro inclui o frete (dec. 570, em **Margem mínima**); sem custo do frete informado, num pedido CIF, usa o
     **frete estimado** (decisão 233), a partir da etapa 4: custo médio de entrega por kg da rota nos últimos 90 dias × peso do pedido.
     Rota sem histórico usa a **média geral da empresa** (decisão 242). O vendedor vê essa margem na tela, se tiver `ve_margem`;
   - bonificação acima do limite → bloqueio de bonificação;
   - total abaixo do pedido mínimo → bloqueio de pedido mínimo.
   Sem bloqueios, o pedido é **Aprovado**; com bloqueios, fica **Aguardando aprovação** até todos serem liberados.
   Pedido parado por **cliente bloqueado** (manual, por atraso ou pelo grupo econômico) aparece como **Pendente Financeiro (PF)**
   na expedição: pode ser colocado numa carga em montagem, mas não é separado nem faturado, e a carga não fecha com ele (decisão 142).
3. **Aprovado → reserva o estoque** (FEFO para produtos com validade) e segue para a separação (`08_logistica.md`).
   **Falta de produto** (na aprovação ou na separação) tem dois caminhos, escolhidos em cada caso por quem tem `vendas.decidir_corte`:
   - **Corte com pedido de saldo:** o pedido segue só com o que há; os itens (ou quantidades) cortados vão para um **novo pedido**,
     com os mesmos dados e a observação **"SALDO PEDIDO {número do original}"**, ligado ao original. O pedido de saldo nasce em
     Aguardando estoque e passa de novo pelas validações quando for atendido.
   - **Aguardar completo:** o pedido inteiro fica na situação exclusiva **Aguardando estoque** ("não faturado por falta de produto"),
     com a lista do que falta, e volta para a fila quando o estoque chegar.
   Não há painel exclusivo: os pedidos em Aguardando estoque são vistos pelo **filtro de situação** na listagem de pedidos
   e entram no cálculo da sugestão de compra.
   **Venda perdida** (dec. 486) — `VendaPerdida` (`EmpresaModel`): data, pedido, cliente, produto, embalagem, quantidade, valor e
   motivo (Corte sem saldo, Aguardando estoque cancelado). Nasce quando o corte não gera pedido de saldo ou quando o item em
   Aguardando estoque é cancelado; relatório por produto, cliente e período; entra na sugestão de compra (`06_compras.md`).
   **Pedido parado** (dec. 488): pedido aprovado e não faturado há mais de `dias_pedido_aprovado_sem_faturar` dias gera aviso ao
   vendedor e ao gestor, uma vez por dia; a reserva sem saída tem o aviso dela (`05_estoque.md`).
4. **Faturar** (tudo dentro de `transaction.atomic()`):
   - gera os títulos a receber **por forma de pagamento**, cada forma pela sua condição (origem Venda), já descontado o crédito utilizado;
   - baixa a reserva e gera a saída de estoque em unidades (kits baixam os componentes);
   - grava o custo médio do momento e a margem em cada item;
   - gera o **documento gerencial** do pedido, sempre (dec. 511);
   - se tipo de nota = Fiscal, gera em seguida o **documento fiscal** (nota no módulo fiscal; itens bonificados em nota de bonificação);
   - situação vira Faturado e o service publica o evento `pedido_faturado` (arquitetura 2.8). Não há faturamento parcial do mesmo
     pedido: o que falta vira pedido de saldo ou o pedido aguarda completo.
   - **Pedidos de romaneio são faturados pela carga** (decisão 141): a carga é montada com os pedidos e faturada inteira
     (`08_logistica.md`). Transportadora, retirada e balcão continuam faturando pedido a pedido.
5. **Cancelar pedido aprovado:** libera as reservas. **Cancelar pedido faturado** (`vendas.cancelar_pedido_faturado`): exige estornar
   títulos sem baixa, estornar estoque e cancelar a nota. Com título já baixado, **primeiro estorna-se a baixa** (dec. 290;
   `financeiro.estornar_baixa`, com motivo; baixa conciliada exige desfazer a conciliação) e só depois o pedido é cancelado. A partir
   da etapa 4, mercadoria entregue e devolvida pelo cliente segue a devolução. Para o **ajuste**, a opção **Cancelar e copiar** cancela
   o pedido e cria outro em Rascunho com os mesmos itens e formas (`copia_de`), que passa de novo por todas as validações.
6. Orçamento vencido muda de situação automaticamente (rotina diária).

### Documento gerencial e documento fiscal (dec. 511)
- **Todo pedido faturado tem o documento gerencial** (`DocumentoGerencial`, `EmpresaModel`): número próprio por empresa
  (`SequenciaDocumento`), data, pedido, itens e valores do faturamento, **dados do cliente e do endereço de entrega como estavam no
  faturamento** (cópia, como na nota fiscal: mudar o cadastro depois não muda o documento) e situação (Emitido, Cancelado). É o
  faturamento que gera os títulos, a saída de estoque com o custo do dia, a comissão e a contabilização, com ou sem documento fiscal. A impressão traz
  "Documento sem valor fiscal".
- **Documento fiscal** (NF-e; na venda direta do balcão, NFC-e): gerado a partir do pedido faturado, com os **mesmos itens,
  quantidades e valores** do documento gerencial, uma nota por pedido (dec. 478). Sai junto com o faturamento quando o tipo de nota é
  Fiscal; nos demais, pela ação **Gerar documento fiscal** no pedido faturado ou em lote (seleção na lista), com `fiscal.emitir_nota`.
  Na carga, as notas saem no faturamento da carga, antes da saída do caminhão (dec. 255).
- Nota cancelada não cancela o documento gerencial: o pedido fica sem documento fiscal e pode gerar outro. Cancelar o pedido
  faturado continua exigindo cancelar antes a nota (item 5).
- Lista de pedidos com o filtro "com documento fiscal / sem documento fiscal"; o pedido mostra os dois documentos; os que ainda
  precisam de nota ficam na fila Notas a emitir (`07_fiscal.md`, dec. 514).
- O documento fiscal só existe a partir da etapa 5 (`07_fiscal.md`); até lá, todo pedido tem só o documento gerencial.
- A **natureza de operação** do pedido (etapa 5, dec. 525) diz se ele permite documento fiscal e com qual CFOP e finalidade; o
  documento gerencial sai em todo pedido faturado, de qualquer natureza.

## 5. Venda de balcão com NFC-e (decisão 118)
Entra na **etapa 5** (dec. 274). Até lá, as vendas de balcão são lançadas como pedido com faturamento gerencial (seção 0, dec. 272).
Há venda de balcão com cupom fiscal. Fluxo simplificado (venda direta):
- Tela rápida de venda: **com identificação** (cliente do cadastro, ou só CPF/CNPJ na nota) ou **sem identificação** (consumidor
  não identificado, dentro do limite legal de valor); itens por código de barras,
  embalagem e quantidade, desconto dentro do limite, forma de pagamento.
- Recebimento na hora, no **caixa aberto** do operador (dinheiro, Pix, cartão); no Pix, o caixa mostra o QR Code do Pix dinâmico e a venda se conclui sozinha quando o banco confirma
  (consulta a cada `segundos_consulta_pix_caixa` segundos, dec. 509); venda a prazo no balcão segue as regras de crédito do pedido normal.
- Ao concluir: gera o documento gerencial, baixa o estoque, registra o recebimento e emite a **NFC-e** (`07_fiscal.md`, dec. 511) — ou a **NF-e**, quando o cliente é contribuinte e compra para revenda (dec. 537) —, com
  impressão do cupom em
  **impressora térmica de 80 mm**.
- Venda sem identificação é sempre à vista, não gera comissão de carteira nem histórico de cliente, e não aceita crédito de devolução.
- Venda com CPF/CNPJ informado e sem cadastro sai com o documento na nota, mas não cria cliente; o operador pode cadastrar na hora se quiser.
- Cancelamento da venda no mesmo dia, com permissão, estornando estoque, caixa e cupom, dentro do prazo de cancelamento da NFC-e
  (`minutos_cancelamento_nfce`); depois dele, vira devolução (dec. 542).
- As regras de preço, promoção, bonificação e margem são as mesmas do pedido; a retirada é imediata (sem separação nem romaneio).

- **Categoria e canal** vêm sempre dos parâmetros do balcão (`fluxo_balcao_categoria`, `fluxo_balcao_canal`, dec. 498), para a
  venda não parar.
- **Troca de operador** (dec. 453): sem login compartilhado; cada operador entra com um **PIN curto** no terminal já aberto, e tudo fica
  registrado no nome dele.
- **Cliente avulso** (A01): cadastro básico de pessoa física (nome e CPF) no próprio balcão, para ligar a venda ao cliente; sem CPF,
  vale o "Consumidor não identificado".

## 6. Integração força de vendas e portal B2B (futuro, API preparada desde já)
- API (Django REST Framework) com autenticação por token, por vendedor ou por cliente: consulta de clientes da carteira,
  produtos, embalagens, preços, estoque disponível, títulos em aberto; envio de pedidos e orçamentos.
- **O pedido que chega pela API passa pelas mesmas regras e bloqueios** do pedido digitado (mesmo `services.py`).
- App do vendedor externo e portal de pedidos do cliente: fase futura; a API é construída junto com o módulo de vendas.
- **App de força de vendas sem sinal** (tarefa 11.2, dec. 501), como o app do motorista (arquitetura 3.5): no início do dia baixa o
  pacote do representante (clientes da carteira, catálogo, preço da tabela de cada cliente, limite, títulos em aberto e histórico); o
  pedido tirado sem sinal fica no aparelho e é enviado quando a internet volta, com chave única (não duplica). Ao receber, o App
  confere crédito, estoque e preço como no pedido digitado: o que mudou desde o pacote vira o bloqueio correspondente, e o
  representante vê a situação no app.
- **Registro de visita (check-in)** pelo app: hora e localização do aparelho num `ContatoComercial` de canal visita, com a distância
  até o endereço do cliente; aparece na cobertura da carteira junto às visitas planejadas.

## 7. Telas
- Listagens de orçamentos, pedidos e devoluções, com filtros (cliente, vendedor, representante, rota, categoria, canal de venda, marcador, período, situação, empenho).
- Tela do documento: cabeçalho, itens com busca de produto e leitura de código de barras, embalagem, estoque disponível (e o das outras empresas liberadas para o usuário, dec. 508, a partir da tarefa 10.0),
  totais em tempo real (HTMX) num rodapé fixo, painel do cliente, abas Pagamento, Entrega e frete, Governo, **Margem**, Observações,
  Histórico. O orçamento usa a mesma tela e as mesmas abas (dec. 566).
- **Entrega e frete** (dec. 567, 568): endereço de entrega (os do cliente ou "Novo endereço"), tipo de entrega, rota, janela de
  recebimento, modalidade (CIF ou FOB, só para transportadora e terceirizado), **cobrar frete do cliente** (sim ou não) com o valor
  cobrado e o **custo do frete**, interno, com o aviso de que não sai para o cliente. O frete entra só na margem do documento
  inteiro (dec. 570, em **Margem mínima**).
- **Margem na tela** (dec. 569), para quem tem "vê margem": a margem **sem impostos** e **com impostos** (o Simples), em %, em cada
  item e no rodapé do orçamento e do pedido; a do rodapé é a do documento inteiro, com o frete (dec. 570).
- **Aba Margem** (dec. 532), para quem tem "vê margem" (o custo, só com "vê custo"): o detalhe da margem de contribuição de cada
  item e do pedido, parcela por parcela da conta de **Margem mínima** (acima), com o Simples pela alíquota do mês (e a marca de
  provisória), a **margem sem o Simples** e a **margem com o Simples**, em valor e em %, ao lado da margem mínima da cascata, e a
  linha do **frete** (cobrado, Simples sobre ele e custo), que só entra no total do documento (dec. 570). A margem mínima continua
  conferida na margem com o Simples (dec. 458).
- **Espelho da nota** (a partir da etapa 5, dec. 542), para quem tem `fiscal.emitir_nota`: antes de faturar, o CFOP, o CSOSN, os
  impostos e as mensagens de cada item e as pendências da conferência fiscal (`07_fiscal.md`).
- **Fila de aprovação** por tipo de bloqueio (crédito, desconto, margem, bonificação, devolução); no bloqueio de crédito, mostra os
  clientes com sócio em comum (dec. 507, `01_cadastro_pessoas.md`).
- **Painel de reservas** (`05_estoque.md`). Pedidos em Aguardando estoque: filtro na listagem de pedidos (sem painel próprio).
- Gestão de carteiras: clientes por vendedor ou representante, dias sem venda, prestes a vencer, base do televendas.
- Agenda de contatos do televendas; metas e acompanhamento.
- **Painel 360 do cliente**, tarefas e relatório de clientes atrasados no ciclo.
- Relatório de **orçamentos perdidos e vencidos**, por motivo, vendedor, cliente e período.
- Formação de preço e reajuste em massa.
- Impressão em PDF (orçamento e pedido) com logo da empresa; envio por e-mail. O orçamento enviado como proposta pode ser assinado
  com certificado digital (etapa 2, dec. 524, `11_configuracoes.md`).
- **Folha de separação** (etapas 1 a 3, até a separação pelo celular da etapa 4): itens ordenados pela **localização** do produto, com
  quantidade na embalagem e em unidades e o lote sugerido.
- **Botão de WhatsApp** (decisão 78): abre a conversa com o contato do cliente (os marcados com WhatsApp) já com um texto pronto —
  resumo do orçamento ou pedido, linha digitável do boleto ou código Pix copia e cola. O PDF é baixado para o usuário anexar na
  conversa. Sem envio automático nem API paga. O envio fica registrado no histórico do documento.
- **Importar pedido por planilha** (decisão 80): modelo em Excel (código, código de barras ou SKU, embalagem, quantidade); o sistema
  monta o pedido como rascunho, mostra as linhas com erro (produto não encontrado, inativo, sem preço) e aplica as regras normais.
- Promoções, faixas de quantidade e pedido mínimo (cadastro e consulta).
- Relatórios: vendas por período, cliente, produto, grupo, vendedor, representante, rota, categoria, canal de venda, segmento e operação (conta de
  receita, dec. 328); margem;
  bonificações; devoluções; saldo de empenhos; clientes sem compra; **entregas por rota e data** (pedidos faturados com peso, volume,
  valor e endereço, para organizar as entregas até a etapa 4).

## 8. Testes obrigatórios
- Totais: soma de itens, descontos, frete, bonificados e arredondamento corretos.
- Venda de 2 caixas (fator 12) reserva e baixa 24 unidades; preço da embalagem segue a ordem tabela → embalagem na empresa → unidade × fator.
- Produto inativo na empresa ou sem valor de venda não pode ser incluído.
- Quantidade acima do disponível é rejeitada (quando estoque negativo não é permitido).
- Cliente BLOQUEADO ou INATIVO gera bloqueio; pedido acima do crédito disponível gera bloqueio de crédito.
- Desconto acima do limite do nível do usuário gera bloqueio; aprovador com limite insuficiente não consegue liberar.
- Margem mínima: usa a cascata produto → grupo filho → grupo pai; item abaixo gera bloqueio; sem valor na cascata, não bloqueia.
- Pedido com dois bloqueios só é aprovado depois de os dois serem liberados; cada liberação registra quem e por quê.
- Aprovar reserva o estoque; cancelar libera; faturar baixa físico e reserva numa transação só.
- Item faturado guarda custo e margem do momento.
- Item bonificado não gera título nem comissão e sai em nota de bonificação.
- Devolução: volta ao estoque pelo custo original, gera crédito, abate antes o título em aberto, estorna comissão; acima do vendido é rejeitada.
- Pedido recebido pela API passa pelos mesmos bloqueios do pedido digitado.
- Representante não consegue abrir pedido para cliente fora da sua carteira; televendas consegue para qualquer cliente.
- Cliente sem venda há mais dias que o parâmetro perde a carteira na rotina diária; com venda dentro do prazo, mantém.
- Corte com saldo: novo pedido tem só os itens cortados, a observação "SALDO PEDIDO {número}" e o vínculo com o original; a soma dos dois é igual ao pedido inicial.
- Aguardar completo: pedido fica em Aguardando estoque, sem faturar nada, e não aparece na fila de separação.
- Usuário sem "vê margem" não recebe custo nem margem em nenhuma tela, relatório ou resposta da API.
- Faixa de quantidade aplica o desconto certo conforme a quantidade e não consome o limite de desconto.
- Promoção só vale dentro da vigência; aplica o menor preço; promoção de lote baixa o lote indicado.
- Pedido abaixo do mínimo (maior entre rota, condição e geral) gera bloqueio; pedido de saldo não entra na regra.
- Cliente cadastrado por usuário vendedor ou representante entra na carteira dele; cadastrado por outro usuário, fica na base do televendas.
- Importação de planilha cria rascunho, lista os erros por linha e não aprova nada sozinha.
- Todo pedido faturado tem documento gerencial; com tipo Fiscal, também a nota; "Gerar documento fiscal" depois cria a nota com os
  mesmos itens e valores; cancelar a nota mantém o documento gerencial e permite gerar outra (dec. 511).
- Reimpresso depois de o cliente mudar de endereço, o documento gerencial mostra o endereço do faturamento.
- Saldo do empenho diminui ao faturar e nunca fica negativo sem permissão.
- Tabela de preço: a do cliente prevalece; sem ela, vale a regra de maior prioridade que se aplica (rota, cidade, segmento ou canal).
- Campanha "compre 10 e ganhe 1": inclui o bônus ao atingir a quantidade, acumula quando configurada, respeita os limites e retira o bônus se a quantidade cair.
- Cliente com "bloqueia por atraso" e título vencido além do limite é bloqueado no momento do pedido, mesmo antes da rotina diária; cliente sem a opção marcada não é bloqueado por atraso.
- Venda de balcão exige caixa aberto, baixa o estoque e gera NFC-e; cancelamento estorna os três.
- Venda sem identificação só é aceita à vista e dentro do limite de valor; acima do limite exige identificar o consumidor.
- Orçamento não pode ser marcado como Perdido sem motivo.
- Semáforo: verde, amarelo e vermelho conforme disponível, quantidade pedida e estoque mínimo.
- Ciclo médio: com menos de 3 compras não calcula; previsão = última compra + ciclo; atraso gera um único aviso.
- Painel 360: totais de 12 meses, ticket médio e kg conferem; não mostra dados de empresa não liberada; margem só com `ve_margem`.
- Tarefa vencida aparece para o responsável; linha do tempo filtra equipe × automáticas.
- Cópia do pedido vai por e-mail aos contatos marcados quando o pedido é aprovado.
- Cobertura do dia: cliente com contato ou pedido no dia conta como atendido; vendedor vê só os seus números.
- Volume do pedido = soma de quantidade × volume da embalagem.
- Pedido Pendente Financeiro não reserva estoque nem entra em ordem de separação.
- Isolamento entre empresas.
- Orçamento com item avulso não converte em pedido até o item ser trocado por produto cadastrado.
- Pedido com margem total abaixo da mínima do pedido gera bloqueio, mesmo com todos os itens acima da mínima do item.
- Fatura agrupada: soma dos títulos de origem = valor da fatura; reverter devolve os títulos; fatura com baixa não reverte.
- Orçamento parado há mais de 7 dias gera um único aviso.
- Últimas 3 compras do item trazem só vendas faturadas do cliente, das empresas liberadas para o usuário.
- Tabela ligada à forma Pix não é aplicada a pedido a prazo; usuário fora dos perfis permitidos não escolhe a tabela.
- Etapa 1: pedido aprovado faturado direto baixa o estoque, grava custo e margem e gera os títulos numa transação; cancelar estorna tudo.
- Devolução depois de 7 dias da entrega, ou de produto que não aceita devolução, é rejeitada sem a permissão própria.
- Pedido com duas formas (dinheiro R$ 300 + boleto 30/60 R$ 700) gera 1 título em dinheiro e 2 de boleto, com as contas previstas de cada forma.
- Soma das formas diferente do total (menos o crédito utilizado) impede aprovar e faturar.
- Bloqueio de crédito considera só as formas que concedem crédito; Pix, dinheiro e cartão não consomem o limite.
- Forma não autorizada para o cliente (quando ele restringe) é rejeitada.
- Vendedor interno com `vendas.lancar_para_outro_vendedor` lança pedido em nome do representante: o vendedor do pedido é o
  representante (só clientes da carteira dele) e `criado_por` é o vendedor interno; sem a permissão, o vendedor é sempre o do usuário.
- Pedido ligado a empenho acima do crédito disponível não gera bloqueio de crédito; acima do saldo do empenho é bloqueado.
- Desconto geral de R$ 10,00 em itens de R$ 60,00 e R$ 40,00 vira R$ 6,00 e R$ 4,00; a margem do item usa o preço já com o desconto.
- Folha de separação sai na ordem da localização dos produtos.
- Pedido com a conta de receita "Vendas Racco Salvador" gera os títulos nessa conta; sem escolha, vale a conta do parâmetro da empresa.
- Corte com saldo: pedido de R$ 1.000,00 (30% dinheiro, 70% boleto) cortado em R$ 800,00 + R$ 200,00 fica com 240 + 560 e 60 + 140;
  centavos de arredondamento na última linha; a soma das formas de cada pedido bate com o total dele.
- Antecipado de R$ 300,00 já recebido e pedido cortado para 80%: título fica com R$ 300,00 pago, R$ 60,00 viram crédito reservado
  para o pedido de saldo; cancelar o pedido de saldo libera o crédito.
- Cancelar pedido não faturado com antecipado recebido gera crédito do cliente no valor recebido; antecipado não recebido é cancelado.
- Cancelar pedido faturado com título baixado é recusado até a baixa ser estornada.
- Cancelar e copiar: o pedido original fica Cancelado e o novo nasce em Rascunho com os mesmos itens e formas e `copia_de` preenchido.
- Título antecipado é gerado ao confirmar o pedido, e o faturamento não gera outro título para essa linha.

- Ordem do preço: menor preço entre faixa e promoção (sem somar), desconto manual e margem (dec. 457, 474); desconto manual sobre item
  em promoção vai para liberação; item em promoção não é bloqueado pela margem, e o cadastro da promoção avisa.
- Desconto acima do limite do nível do usuário vai para liberação; o gerente libera dentro do limite de gerente; acima dele, só com
  `vendas.liberar_desconto`.
- Margem de contribuição desconta Simples, comissão, taxa da forma e bonificação; abaixo da mínima, o pedido vai para liberação.
- Alíquota do mês informada depois: o pedido aberto recalcula a margem; o aprovado não volta para liberação; o faturado mantém a
  margem, a comissão prevista e a alíquota gravada, marcada como provisória quando foi a do último mês informado.
- Aba Margem só aparece com "vê margem", e o custo só com "vê custo"; a diferença entre a margem sem e com o Simples é o valor do
  Simples, e a margem com o Simples é a mesma da conferência da margem mínima.
- Frete na margem (dec. 570): com frete cobrado de R$ 25,00 e custo do frete de R$ 38,00, a margem de cada item e a comissão não
  mudam, e a margem do documento soma 25,00, menos o Simples sobre 25,00, menos 38,00, sobre o valor líquido dos itens mais 25,00;
  sem frete cobrado, entra só o custo; a partir da etapa 4, sem custo informado, o pedido CIF usa o frete estimado pela rota (sem
  histórico, a média da empresa), e o FOB, nenhum.
- Colar lista: código não reconhecido vai para a lista de erros e não vira item; bipar o EAN da caixa lança a embalagem.
- Grupo de faturamento: compra no dia 10 vence no dia 30; no dia 20, no dia 15 do mês seguinte.
- Corte sem pedido de saldo gera venda perdida com a quantidade e o valor cortados; cancelar item em Aguardando estoque também.
- Pedido aprovado além do prazo gera um único aviso por dia ao vendedor e ao gestor.
- Pedido não é aprovado sem categoria e canal; só aparecem a categoria liberada para a empresa e o canal liberado para a categoria;
  categoria e canal vêm do último pedido do cliente.
- Marcador trocado em pedido faturado ou finalizado não muda valores nem passa pela trava, e fica no histórico; o filtro por marcador
  funciona sozinho ou com os outros.
- Pedido gerado de licitação e venda direta no balcão usam sempre a categoria e o canal dos parâmetros do fluxo; o parâmetro só aceita
  categoria liberada para a empresa e canal liberado para a categoria.
- Substituto vende para a carteira do titular só dentro do período; fora dele, o bloqueio de carteira volta.
- App de força de vendas (etapa 11): o pedido reenviado depois de sem sinal entra uma vez só; se o preço, o crédito ou o estoque
  mudaram desde o pacote do dia, o pedido fica com o bloqueio correspondente.
- Gerar Pix num pedido sem linha Pix cria a linha antecipada com o valor informado, tirado da linha escolhida; a soma das linhas
  continua igual ao total; pago, o título é baixado e o pedido de cliente bloqueado segue (dec. 169).
- Copiar um pedido faturado cria um rascunho com os mesmos itens e o preço da tabela vigente; com "manter os preços", item abaixo da
  margem mínima vai para liberação; produto inativo fica de fora, na lista do que não entrou; o histórico guarda o pedido de origem.
- Pedido de natureza sem estoque não reserva nem baixa estoque; sem financeiro, não gera títulos nem consome crédito.
- Item cujo grupo tributário não tem regra para a natureza do pedido avisa ao ser lançado e sugere outra natureza ou separar o
  item; a lista de naturezas mostra só as que servem para todos os itens.

## 9. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: saldo flex do vendedor (dec. 504) e cashback para clientes (dec. 505).
