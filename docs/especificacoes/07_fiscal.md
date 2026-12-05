# Especificação — Fiscal (app `fiscal`)

**App Django:** `fiscal` · **Etapas:** 4 (escolha da API); 5 (emissão)

Emissão de documentos fiscais **por API de terceiros** (não implementamos a comunicação com a SEFAZ).
O App monta os dados, envia para a API, guarda o retorno (XML, PDF/DANFE, protocolo) e trata os eventos.
**Toda regra tributária é revisada pelo dono e pelo contador antes de ir para produção** (regra do `CLAUDE.md`).

Decisões (2026-11-15):
- **MDF-e** emitido pelo App, via API, **na etapa 5** (dec. 536; antes era implantação futura, decisão 216), gerado a partir da carga.
- **CT-e** (importação e documentos de frete): **futuro** (decisão 213).
- **Manifestação do destinatário (MD-e)** e busca das notas contra o CNPJ, via API (avaliar se a mesma API fiscal ou uma externa).
- **O App não gera SPED Fiscal, SPED Contribuições nem Sintegra.** Esses arquivos continuam com o contador; o App entrega os XMLs
  e relatórios de conferência.
- **Todas as empresas usam certificado A1** (arquivo). Certificado A3 não é suportado.

## 1. Escolha da API fiscal (etapa 4, tarefa 4.10; emissão na etapa 5)
Critérios: emite NF-e e NFC-e (sem NFS-e, dec. 326), **emite MDF-e**, oferece **manifestação do
destinatário e distribuição de notas (DF-e)** (inclusive CT-e), oferece **consulta ou cálculo de tributação por NCM**
(decisão 117) e, de preferência, **consulta de cadastro de contribuinte** (IE, dec. 499), suporta os campos da reforma tributária
(CBS/IBS), ambiente de homologação gratuito, documentação clara, custo por nota, suporte em português,
armazenamento de XML. Comparar ao menos três fornecedores e registrar a decisão no `CLAUDE.md`. **O MDF-e é exigido** nas entregas
com a frota própria (dec. 536): a API escolhida precisa emiti-lo; como a Spedy não emite, analisa-se outra API que inclua o MDF-e
(ou uma segunda API só para ele).
**Na comparação, dá-se preferência à API que emite e também consulta a tributação pelo NCM** (dec. 520); se nenhuma servir, a
consulta vem de outra API (dec. 521). Candidatas levantadas (levantamento 21): **Spedy**, a primeira indicada pelo dono (dec. 519;
emite, mas não consulta tributação, MDF-e nem IE), **NFE.io** (emite e tem motor de cálculo de tributos pelo NCM, cobrado à parte,
sem IBS/CBS no cálculo), **Focus NFe** (emite, com MDF-e) e **PlugNotas** (emite, com MDF-e); só para a consulta, Buscador NCM e
LegisWeb.

## 2. Configuração

### ConfiguracaoFiscalEmpresa (`EmpresaModel`, 1 por empresa)
ambiente (Homologação/Produção), regime_tributario, CRT, certificado A1 (arquivo criptografado + validade),
séries e próximos números por modelo (NF-e 55, NFC-e 65), token da API (criptografado), **CSC e identificador do CSC** da NFC-e
(criptografados, enviados à API fiscal),
informações complementares padrão, aviso de vencimento do certificado.

### GrupoTributario (`CompartilhadoModel`, dec. 529)
Reúne a tributação de um conjunto de produtos, em duas abas:
- **Aba NCM** (`GrupoTributarioNcm`): NCM completo (8 dígitos, da tabela oficial) e **CEST** (opcional). Cada combinação NCM + CEST
  pertence a um grupo só; o mesmo NCM aparece em dois grupos só quando uma das linhas tem CEST (ex.: o NCM sem CEST em "Revenda
  tributada" e com o CEST da substituição tributária em "Revenda com ST").
- **Aba Natureza de operação** (`RegraTributaria`): as naturezas que usam o grupo, cada uma com as suas regras por destino e tipo
  de cliente:

| Campo | Exemplos |
| --- | --- |
| natureza | Venda, Bonificação, Devolução de venda, Remessa de bem… (`NaturezaOperacao`) |
| destino | Dentro do estado (as vendas B2B são só para a Bahia, dec. 116); Fora do estado (marketplaces, dec. 331, etapa 7); Todos |
| tipo_destinatario | Contribuinte revenda, Contribuinte consumidor final, Não contribuinte, Órgão público, Todos (pelo indicador de IE e pelo "compra para" do pedido, dec. 537) |
| cfop | 5102, 6102, 6108… |
| ICMS | CSOSN (ou CST), alíquota, redução de base, ST |
| PIS/COFINS | CST, alíquotas |
| IPI | CST, alíquota (se aplicável) |
| CBS/IBS | classificação tributária e alíquotas conforme as notas técnicas vigentes |
| código de atividade do Simples | 01 revenda; 02 bens sem ICMS; 90 operação não tributável (NT 2026.005, dec. 534) |
| ICMS na entrada | alíquota interna da Bahia do produto (vazio = `aliquota_icms_bahia`) e tipo de antecipação: parcial ou total, para produto com ST comprado de fora sem retenção (dec. 539) |
| mensagens | textos fiscais da regra, com campos variáveis (ex.: valor e alíquota do crédito de ICMS) |
| vigência | vale de / vale até (vazio = sem fim) |

- A linha com **Todos** vale quando não há linha mais específica; a tela mostra o **resultado final** de cada combinação (destino ×
  tipo de cliente) e a linha que vale em cada uma. Exemplo (ilustrativo; quem define é o contador), natureza Venda: Dentro do estado
  e Todos → CFOP 5102, CSOSN 102; Fora do estado e Contribuinte revenda → 6102; Fora do estado e Não contribuinte → 6108.
- **Vigência** (dec. 530): a nota usa a regra vigente na data de emissão; a mudança futura é cadastrada com antecedência (a reforma
  tributária muda todo ano até 2033), a regra antiga fica guardada e as notas emitidas mantêm a tributação da época.
- **Mensagens fiscais** (dec. 530): os textos obrigatórios do Simples saem sozinhos em toda nota e, no CSOSN 101, o do crédito de
  ICMS com o valor e a alíquota (art. 23 da LC 123/2006); outras mensagens ficam na regra ou na natureza; o contador valida os textos.
- **Qual grupo vale para o produto:** a exceção do produto na empresa (`ProdutoEmpresa.grupo_tributario`) → a exceção do produto
  (`ProdutoFiscal.grupo_tributario`) → o grupo do **NCM + CEST** do produto → o grupo do **NCM sem CEST**. A exceção é para casos
  raros: exige `fiscal.gerir_grupos` e motivo, grava `LogAcaoSensivel` e aparece no relatório "Produtos com exceção tributária". Sem
  grupo, o produto fica pendente (Pendências fiscais, tela Qualidade dos cadastros).
- **Sugerir grupo:** no NCM sem grupo, o botão consulta a API de tributação (dec. 521) com NCM, CEST, origem, regime e UF e compara a
  tributação indicada para a venda com a regra de venda de cada grupo: se algum bate, sugere "Incluir no grupo"; se nenhum bate,
  oferece "Criar grupo novo" já preenchido, em rascunho, para aprovar com o contador. Também em lote, para os NCMs pendentes. Nada é
  aplicado sozinho; cada consulta pode ter custo, conforme a API.
- **Alterar um grupo** (NCMs ou regras) muda a tributação de muitos produtos: exige `fiscal.gerir_grupos`, mostra antes quais
  produtos e naturezas mudam e grava `LogAcaoSensivel`. A tributação de um documento só se ajusta com
  `fiscal.ajustar_tributacao_documento`.

### NaturezaOperacao (`CompartilhadoModel`, dec. 525, etapa 5)
Diz o que o pedido faz: nome, **tipo** (lista fixa que o sistema usa nas regras de funcionamento; a tributação é da própria natureza,
no grupo tributário, dec. 529), **movimenta estoque**, **local
de destino** (opcional, ex.: "Em terceiros" na demonstração e no comodato), **gera financeiro**, **permite documento fiscal**,
finalidade da nota (Normal, Complementar, Ajuste), **perfis que podem usar** (vazio = todos os que lançam pedido; dec. 531) e ativo.
Carga inicial: Venda, Bonificação, Devolução de venda, Devolução de compra, Transferência e Retorno de mercadoria não entregue
(dec. 540); as demais são cadastradas com o contador.

| Tipo | Estoque | Financeiro | Regra |
| --- | --- | --- | --- |
| Venda | sempre | sempre | não podem ser desmarcados; o documento fiscal segue o tipo de nota do pedido (dec. 511) |
| Bonificação | sempre | nunca | nota de bonificação |
| Simples faturamento (entrega futura) | não | sim | a mercadoria sai depois, por pedidos de Remessa de entrega futura ligados a ele |
| Remessa de entrega futura | sim | não | ligada a um simples faturamento; não passa da quantidade faturada |
| Demonstração e comodato | sim, para o local "Em terceiros" | não | o retorno devolve a mercadoria ao local de origem |
| Remessa de bem (conserto, uso fora) | não | não | bem da empresa que não é mercadoria do estoque |
| Complementar | não | conforme a natureza | referencia a nota original |
| Ajuste | não | não | referencia a nota original |
| Devolução de venda | sempre (volta) | crédito ou estorno, como na devolução (`04_vendas.md`) | referencia a nota de venda |
| Devolução de compra | sempre (sai) | abate o título ou gera crédito com o fornecedor (`06_compras.md`) | referencia a nota de compra |
| Retorno de mercadoria não entregue | sempre (volta) | como a devolução de venda | nota de entrada referenciando a de venda, com o IBS e a CBS dela; usada no acerto do romaneio na recusa e na entrega parcial (dec. 534, 540) |
| Transferência | sempre | nunca | só entre matriz e filial (mesma raiz de CNPJ); entre CNPJs diferentes, a natureza é Venda (`05_estoque.md`) |

- O documento fiscal de qualquer natureza tem os **mesmos itens, quantidades e valores** do pedido (dec. 511): a natureza muda o
  CFOP e a finalidade, não os itens.
- Só quem tem `fiscal.gerir_naturezas` cadastra ou altera natureza; cada alteração grava `LogAcaoSensivel`. Natureza já usada não
  muda de tipo nem de movimentos: cria-se outra.
- Quando uma natureza pode dispensar o documento fiscal (permite documento fiscal desmarcado) é definido com o contador; com documento,
  a regra tributária do tipo precisa existir e estar validada.

## 3. Documentos (`EmpresaModel`)

### DocumentoFiscal
modelo (NF-e, NFC-e), série, número, finalidade (Normal, Devolução, Complementar, Ajuste),
origem (pedido de venda, bonificação, devolução de cliente, devolução a fornecedor, transferência entre empresas, manual),
nota referenciada (obrigatória nas devoluções),
destinatário (snapshot dos dados da Pessoa e do endereço no momento da emissão), itens com impostos calculados,
totais, situação (Rascunho, Enviando, Autorizada, Rejeitada, Cancelada, Denegada, Inutilizada),
chave de acesso, protocolo, XML autorizado, PDF, mensagens de rejeição, data de autorização.
- **O que a nota tira sozinha do pedido** (dec. 538), sem escolha do vendedor:
  - modalidade do frete pela forma de entrega: frota própria → transporte próprio por conta do remetente; transportadora ou
    terceirizado → por conta do remetente (CIF) ou do destinatário (FOB), como no pedido; cliente retira → transporte próprio por
    conta do destinatário; balcão → sem transporte;
  - presença do comprador pelo canal de venda (campo do cadastro do canal);
  - meios de pagamento pelo tipo das formas do pedido, e as duplicatas pelos títulos a prazo;
  - número do pedido do cliente e, nos pedidos de governo, a nota de empenho e o contrato, nos campos próprios;
  - lote e validade dos produtos que controlam lote; volumes e pesos pelas embalagens e pelo peso dos produtos.

### EventoFiscal
documento, tipo (Cancelamento, Carta de correção), justificativa, protocolo, XML, data.

### Mdfe (Manifesto de Documentos Fiscais) — por API
numero, série, romaneio de origem (`08_logistica.md`), veículo, motorista(s), UF de início e de fim, percurso (UFs),
municípios de carregamento e descarga, notas fiscais vinculadas, peso e valor total da carga,
situação (Rascunho, Enviando, Autorizado, Encerrado, Cancelado, Rejeitado), chave, protocolo, XML, PDF (DAMDFE).
- Gerado a partir do romaneio nas entregas com a frota própria, exigido na Bahia (dec. 536); com frete terceirizado, quem emite
  segue a dúvida do contador (`duvidas_em_aberto.md`).
- **Encerramento obrigatório** ao fim da viagem; MDF-e aberto há mais de `dias_mdfe_aberto_pendencia` dias aparece na central de notificações.
- Não permite novo MDF-e para o mesmo veículo e UF enquanto houver um em aberto.

### NotaRecebida (manifestação do destinatário)
chave, emitente, número, data, valor, situação da manifestação (Sem manifestação, Ciência, Confirmada, Desconhecida,
Não realizada), XML (quando disponível), recebimento vinculado.
- Rotina periódica busca as notas emitidas contra cada CNPJ; a manifestação é registrada pelo usuário ou
  automaticamente ao finalizar o recebimento (confirmação).
- **Ciência da emissão automática** quando a nota chega (dec. 540), para baixar o XML completo.
- **Devolução emitida pelo cliente** (finalidade devolução, com a nossa nota referenciada) aparece marcada; a ação **Dar entrada
  como devolução** abre a devolução de venda (`04_vendas.md`) já ligada à venda e aos itens (dec. 540).
- Nota sem entrada há mais de `dias_aviso_nota_sem_entrada` dias gera aviso; a ação **Desconhecer**, com motivo, registra a
  manifestação de desconhecimento da nota que a empresa não reconhece (dec. 540).
- Ação **Dar entrada** (dec. 527): abre a entrada de mercadoria com os dados do XML (`06_compras.md`); a nota fica ligada ao
  recebimento.

### Vendas dentro e fora da Bahia (decisões 116 e 331)
- As vendas B2B das empresas são **só para a Bahia**. Ficam fora do escopo o ICMS-ST interestadual (MVA ajustada, protocolos entre estados)
  e o diferencial de alíquota nas vendas.
- Pedido com endereço de entrega em outro estado é bloqueado na emissão da nota, com a mensagem de que não há regra tributária
  cadastrada para vendas interestaduais. Se um dia houver, cadastram-se as regras, validadas com o contador.
- **Marketplaces** (decisão 331, `15_marketplaces.md`): vendem a consumidores de outros estados. As regras da venda interestadual a
  consumidor final pelo Simples Nacional entram na tarefa 7.9, validadas com o contador; até lá, o bloqueio continua.
- As **compras** vêm de outros estados normalmente; o tratamento do ICMS na entrada está em `06_compras.md`.

### Tributação sugerida para o produto (decisão 117)
- No cadastro do produto (aba Fiscal), o botão **"Consultar tributação"** envia o NCM (e CEST, origem, regime da empresa e UF) à
  **API de tributação** — a própria API fiscal, se tiver (dec. 520), ou outra, escolhida nos testes da tarefa 4.10 (dec. 521) — e mostra a **tributação indicada para a venda**: CFOP, CST ou CSOSN, alíquotas, substituição tributária, PIS/COFINS e CBS/IBS.
- É uma **sugestão**: o usuário compara com o grupo tributário atual, aceita ou ajusta, e o contador valida. Nada é aplicado sozinho.
- A consulta e a decisão ficam no histórico do produto. Como o regime muda por empresa, a consulta pode ser feita para cada empresa.
- Na emissão, o App calcula os impostos pela matriz tributária cadastrada; quando a API também calcular, o sistema compara os dois
  resultados e aponta a diferença antes de enviar a nota.

### Simples Nacional: receita de 12 meses e alíquota efetiva (dec. 468)
- Acompanha a **receita bruta dos últimos 12 meses** de cada empresa (matriz e filiais somadas), pelas notas emitidas (etapa 5), e
  avisa quando passa do percentual do limite (`percentual_aviso_limite_simples`).
- A **alíquota efetiva** é informada **mês a mês** (dec. 530), por competência, em `AliquotaSimplesMensal` (empresa, competência,
  alíquota efetiva, partes do ICMS, da CBS e do IBS, quem informou e quando; dec. 534); cada venda usa a do seu mês na margem de contribuição e na formação de preço (`04_vendas.md`).
  Sem a do mês, usa a do último mês informado, como provisória, e avisa o fiscal e o financeiro; o faturamento grava a alíquota
  usada, e o pedido faturado não se recalcula (dec. 532). A alíquota do mês sai da receita dos 12 meses anteriores; por isso pode
  ser informada no início do mês. A parte do ICMS dá a alíquota e o valor do crédito do CSOSN 101; as partes da CBS e do IBS vão
  nos campos do Simples da nota a partir de 2027 (NT 2026.005).
- **Sócios em comum** (dec. 533): na alíquota, cada empresa usa a própria receita. A soma da receita das empresas do Simples com a
  mesma pessoa física como sócia, para o limite (LC 123/2006, art. 3º, § 4º, III), e o sublimite do ICMS não têm aviso no
  sistema; o acompanhamento é do contador.
### Tributos aproximados (Lei 12.741/2012, dec. 530)
- `TabelaIbpt` (`CompartilhadoModel`): NCM, alíquotas aproximadas (federal, estadual e municipal), vigência, versão e fonte;
  importada a cada nova versão do IBPT por quem tem `fiscal.gerir_grupos`, com aviso quando a vigência termina (rotina de avisos de
  vencimento).
- Nas vendas a consumidor final (NFC-e do balcão, marketplaces e NF-e para não contribuinte), o documento traz o valor aproximado dos
  tributos e a fonte. NCM fora da tabela entra nas Pendências fiscais.


### Conferência antes de transmitir (dec. 471)
Antes de enviar a nota, o sistema confere o cadastro do cliente (IE e indicador, endereço, município pelo IBGE), do produto (NCM, CEST,
unidade) e a tributação, e mostra tudo o que falta de uma vez, para evitar rejeição na SEFAZ. A conferência do cadastro é a mesma
da **prontidão fiscal** (dec. 499, service único) e inclui a **IE do destinatário na consulta de cadastro da SEFAZ**, quando a API
fiscal oferecer: IE não habilitada aparece na conferência antes de transmitir (evita a nota denegada).

### NFC-e — venda de balcão (decisão 118)
Não há NF-e no lugar da NFC-e nem NF-e juntando várias vendas (dec. 478).
Emitida ao concluir a venda de balcão (`04_vendas.md`), com série própria por empresa, código de segurança do contribuinte
configurado, cancelamento dentro do prazo legal (`minutos_cancelamento_nfce`) e funcionamento em contingência conforme a API
permitir. Cliente contribuinte que compra para revenda recebe NF-e, não NFC-e: a NFC-e é só para consumidor final (dec. 537).
- Consumidor **identificado** (CPF/CNPJ, com ou sem cadastro) ou **não identificado**; o limite de valor para venda sem
  identificação é parâmetro (confirmar o valor vigente com o contador).
- Cupom (DANFE NFC-e) no layout de **80 mm**, para impressora térmica: impresso pelo navegador, sem programa extra instalado,
  com QR Code; reimpressão disponível na tela da venda.

### CT-e de transportadoras
Recebidos pela distribuição de documentos da API ou por importação do XML; geram título a pagar e despesa de venda (`06_compras.md`).

### Notas de devolução, bonificação e transferência
- **Devolução de cliente:** nota de entrada própria ou registro da nota de devolução emitida pelo cliente, sempre
  referenciando a nota de venda original e **com a tributação dela** (CSOSN, bases e valores), mesmo que a regra tenha mudado
  depois (dec. 530).
- **Devolução a fornecedor:** nota de saída com finalidade Devolução, referenciando a nota de compra e com a tributação dela
  (dec. 530).
- **Bonificação:** nota própria, separada da nota da venda (dec. 541), com CFOP de bonificação, sem cobrança.
- **Transferência entre empresas:** nota de transferência (matriz e filial) ou de venda (CNPJs diferentes).
- Os CFOPs e a tributação de cada caso vêm da matriz tributária e são **validados com o contador**.

## 4. Fluxo
Emitir exige `fiscal.emitir_nota`; cancelar e corrigir, `fiscal.cancelar_nota`.
1. Pedido faturado com tipo de nota Fiscal, ou a ação **Gerar documento fiscal** num pedido faturado (dec. 511) → cria
   `DocumentoFiscal` com os itens, quantidades e valores do documento gerencial do pedido (`04_vendas.md`).
2. **Faturar carga emite as notas em lote, automaticamente** (dec. 255): cada nota vai à API em segundo plano (situação Enviando);
   o painel da carga mostra o andamento; rejeitadas ficam listadas para corrigir e reenviar, sem desfazer as autorizadas.
   A carga considera sempre o documento gerencial (dec. 535): as notas saem para os pedidos com tipo de nota Fiscal e não
   seguram a carga; as rejeitadas e as não enviadas vão para Notas a emitir.
   Ao terminar, imprime os **DANFEs na ordem de entrega** do romaneio. Pedido avulso (fora de carga) segue o mesmo envio automático.
3. Retorno: Autorizada (guarda XML e PDF, envia por e-mail ao cliente) ou Rejeitada (mostra o motivo; corrigir e reenviar).
4. **Cancelamento** dentro do prazo legal, com justificativa (mín. 15 caracteres), e estorno vinculado no pedido; a tela mostra o
   tempo que falta (`horas_cancelamento_nfe`, `minutos_cancelamento_nfce`) e, depois do prazo, o caminho do contador (nota de
   entrada de estorno ou devolução) (dec. 542).
5. **Carta de correção** guiada (dec. 542): a tela mostra o que ela pode e o que não pode corrigir (valores, impostos, quantidades,
   emitente, destinatário e datas, não) e começa pelo texto da anterior, que a nova substitui.
6. **Inutilização** de numeração não usada.
7. XMLs guardados sem prazo para apagar (registro fiscal não se apaga, `CLAUDE.md`; o prazo legal é de 5 anos contados do
   primeiro dia do ano seguinte) e exportáveis em lote para o contador.
8. **Entrega ao contador (no lugar do SPED):** exportação em lote dos XMLs emitidos e recebidos por período e empresa, mais
   relatórios de conferência (notas por CFOP, por CST, totais de impostos, notas canceladas e inutilizadas, entradas × saídas, notas de entrada digitadas sem XML — modelos 1, 1-A e 4, dec. 528).
   **Sem envio automático** (decisão 143): o usuário baixa o pacote do mês (arquivo compactado) e envia ao contador por conta própria.

**Notas a emitir** (dec. 514): fila no faturamento com os pedidos faturados sem nota autorizada que ainda precisam de decisão —
tipo de nota A combinar, ou tipo Fiscal com a nota rejeitada ou não enviada —, do mais antigo para o mais novo, com a ação em lote
**Gerar documento fiscal**. O pedido sai da fila quando a nota é autorizada ou quando a ação **Sem nota** o passa a tipo Gerencial
(com `fiscal.emitir_nota`, registrada no histórico do pedido; os casos em que a venda pode ficar sem nota seguem a dúvida do
contador, dec. 511). Pedido na fila há mais de `horas_aviso_nota_a_emitir` gera aviso para quem tem `fiscal.emitir_nota`; o aviso
se resolve sozinho quando o pedido sai da fila.

## 5. Reforma tributária (CBS/IBS)
- Modelo de dados com campos de CBS e IBS por item desde o início.
- Os valores e regras seguem as notas técnicas vigentes; **confirmar com o contador e com a API escolhida** antes de cada mudança.
- Manter os tributos atuais e os novos lado a lado durante a transição.
- **Regime de IBS/CBS da empresa por semestre** (no DAS ou regular), no cadastro da empresa: hoje todas recolhem no DAS (dec. 300);
  a opção pode mudar nas janelas semestrais do Simples (Resolução CGSN 186/2026), por isso fica guardada por período.
- **Campos do Simples na nota** (NT 2026.005, dec. 534), obrigatórios para o Simples a partir de 2027: em cada item, o código de
  atividade do Simples (da regra do grupo) e a alíquota efetiva e o valor da CBS e do IBS dentro do Simples (das partes da alíquota
  do mês), com os totais; no cabeçalho, o regime do IBS e da CBS da empresa no período.
- **Compra governamental:** a nota para órgão público (esfera preenchida no cadastro, `01_cadastro_pessoas.md`) leva o grupo de
  compra governamental com a esfera do ente (dec. 534).
- **Devolução e retorno por recusa** repetem o IBS e a CBS da nota de origem (dec. 534).

## 6. Telas
- Configuração fiscal da empresa (certificado, séries, ambiente).
- **Painel fiscal do mês** (dec. 542): notas rejeitadas ou não enviadas, Notas a emitir, numeração a inutilizar (até o dia 10 do mês
  seguinte), notas recebidas sem manifestação ou sem entrada, alíquota do Simples do mês, certificado, tabela do IBPT e
  contingências pendentes; termina no pacote do contador.
- **Espelho da nota** no pedido, antes de faturar (dec. 542, `04_vendas.md`).
- Grupos tributários e suas regras.
- **Simulador de tributação** (dec. 530): produto (ou NCM + CEST), natureza, destino e tipo de cliente (ou um cliente) → grupo
  encontrado, regra que vale, CFOP, CSOSN, bases e valores, IBS/CBS, tributos aproximados e mensagens; não grava nada.
- **Matriz fiscal** (dec. 530): exportação para Excel de grupos, NCMs + CEST, regras por natureza e vigências, para o contador
  revisar; o "de acordo" fica registrado (data, quem registrou e o e-mail ou documento do contador anexado). A mesma planilha,
  preenchida, faz a carga inicial dos grupos (tarefa 5.2), com prévia, e já vem com os grupos típicos de uma distribuidora do
  Simples na Bahia, marcados "a validar" (dec. 542). O "de acordo" pelo próprio contador, no sistema, exige
  `fiscal.registrar_de_acordo_matriz` (perfil Contador, dec. 542).
- **Painel de rejeições** (dec. 530): rejeições da SEFAZ por código e causa no período, com a quantidade e o link para corrigir o
  cliente, o produto ou o grupo; a mesma causa repetida vira aviso para o fiscal.
- **Alíquota do Simples por mês** (dec. 530): uma linha por competência, com a alíquota efetiva e as partes do ICMS, da CBS e do
  IBS (dec. 534), informada pelo contador com `core.informar_aliquota_simples` (perfil Contador, dec. 542).
- Listagem de documentos fiscais com filtros e situação; tela do documento com XML/PDF, eventos e histórico.
- Fila **Notas a emitir** (dec. 514).
- Exportação de XMLs e relatórios de conferência por período para o contador.
- MDF-e: emissão a partir do romaneio, encerramento e cancelamento.
- Notas recebidas: fila, manifestação e início do recebimento.

## 7. Testes obrigatórios (com respostas simuladas da API)
- Escolha da regra tributária correta por operação, destino e tipo de destinatário.
- Contribuinte com "compra para" uso e consumo usa a regra de Contribuinte consumidor final e sai como consumidor final na nota.
- Cálculo de impostos de um item e dos totais da nota.
- Autorização, rejeição e reenvio atualizam a situação corretamente.
- Cancelamento fora do prazo ou com justificativa curta é rejeitado.
- Numeração não pula nem repete com emissões simultâneas.
- Dados do destinatário não mudam na nota se o cadastro da pessoa for alterado depois.
- Isolamento entre empresas (certificado, CSC e notas de uma empresa nunca usados por outra).
- Nota de venda para endereço fora da Bahia é bloqueada por falta de regra (até as regras interestaduais da etapa 7).
- Consulta de tributação mostra a sugestão sem alterar o produto; aceitar registra no histórico.
- NFC-e usa série própria; cancelamento estorna a venda de balcão.
- Nota de devolução sem nota referenciada é rejeitada; bonificação não gera título.
- MDF-e: não emite com outro em aberto para o mesmo veículo e UF; encerramento muda a situação; soma de peso e valor das notas confere.
- Manifestação registrada ao finalizar o recebimento; nota já manifestada não é manifestada de novo.
- Faturar carga envia todas as notas sem ação manual; DANFEs saem na ordem de entrega; rejeição de uma não bloqueia as outras.
- Destinatário com IE não habilitada na consulta de cadastro (resposta simulada) aparece na conferência, e a nota não é transmitida.
- Documento fiscal gerado depois do faturamento tem os mesmos itens, quantidades e valores do documento gerencial; nota cancelada
  deixa o pedido sem documento fiscal, e outra pode ser gerada.
- Pedido A combinar faturado entra em Notas a emitir; passado o prazo do parâmetro, gera um aviso; com a nota autorizada ou a ação
  Sem nota, sai da fila e o aviso se resolve.
- Natureza do tipo Venda não aceita estoque ou financeiro desmarcados; natureza já usada não muda de tipo.
- Natureza Transferência entre empresas de raiz de CNPJ diferente é recusada (vira Venda).
- Pedido de remessa de bem (sem estoque e sem financeiro) gera a nota com o CFOP da regra do tipo e os mesmos itens do pedido; a
  remessa de entrega futura não passa da quantidade do simples faturamento.
- Grupo do produto: exceção na empresa → exceção do produto → NCM + CEST → NCM sem CEST; o mesmo NCM + CEST não entra em dois
  grupos; NCM sem grupo deixa o produto pendente.
- Linha "Todos" vale só sem linha mais específica; a tela do resultado final mostra, para cada destino e tipo de cliente, a linha que
  vale.
- "Sugerir grupo" com resposta simulada da API: tributação igual à de um grupo sugere esse grupo; diferente de todos, oferece o
  grupo novo em rascunho; nada muda sem confirmação.
- Nota emitida usa a regra vigente na data; regra nova com início futuro não muda as notas de antes; nota antiga continua com a
  tributação da época.
- Devolução de venda traz a tributação da nota original mesmo depois de a regra mudar.
- Venda a consumidor final traz o valor aproximado dos tributos pela tabela do IBPT vigente; nota com CSOSN 101 traz a mensagem do
  crédito de ICMS com valor e alíquota.
- Sem a alíquota do Simples do mês, a margem usa a do último mês informado e gera o aviso.
- Natureza com perfis definidos não aparece para usuário de outro perfil.
- Nota do Simples traz, em cada item, o código de atividade da regra e a CBS e o IBS pelas partes da alíquota do mês; nota para
  órgão público traz a esfera do ente; retorno por recusa repete o IBS e a CBS da nota de origem.
- Frota própria sai como transporte próprio do remetente e cliente retira, do destinatário; a presença vem do canal; as
  duplicatas batem com os títulos a prazo.
- Nota recebida ganha a ciência sozinha; devolução emitida pelo cliente abre a devolução ligada à venda; balcão com cliente
  contribuinte que compra para revenda emite NF-e.

## 8. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
