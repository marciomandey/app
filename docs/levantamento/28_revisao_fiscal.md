# Levantamento 28 — Revisão das regras fiscais: melhorias e usabilidade (2026-11-28)

Pedido do dono: nova avaliação de todas as regras fiscais, com melhorias, conferindo se o formato é o melhor para a usabilidade e a
facilidade de quem usa o sistema. Revisados `07_fiscal.md` e as partes fiscais de `01`, `02`, `04`, `05`, `06`, `08`, `12`, `15` e
`16`, o plano (etapa 5), os catálogos e as dúvidas; conferidas as regras em vigor em novembro de 2026 (fontes no fim).
Situação: **respondido** — 535 e 541 em 2026-11-28; as demais em 2026-11-29.

## Avaliação do formato
O formato está certo e é o que os bons ERPs usam: grupo tributário pelo NCM + CEST, com as regras por natureza, destino e tipo de
cliente, linhas "Todos" e a tela do resultado final; prontidão fiscal do cadastro desde a etapa 1; conferência antes de transmitir;
simulador; matriz fiscal para o contador; fila Notas a emitir; notas em lote pela carga; painel de rejeições. O vendedor não escolhe
imposto, o fiscal cuida de poucos grupos e o contador valida tudo numa planilha.

Para ficar mais fácil, as melhorias seguem três ideias:
1. **Nenhuma decisão fiscal para quem vende ou fatura:** o que a nota precisa sai do pedido, do cliente e dos cadastros (537 a 539).
2. **Um lugar só para as pendências e os prazos do mês** (542).
3. **Ver a nota antes de emitir** e ter o caminho certo depois de um erro (542).

Três pontos pedem decisão por lei ou por risco: os campos do Simples na nota a partir de 2027 (534), a venda sem nota (535) e o
MDF-e nas entregas dentro da Bahia (536).

## O que fica como está
- Grupo tributário por NCM + CEST e natureza, com vigência, mensagens, simulador, matriz, painel de rejeições, tributos aproximados e
  devolução com a tributação original (dec. 529, 530).
- Documento fiscal com os mesmos itens, quantidades e valores do documento gerencial (dec. 511).
- Prontidão fiscal do produto e do cliente e conferência antes de transmitir, com a IE na consulta da SEFAZ (dec. 471, 499).
- Conferência tributária da nota de compra (dec. 530) e DAE da antecipação parcial rateado no custo (dec. 340).
- Vendas B2B só na Bahia; interestaduais só nos marketplaces, na tarefa 7.9 (dec. 116, 331).
- Alíquota do Simples por mês e margem com a alíquota provisória (dec. 530, 532).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 535 | Venda sem nota a partir da etapa 5 | Mantido o formato decidido: toda venda é faturada com o documento gerencial, baixa o estoque e lança o financeiro; o documento fiscal fica para decisão posterior, pelo tipo de nota do pedido, e a carga considera sempre o documento gerencial | `07_fiscal.md`, `08_logistica.md`, `plano_construcao.md` |
| 541 | Bonificação na mesma nota da venda | Não: notas diferentes; a bonificação continua em nota própria | `07_fiscal.md` |
| 536 | MDF-e | Exigido nas entregas com a frota própria: entra na etapa 5 (tarefa 5.11), gerado a partir da carga; na tarefa 4.10, analisar outra API que inclua o MDF-e (a Spedy não emite) | `07_fiscal.md`, `08_logistica.md`, `plano_construcao.md`, `CLAUDE.md` |
| 540 | Notas recebidas e devoluções | Sim, todos: ciência automática, devolução do cliente reconhecida e ligada à venda, natureza de retorno para recusa e entrega parcial, aviso de nota sem entrada e Desconhecer | `07_fiscal.md`, `08_logistica.md` |
| 542 | Usabilidade do fiscal | Sim, todos: espelho da nota no pedido, painel fiscal do mês, prazo de cancelamento à vista, carta de correção guiada, tabela CEST, matriz inicial sugerida e perfil Contador só de leitura | `07_fiscal.md`, `04_vendas.md`, `02_produtos.md`, `permissoes.md` |
| 543 | Ações em lote do grupo tributário | Sim: a ação em lote troca o NCM e o CEST (o grupo vem junto); exceção em lote com permissão, motivo e registro | `02_produtos.md`, `plano_construcao.md` |
| 534 | Reforma tributária na nota do Simples | Sim: a) alíquota do mês com as partes do ICMS, da CBS e do IBS; b) código de atividade do Simples no grupo tributário (obrigatório pela NT 2026.005); c) regime do IBS e da CBS automático pela empresa; d) esfera do órgão sugerida pelo CNPJ; e) retorno por recusa com o IBS e a CBS da nota original (também exigido) | `07_fiscal.md`, `01_cadastro_pessoas.md`, `plano_construcao.md` |
| 537 | Cliente: para que compra e quem é | Sim: a) "compra para" (revenda ou uso e consumo) no cadastro fiscal e no pedido; b) órgão público pela natureza jurídica do CNPJ, com a esfera; c) balcão com NF-e para quem compra para revenda | `01_cadastro_pessoas.md`, `04_vendas.md`, `07_fiscal.md` |
| 538 | O que a nota tira sozinha do pedido | Sim, todos: modalidade do frete pela forma de entrega, presença pelo canal, meios de pagamento e duplicatas, número do pedido do cliente com empenho e contrato, lote e validade, volumes e pesos | `04_vendas.md`, `07_fiscal.md` |
| 539 | Antecipação e custo de entrada | Sim, todos: diferença de ICMS só de fora da Bahia; alíquota interna pelo grupo; antecipação total da ST sem retenção; margem do item com ST sem a parte do ICMS do Simples | `06_compras.md`, `12_licitacoes.md`, `04_vendas.md`, `07_fiscal.md` |

## Respostas (2026-11-28)
- **535:** ficar no formato já decidido: toda venda é gerada, faturada, baixa o estoque e lança o financeiro; o documento fiscal
  fica para decisão futura; a carga sempre considera a nota gerencial, e a fiscal fica para decisão posterior. A dúvida do
  contador sobre as vendas que podem ficar sem nota continua aberta (`duvidas_em_aberto.md`).
- **541:** notas diferentes.

## Respostas (2026-11-29)
- **534 a:** sim. **537 a:** sim. **538 d:** sim. **539 a:** correto, apenas de fora da Bahia.

## Respostas (2026-11-29, segunda parte)
- **534 b:** pode adicionar no grupo tributário (é campo obrigatório da NT 2026.005). **534 c e d:** sim. **534 e:** exigência da
  mesma NT, registrada junto.
- **536:** exige; analisar outra API para incluir o MDF-e.
- **537:** combinado. **538, 539, 540 e 542:** sim em todas. **543:** sim.

## Perguntas (534 a 543)

**534.** **Reforma tributária na nota do Simples (obrigatória em 2027).** A NT 2026.005 cria os campos do Simples na NF-e e na NFC-e
(produção prevista para 14/12/2026; obrigatórios para o Simples a partir de janeiro de 2027): em cada item, o **código de atividade do
Simples** (01 revenda; 02 bens sem ICMS; 90 operação não tributável) e o grupo com a **alíquota efetiva e o valor da CBS e do IBS
dentro do Simples**, com os totais; no cabeçalho, o **regime do IBS e da CBS** da empresa. Nas compras governamentais (LC 214/2025,
art. 10, § 2º), a nota leva o grupo de compra governamental com a **esfera do ente** (União, Estado, DF ou Município). Devolução e
retorno por recusa repetem o IBS e a CBS da nota de origem. Proposta:
a) Alíquota do Simples do mês com as partes, na mesma linha da competência: alíquota efetiva, parte do ICMS (para o crédito do CSOSN
   101, que hoje não tem de onde sair, e para a margem dos itens com ST, 539 d), parte da CBS e parte do IBS, informadas pelo contador.
b) Código de atividade do Simples na regra do grupo tributário.
c) Regime do IBS e da CBS na nota pelo regime da empresa no período (já guardado, `07_fiscal.md`, seção 5).
d) Esfera do ente no cadastro do órgão, sugerida pela natureza jurídica do CNPJ (códigos 1xx, administração pública).
e) Retorno por recusa com o IBS e a CBS da nota de origem, como a devolução.
Recomendado.

**535.** **Venda sem nota a partir da etapa 5.** A venda de mercadoria exige documento fiscal emitido antes da saída: a NF-e acompanha o
transporte e, no balcão, a NFC-e sai na venda; deixar de emitir quando obrigatório é conduta prevista na Lei 8.137/1990 (art. 1º, V).
Hoje o pedido pode ser do tipo Gerencial e a fila Notas a emitir tem a ação "Sem nota" (dec. 511, 514), com a dúvida aberta para o
contador. Proposta: a partir da etapa 5, o pedido de natureza Venda sempre tem nota — o tipo de nota deixa de ser escolha do pedido e
vem da natureza; "Sem nota" fica só nas naturezas que o contador marcar como dispensadas; a carga não sai com pedido de venda sem nota
autorizada; a fila Notas a emitir continua para as notas rejeitadas e não enviadas. Até a etapa 5, a regra atual continua (dec. 511).
Recomendado: protege a empresa e tira um campo do vendedor.

**536.** **MDF-e: confirmar antes da escolha da API.** O Ajuste SINIEF 21/2010 exige o MDF-e do emitente de NF-e no transporte com
veículo próprio e deixa as operações internas a critério de cada estado (cláusula terceira, § 8º). Se a Bahia exigir nas entregas com a
frota própria dentro do estado, o MDF-e não pode esperar a etapa 11: entra com a NF-e, na etapa 5, e a API da tarefa 4.10 precisa
emitir MDF-e (a Spedy não emite). Proposta: a dúvida do MDF-e vai para o contador **antes da tarefa 4.10**; se for exigido, o MDF-e
passa para a etapa 5. Recomendado.

**537.** **Cliente: para que compra e quem é.**
a) **Compra para** no cadastro fiscal do cliente — revenda (ou industrialização) ou uso e consumo —, com troca no pedido: preenche o
   consumidor final da nota e separa as regras; o tipo de destinatário passa a ser Contribuinte revenda, Contribuinte consumidor final,
   Não contribuinte, Órgão público e Todos. Muitos clientes B2B compram para consumo (restaurantes, escritórios, escolas,
   condomínios), e isso muda a ST, os tributos aproximados e o crédito do CSOSN 101.
b) **Órgão público reconhecido pela natureza jurídica do CNPJ**, com a esfera do ente (534 d), sem marcação manual.
c) **Balcão com NF-e para contribuinte que compra para revenda:** a NFC-e é só para consumidor final; o sistema escolhe o modelo pelo
   cliente.
Recomendado.

**538.** **O que a nota tira sozinha do pedido.**
a) **Modalidade do frete pela forma de entrega:** frota própria → transporte próprio do remetente; transportadora ou terceirizado →
   por conta do remetente (CIF) ou do destinatário (FOB); cliente retira → transporte próprio do destinatário; balcão → sem
   transporte. O campo CIF/FOB do pedido só aparece para transportadora e terceirizado.
b) **Presença do comprador** (presencial, telefone, internet, outros) pelo canal de venda, no cadastro do canal.
c) **Meios de pagamento** da nota pelas formas do pedido e **duplicatas** pelos títulos a prazo.
d) **Número do pedido do cliente** (campo novo, opcional, exigido por redes e grandes compradores) e **nota de empenho** e **contrato**
   pelos dados de governo do pedido, nos campos próprios da nota (responde à dúvida do contador sobre o empenho na nota).
e) **Lote e validade** dos produtos que controlam lote.
f) **Volumes e pesos** pelas embalagens e pelo peso dos produtos.
Recomendado.

**539.** **Antecipação e custo de entrada.**
a) **Diferença de ICMS só na compra de fora da Bahia**, pela UF do fornecedor, também no Mapa de Cotação: compra dentro da Bahia não
   tem antecipação parcial (ex.: indústria baiana que vende a 7% para empresa do Simples), e hoje a fórmula soma uma diferença que não
   existe.
b) **Alíquota interna pelo grupo tributário** (etapa 5): 20,5% como padrão (`aliquota_icms_bahia`) e outra no grupo quando o produto
   tem alíquota interna diferente.
c) **Produto com ST comprado de fora sem retenção:** antecipação total, não parcial; o tipo vem do grupo e o valor continua o da guia.
d) **Margem do item com ST** pela alíquota do Simples sem a parte do ICMS (534 a): a receita com ST já paga não tem ICMS no DAS.
Recomendado; regras de custo e margem, validadas com o contador.

**540.** **Notas recebidas e devoluções.**
a) **Ciência da emissão automática** quando a nota chega, para baixar o XML completo (sem ela, só vem o resumo, e o "Dar entrada" fica
   sem os itens); a confirmação continua ao finalizar o recebimento.
b) **Nota de devolução emitida pelo cliente** reconhecida nas notas recebidas (finalidade devolução, com a nossa nota referenciada): a
   ação "Dar entrada como devolução" abre a devolução de venda já ligada à venda e aos itens.
c) **Retorno de mercadoria não entregue** (recusa ou entrega parcial no acerto do romaneio): natureza própria na carga inicial, com a
   nota de entrada referenciando a venda.
d) **Aviso de nota recebida sem entrada** depois de alguns dias (parâmetro) e a ação **Desconhecer** para nota que a empresa não
   reconhece (proteção contra o uso indevido do CNPJ).
Recomendado.

**541.** **Bonificação na mesma nota da venda.** Hoje os itens bonificados saem numa nota de bonificação à parte. Proposta: na mesma
NF-e da venda, com o CFOP de bonificação no item (uma nota e um DANFE por pedido, menos notas para o cliente conferir), se o contador
aceitar; a nota separada fica como opção da regra. Recomendado.

**542.** **Usabilidade para quem fatura, para o fiscal e para o contador.**
a) **Ver a nota no pedido** (espelho): antes de faturar, CFOP, CSOSN, impostos e mensagens de cada item e as pendências, para quem tem
   `fiscal.emitir_nota`.
b) **Painel fiscal do mês:** tudo o que falta numa tela — notas rejeitadas ou não enviadas, Notas a emitir, numeração a inutilizar
   (prazo até o dia 10 do mês seguinte), notas recebidas sem manifestação ou sem entrada, alíquota do Simples do mês, certificado,
   tabela do IBPT e contingências —, com o pacote do contador no fim.
c) **Prazo de cancelamento à vista** (o tempo que falta) e, depois dele, o caminho certo pela regra do contador (nota de entrada de
   estorno ou devolução); os prazos da NF-e e da NFC-e em parâmetros. Vale também para o cancelamento da venda de balcão.
d) **Carta de correção guiada:** mostra o que ela pode e o que não pode corrigir (valores, impostos, quantidades, emitente,
   destinatário e datas, não) e começa pelo texto da anterior, porque a nova substitui a anterior.
e) **Tabela CEST oficial** (Convênio ICMS 142/2018), como a tabela NCM: ao escolher o NCM, o sistema mostra os CEST possíveis.
f) **Matriz inicial sugerida:** a planilha da matriz fiscal já vem com os grupos típicos de uma distribuidora do Simples na Bahia
   (revenda tributada, revenda com ST, isentos e não tributados, bonificação, devoluções, transferência e retorno), marcados "a
   validar", para o contador conferir em vez de montar do zero.
g) **Perfil Contador**, só leitura (fiscal, contabilidade, relatórios e pacote do mês), nas empresas liberadas: o próprio contador dá o
   "de acordo" da matriz fiscal e informa a alíquota do Simples do mês; continua sem envio automático (dec. 143).
Recomendado.

**543.** **Ações em lote do grupo tributário.** `02_produtos.md` e a tarefa 5.2 trazem "trocar o grupo tributário" nas ações em lote,
mas o grupo vem do NCM + CEST e a exceção do produto é rara, com motivo (dec. 529). Proposta: a ação em lote troca o NCM e o CEST (o
grupo vem junto); exceção em lote, só com as regras da exceção do produto (`fiscal.gerir_grupos`, motivo e `LogAcaoSensivel`).
Recomendado.

## Feito sem objeção
- XMLs sem prazo para apagar (registro fiscal não se apaga, `CLAUDE.md`); o prazo legal é de 5 anos contados do primeiro dia do ano
  seguinte (`07_fiscal.md`).
- Natureza Transferência só entre matriz e filial; entre CNPJs diferentes é Venda, como já dizem `05_estoque.md` e `07_fiscal.md`
  (tabela das naturezas e teste).
- Marketplaces: a NF-e informa o intermediador (CNPJ da plataforma e identificação do vendedor nela), obrigatório nas vendas por
  plataforma (`15_marketplaces.md`).
- Nova dúvida para o contador: a isenção do Convênio ICMS 26/2003 nas vendas a órgãos do governo da Bahia (desconto no preço do
  imposto dispensado, indicado na nota) vale para as empresas do Simples? (`duvidas_em_aberto.md`).

## Fontes
- [NT 2026.005: novos campos do Simples na NF-e (TecnoSpeed)](https://blog.tecnospeed.com.br/nt-2026-005-nfe-simples-nacional/)
- [NT 2026.005 v1.00: campos do Simples na NF-e e na NFC-e (Inventti)](https://inventti.com.br/?p=25268)
- [NF-e: regras e cronogramas para IBS e CBS em 2026 e 2027 (Contábeis)](https://www.contabeis.com.br/artigos/76943/nf-e-novas-regras-e-cronogramas-para-ibs-e-cbs-em-2026-2027/)
- [Compra governamental na NF-e (Senior)](https://documentacao.senior.com.br/seniorxplatform/manual-do-usuario/erp/reforma-tributaria/compra-governamental.htm)
- [Ajuste SINIEF 21/2010 — MDF-e (Normas Brasil)](https://www.normasbrasil.com.br/norma/ajuste-21-2010_240.html)
- [Decreto BA 8.665/2003 — isenção nas compras de órgãos estaduais (Contábeis)](https://www.contabeis.com.br/legislacao/30267/decreto-8665-2003/)
- [Simples Nacional 2027: prazos de opção (Contábeis)](https://www.contabeis.com.br/noticias/76259/simples-nacional-2027-cgsn-bate-o-martelo-e-define-prazo-de-opcao/)
