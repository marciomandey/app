# Decisões registradas

Histórico das decisões do dono, em ordem de data. As regras que valem hoje estão no `CLAUDE.md` e nas especificações;
quando uma decisão substitui outra, a mais nova vale. As decisões numeradas (1 a 267) estão nas tabelas de `docs/levantamento/`
e cruzadas com especificações e tarefas em `docs/rastreabilidade.md`.

- 2026-11-07: stack Python/Django + PostgreSQL + HTMX escolhida (dono não domina JS/TS).
- 2026-11-07: multiempresa com banco compartilhado.
- 2026-11-08: dois níveis, Grupo (tenant) → Empresas. Cadastro de pessoas compartilhado no grupo,
  com código sequencial único por grupo.
- 2026-11-08: plano de construção, arquitetura e especificações de todos os módulos criados em `docs/`.
- 2026-11-15: hospedagem exclusivamente em um servidor Ubuntu (24.04 LTS) servindo todos os recursos;
  homologação em pilha separada no mesmo servidor; arquivos em disco local.
- 2026-11-15: backup diário com cópia externa automática e criptografada no Google Drive (obrigatória).
- 2026-11-15: acesso do usuário: empresas marcadas (com/sem acesso) + um ou mais perfis, iguais em todas as empresas.
- 2026-11-15: **entidade Grupo eliminada** (substitui a decisão de 2026-11-08). Cadastros compartilhados entre todas
  as empresas, com código único no sistema. Para comercializar: uma instalação (banco e pilha) por cliente
  (caminho confirmado pelo dono).
- 2026-11-15: produto unificado com dados por empresa (`ProdutoEmpresa`): ativo/inativo, valor de venda, custo,
  estoque mínimo, localização, desconto máximo e regra tributária. Produto sem valor de venda numa empresa fica com a venda bloqueada nela.
- 2026-11-15: usuário tem empresa padrão; todo login entra direto nela.
- 2026-11-15: três ambientes no mesmo servidor (desenvolvimento, homologação, produção); desenvolvimento isolado
  desde o início (usuário `dev` sem sudo, Docker rootless). Limite de CPU e memória do `dev` só quando a produção entrar no ar.
- 2026-11-15: rotina manual `atualizar_homologacao` restaura o último backup de produção na homologação,
  neutralizando integrações (fiscal, e-mail, bancos).
- 2026-11-15: escopo de distribuidora atacadista B2B definido a partir do mapa de módulos (44 respostas do dono em
  `docs/levantamento/01_mapa_modulos_e_decisoes.md`). Principais: embalagens com fator de conversão e estoque em unidade mínima;
  grupos de produto pai e filho com cascata de margem e comissão; lote e validade opcionais; estoque físico, reservado e disponível;
  separação, conferência e romaneio (sem endereçamento estruturado; roteirização manual); bloqueios por crédito, alçada de desconto
  e margem; bonificações; devolução com crédito para o cliente; comissão paga por recebimento, com divisão televendas × carteira;
  painel de cobrança interno (sem régua automática); Banco Inter por API; cheques e caixa; MDF-e (futuro) e manifestação por API;
  **sem geração de SPED**; certificado só A1; DRE por competência; painéis separados de Vendas e Financeiro; parâmetros por empresa;
  auditoria de ações sensíveis; central de pendências; documentos das empresas.
- 2026-11-15 (segunda rodada, respostas 45 a 62): falta de produto → **corte com pedido de saldo** ("SALDO PEDIDO XX") ou pedido em
  **Aguardando estoque**; vendedor e representante só vendem para a **própria carteira**, o televendas vende para todos;
  carteira **vence após XX dias sem venda** e o cliente vai para a base do televendas; divisão de comissão parametrizada (detalhe na terceira rodada);
  base da comissão sem ST, IPI e frete; **fechamento semanal**; margem mínima única, comissão pode variar por empresa;
  carteira e rotas iguais em todas as empresas; crédito de devolução só na empresa de origem; entrega por frota própria,
  transportadora, terceirizado ou retirada; motorista recebe na entrega; tablets e coletores no depósito; **sem número de série**;
  integração bancária só com o Inter (outros bancos por OFX); **recebíveis de cartão**; reserva **sem expiração**, com painel e
  liberação manual; transferência entre empresas pelo **custo médio**; ver custo, margem e resultado é **opção do usuário**.
- 2026-11-15 (terceira rodada, respostas 63 a 83): **sem painel exclusivo** para pedidos em Aguardando estoque (filtro na listagem);
  divisão da comissão no **cadastro do vendedor ou representante**, com padrão geral; fechamento toda **segunda** (segunda a domingo),
  pago na **sexta**; carteira vence por falta de **qualquer** venda; cliente novo vai para o televendas, salvo se cadastrado por
  vendedor ou representante; operadoras de cartão Inter Granito e Cielo; separação por pedido e por carga; **módulo de licitações**
  (empresas ativas e documentos, oportunidades, painel de cotação, contratos e atas); desconto por quantidade na embalagem;
  promoções por período e de lote perto do vencimento; pedido mínimo; custo da entrega informado no retorno do carregamento;
  estoque de avaria; etiquetas; botão de WhatsApp (sem API); comprovante de entrega no celular; importação de pedido por planilha;
  aviso de reanálise de crédito; relatórios agendados por e-mail; **sem verificação em duas etapas**.
- 2026-11-15 (respostas 84 a 86): licitações com **painel de cotação** (preços pelo código do item do governo da Bahia) e tela de
  **dispensas ativas** (datas, preço da cotação, margem e preço de participação); comissão **por recebimento ou por venda**,
  conforme parâmetro da empresa; comissão pode variar por empresa e margem mínima é única (confirmado).
- 2026-11-15: o dono vai detalhar mais requisitos; **antes de iniciar o desenvolvimento**, o plano será dividido em etapas para
  ter um sistema utilizável o quanto antes (o que é essencial para a empresa piloto × o que fica para depois).
- 2026-11-16: licitações com três painéis: **Painel de cotação** (planilha "Mapa de Cotação", cotação única para todas as
  empresas), **Dispensas ativas** (mesmas colunas da planilha diária de dispensas do Comprasnet.BA + preço da cotação, margem e
  valor para participar) e **Resultados** (gera o pedido de venda). Margem da dispensa = percentual sobre a cotação
  (valor = cotação × (1 + margem)). Comissão por venda é estornada se o cliente não pagar.
- 2026-11-16: Painel de cotação segue a planilha "Mapa de Cotação" (COD, ITEM, VALOR, IPI, ICMS, FRETE, CX, custos calculados,
  MARCA, MODELO, FORNECEDOR, DATA); o preço da cotação é o custo total (CUSTO T); alíquota 20,5 e fator 0,8 são parâmetros.
  **Resultados registra somente o que foi ganho**, alimentado por uma **automação de busca diária no Comprasnet.BA** (só leitura).
- 2026-11-16: a planilha Mapa de Cotação serviu só para entender a lógica; **os dados são lançados no sistema, sem importação**.
  20,5 = ICMS da Bahia (pode mudar) e 0,8 = desconto para pagamento do ICMS, ambos parâmetros. **Cotação vale 15 dias (parâmetro `validade_cotacao_dias`).** Resultado de cada
  PCE consultado **1 hora após o término** na página pública de resultados; rotina diária para buscar as PCEs novas. As automações
  do Comprasnet.BA dependem de decisão do dono (o portal bloqueia robôs no `robots.txt`; a lista de PCEs exige login).
- 2026-11-16 (decisão final sobre o Comprasnet.BA): **o App não acessa o portal nem guarda senha dele.** A coleta das PCEs novas e
  dos resultados é feita por uma **rotina do Claude no Windows do usuário**, fora do App; o App só **importa as planilhas** geradas
  (dispensas e resultados). Não crie código de raspagem do portal. Margem padrão das dispensas: 15%. PCE sem resultado em D+1 é
  encerrada como "sem ganho".
- 2026-11-16 (mapeamento dos módulos 2 a 7, respostas 99 a 122). **Mantidas:** sem endereçamento estruturado, sem SPED, sem régua
  automática de cobrança, sem CNAB (só API do Inter), DRE só por competência, custo médio (não FIFO por lote).
  **Novas:** ponto de pedido; centro de custo no pedido de compra; nota de entrada só do fornecedor do pedido ou de filial dele;
  custo de entrada igual ao do Mapa de Cotação nas empresas do **Simples Nacional** (outros regimes: definir com o contador);
  CT-e de transportadora como **despesa da venda**; tabela de preço por rota, cidade, segmento ou canal; campanhas de bonificação
  automática; bloqueio por atraso conferido na hora do pedido, com parâmetro **por cliente**; **desbloqueio automático** só para
  bloqueio automático; **vendas só dentro da Bahia** (sem ICMS-ST interestadual); consulta de tributação sugerida pela API no
  cadastro do produto; **venda de balcão com NFC-e**; despesas recorrentes com valores ajustáveis; baixa conciliada protegida;
  EBITDA no DRE; positivação, giro de estoque e margem líquida nos painéis. **Recusadas:** validade mínima por cliente e
  produtos correlacionados.
- 2026-11-16: **as 6 empresas são do Simples Nacional** (notas com CSOSN; custo de entrada pela fórmula do Mapa de Cotação).
  **Venda de balcão com NFC-e em todas as empresas**, com e sem identificação do consumidor; cupom em impressora térmica de 80 mm.
- 2026-11-16 (levantamento 04, respostas 125 a 134): **grupo econômico de clientes** (qualquer CNPJ; limite por CNPJ + limite global);
  sem rede de clientes (o segmento atende) e sem mix de produtos por cliente; formas de pagamento autorizadas só quando a opção
  do cliente estiver marcada; **status comercial automático** (Lead, Prospectado, Ativo, Inativo); latitude e longitude com ajuste
  pelo Google Maps (sem API paga); contato que recebe cópia do pedido; **Painel 360**; ciclo de compra e previsão de recompra;
  tarefas, anotações e linha do tempo. Incluídos sem objeção: semáforo de estoque, CIF/FOB, endereço de cobrança, filtros da
  expedição, situação na Receita, motivo de orçamento perdido, estoque máximo.
- 2026-11-16 (levantamento 04, respostas 135 a 149): voz para texto pelo recurso gratuito do navegador; painel de cobertura da carteira
  no dia; **sem funil** (o orçamento basta); **cubagem** (m³) na embalagem, no pedido e no romaneio; **lucro desejado** em cascata
  (produto → grupo filho → grupo pai), só como sugestão de preço; sem estoque em veículo; **carga montada com pedidos antes de
  faturar**, com faturamento da carga inteira; **Pendente Financeiro** (cliente bloqueado) trava a carga; pacote do contador só por
  download (sem envio automático); comissão só por venda ou por recebimento (sem mista); aniversariantes em lista do dia com
  WhatsApp; **sem chat online**; atraso de um CNPJ bloqueia todo o grupo econômico; status Inativo após 60 dias (parâmetro);
  ciclo de compra com 6 compras e tolerância de 20% (parâmetros).
- 2026-11-17: confirmados o Pendente Financeiro na carga e a comissão sem modo misto; **lucro desejado é percentual sobre o custo**
  (preço sugerido = custo × (1 + %)).
- 2026-11-17 (levantamento 05, conversa com o Gemini, respostas 153 a 209): **feriados** e dia útil; **trava de movimentação por empresa**
  (nada com data na data limite ou antes); senha não repete as 2 últimas; log de acesso; e-mail por empresa e função; abas Contador e
  Responsável legal (contador sem login); liberações só pela fila; chamados internos para o futuro. Cliente: segmento sugere tabela e
  condição, score de pontualidade informativo, Ouro/Prata/Bronze, potencial de compra, motivo em limite e desbloqueio, alerta do grupo
  em 80%, **bloqueado compra à vista com pagamento antecipado**, anexo confidencial, documento de fornecedor que bloqueia compra.
  Tabela de preço por forma de pagamento e perfil; histórico de preço. Marca = fabricante. Só kit virtual. **Demonstrativo do custo médio
  com recálculo desde uma data** (decisão 211, abaixo). Compras: rejeitar, juntar, quebrar, encerrar
  saldo, pagamento antecipado e adiantamento abatido. Vendas: itens avulsos no orçamento, categoria, marcador, anexos, últimas 3
  compras do item, margem do pedido, orçamento parado em 7 dias, tarefas por setor, metas diárias, **fatura mensal agrupada**.
  Logística: CNH e exame toxicológico vencidos bloqueiam, licenciamento com aviso, GPS no comprovante. Financeiro: ajustes no título,
  **encontro de contas** (inclusive entre pessoas), desdobrar e agrupar, **empréstimos e adiantamentos**, recibo opcional, **pagamento
  em lote pelo Inter**, **painel de conciliação**, orçado × realizado, centro de custo em árvore com rateio. Recusados: metas por
  segmento, fabricante separado, faixas de forma de pagamento, unidade tributável, kit físico, aceite e dupla contagem no estoque,
  teto de verba, previsão de saldo negativo, acesso do contador.
- 2026-11-17: encontro de contas entre pessoas diferentes só com permissão especial (sem anexo); **DDA retirado**; título a pagar com
  dados para pagamento (boleto ou Pix) e validações (dígitos, valor e vencimento; CNPJ do beneficiário só se a API do Inter informar).
- 2026-11-17 (decisão 211): **recálculo de custo desde uma data.** Corrigido o custo de um dia passado (ex.: nota de entrada com valor
  errado), o sistema refaz o demonstrativo a partir dessa data e as vendas faturadas depois passam a usar o custo **do dia da venda**
  já corrigido (custo, margem, rentabilidade e DRE). Nada antes da trava de movimentação muda; comissões fechadas não mudam.
- 2026-11-17 (levantamento 06, logística, respostas 212 a 241): terceirizado com **frete fechado** (título na saída) ou **variável**
  (adiantamento e fechamento no retorno); **CT-e e MDF-e ficam para o futuro**, com modelo preparado; frete de transportadora lançado
  no despacho, despesa só em CIF; **viagem** com romaneios de várias empresas; capacidade **bloqueia**; **gestão de frota** com custo
  por km; adiantamento e acerto de viagem com despesas livres (categoria, descrição, valor); conferência do carregamento e do retorno
  (dispensa com permissão); janela de recebimento; reentrega; pagamento na entrega; fotos da entrega e da nota assinada (atesto em
  órgão); coleta de devolução; canhotos pendentes; prazo e cobrança de avaria de transportadoras; prioridade e produtividade na
  separação; reposição entre locais; painel em tempo real; indicadores de logística; frete estimado na margem do pedido.
  Recusados: pagamento de motorista por entrega, horário de corte, tabela de frete, tempo de ciclo, paletes, aviso fiscal de gerenciais.
- 2026-11-17 (decisão 242): frete estimado de rota sem histórico usa a média geral de custo de entrega por kg da empresa.
- 2026-11-17 (levantamento 07, revisão gerencial, respostas 243 a 267): **plano dividido em etapas** — 0 infraestrutura (antes de
  tudo); 1 fundação, cadastros, estoque, venda gerencial e financeiro básico (piloto em uso, só documentos gerenciais); 2 Inter,
  conciliações e financeiro completo, com a escolha da API fiscal; 3 licitações; 4 ciclo do pedido e montagem de carga; 5 documentos
  fiscais; 6 compras e estoque completos; 7 CRM e políticas comerciais; 8 logística avançada e frota; 9 controladoria; 10 demais
  empresas; 11 futuro. **Piloto: Mandey (empresa 1)**; virada em qualquer dia; migração de pessoas, produtos, saldos com custo e
  títulos em aberto (sem histórico de vendas). Backup contínuo (perda máxima de 15 minutos); monitor externo de disponibilidade;
  dependências aprovadas (Celery e Redis desde a etapa 1, cryptography, ofxtools, python-barcode, segno, num2words, Chart.js e
  Leaflet); módulos ligados por empresa; app do motorista funciona sem sinal e registra a jornada; fotos reduzidas para cerca de
  300 KB e guardadas 5 anos; 10 usuários e 3 motoristas; celular como coletor (câmera), Galaxy Tab S10, etiquetas na Elgin L42 Pro
  Full e cupom na Epson TM-T20; `CLAUDE.md` enxuto, histórico de decisões neste arquivo; faturar carga emite as NF-e em lote e
  imprime os DANFEs na ordem de entrega (etapa 5); cliente novo nasce com limite zero; devolução só até 7 dias e só de produtos que
  aceitam; bonificação de fornecedor entra com custo zero; sem verbas de fornecedor; comissões pagas fora da folha; frete e comissão
  sem retenções por ora; mapa na montagem da carga e app do motorista que carrega a viagem e segue entrega a entrega.
  Recusados: linha de base de indicadores, histórico de vendas na migração.
- 2026-11-17 (respostas 268 a 273): **etapas ajustadas** (dec. 273) — inventário e recálculo de custo, orçamento e pedido completo
  (com bloqueios, fila de aprovação, reserva e corte; o pedido aprovado é faturado direto até a etapa 4) vão para a **etapa 1**;
  **licitações** passam a ser a **etapa 2**; Inter, conciliações, financeiro completo e escolha da API fiscal passam a ser a **etapa 3**.
  Comissões continuam na etapa 4 (268); biblioteca ZXing aprovada para leitura pela câmera (269); tamanhos das etiquetas definidos no
  desenvolvimento (270); importação do XML de compra na etapa 6 (271); até a NFC-e, o balcão usa a venda direta gerencial (272).
- 2026-11-17 (decisão 274): **venda direta no balcão** passa para a **etapa 5**, junto com a NFC-e (até lá, o balcão lança pedido com
  faturamento gerencial); **cheques** e **escolha da API fiscal** passam para a **etapa 4**.
- 2026-11-18 (levantamento 08, respostas 275 a 286): boleto e Pix do Inter continuam na etapa 3 (275); sem registro de nota externa
  (276); cartão vai para o financeiro como título com forma Cartão, baixado manualmente até a etapa 3, e cheque sem tratamento especial
  até a etapa 4 (277); comissões só na etapa 4 (278); sem tabela de preços em PDF (279), protesto (280), botão de problema e
  novidades (284) e internet reserva (285); **atalhos de teclado padrão** (281); **protótipo das telas** antes das etapas 1 e 4 (282);
  **homologação por blocos** com o usuário de teste `mandey` (283); **pedido com várias formas de pagamento**, cada uma gerando os
  seus títulos, baixados no financeiro com lançamento na conta corrente ou no caixa (286). Feitos sem objeção: modelo de dados da
  etapa 1 antes de programar, requisitos não funcionais e seed de volume, teste de cobertura de telas, `check --deploy` e Dependabot
  no CI, pull request por tarefa, script de reconstrução do servidor (RTO de 4 horas), impressão direta, cliente "Consumidor não
  identificado".
- 2026-11-18 (levantamento 08, respostas 287 a 290): no **corte com pedido de saldo**, o original e o saldo ficam com as mesmas formas
  de pagamento, na mesma proporção (287); pagamento **antecipado já recebido** de pedido cortado passa a pagar o pedido de saldo, como
  crédito reservado (288); antecipado recebido de pedido **cancelado** vira **crédito do cliente**, e os créditos de clientes passam para
  a etapa 1 (289); pedido faturado com título baixado só é cancelado depois de **estornada a baixa** (290). Confirmado o **troco** no
  caixa. Salvo objeção: **Cancelar e copiar** para o ajuste do pedido; permissões `financeiro.ajustar_credito` e
  `financeiro.devolver_credito`. Corrigido: o título antecipado nasce ao confirmar o pedido (o de cliente bloqueado precisa dele para
  pagar) e o pedido em Aguardando estoque pode ser cancelado.
- 2026-11-18 (levantamento 09, revisão geral — correções diretas): custo médio **único por produto em cada empresa** (`CustoProduto`),
  igual em todos os locais e lotes; título quitado volta a Aberto quando todas as baixas são estornadas; servidor com 8 GB para
  começar e 16 GB antes da virada; importação desenvolvida com arquivos fictícios e carga real na homologação; ajustes de higiene na
  arquitetura. Perguntas 291 a 304 aguardando resposta.
- 2026-11-18 (levantamento 09, respostas 291 a 300 e 302): escopo da etapa 1 continua aberto (291); importação por **planilhas
  Excel** nos modelos do App (292); estoque inicial por **inventário geral na véspera com o custo do sistema atual** (293); pedidos
  não são importados (294); **virada direta**, sem paralelo (295); os pedidos dos representantes são **lançados pelo vendedor
  interno**, em nome deles (296); o emissor atual não importa arquivo, e a nota continua digitada nele até a etapa 5 (297); **pedido
  ligado a empenho não tem bloqueio de crédito**, limitado ao saldo do empenho (298); sem desconto de boletos ou duplicatas (299);
  IBS/CBS continuam no DAS (300); e-mail pelo **Google Workspace**, trocado por outro serviço se não atender (302). Feitos sem
  objeção (levantamento 09, itens 1 a 10): clientes importados mantêm limite, situação e carteira e trazem a data da última venda;
  códigos anteriores pesquisáveis; especificação `13_implantacao.md`; custos unitários com 6 casas; arredondamento ROUND_HALF_UP;
  rateios pelo valor; admin do Django desligado na produção; folha de separação e relatório de entregas por rota; regime de IBS/CBS
  por semestre; conferência de duplicados na etapa 10. Aguardando confirmação: 301, 303 e 304 (numeração das respostas deslocada).
- 2026-11-18 (levantamento 09, respostas 301, 303 e 304 e pedido do dono): exportação de listagens de pessoas, contatos e motoristas
  só com a permissão `cadastros.exportar_pessoas`, sem anonimização de pessoa física e sem aviso no app do motorista (301);
  **Playwright aprovado** para testes de navegador dos fluxos principais (303); guia rápido de uso não precisa (304); **código do
  produto pode ser digitado** (para manter códigos de fornecedores) e, em branco, segue a sequência, pulando os códigos usados (305);
  nos lançamentos, o produto é encontrado pelo **código, código de barras ou SKU**, com o novo campo SKU (306). Salvo objeção: na
  importação da piloto, o código do sistema atual vira o código do produto quando for número e estiver livre.
- 2026-11-18 (pedido do dono, dec. 307): parâmetros `codigo_pessoa_inicial` e `codigo_produto_inicial`, padrão **1000001**, para os
  códigos automáticos de pessoa (cliente, fornecedor e demais papéis) e de produto terem sempre 7 dígitos; só valem para cima. O código
  digitado do produto (dec. 305) continua livre. Na importação, pessoas e produtos recebem código novo de 7 dígitos e o código do
  sistema atual fica como código anterior, aceito na busca e nos lançamentos (substitui a proposta anterior de manter o código antigo).
- 2026-11-18 (pedido do dono, dec. 308): o padrão dos códigos automáticos de pessoa e de produto passa a ser **6 dígitos** (início em
  **100001**); o código do sistema antigo **não é guardado** (retirados os códigos anteriores); na importação, pessoas e produtos já
  vêm com o código no padrão, e a sequência continua do maior código importado.
- 2026-11-18 (levantamento 10, dec. 309 a 315): a **integração com o Claude** (análises geradas no App, leitura de documentos,
  conector com área de análise e lançamentos em rascunho) fica para o futuro, a repensar (tarefa 11.8). Registrada a orientação: o
  Claude nunca acessa as tabelas do sistema nem grava direto no banco.
- 2026-11-18 (levantamento 11, respostas 316 a 319): **sem grade** de cor e tamanho (316); o dono envia o **modelo de plano de contas
  e DRE**, usado na tarefa 1.24 (317); **sem campos extras configuráveis** (318); listagens com **escolha de colunas e filtros salvos
  por usuário** (319). Feitos sem objeção: **eventos de negócio** no núcleo (`core/eventos.py`, arquitetura 2.8); um app não grava em
  tabela de outro app; classificações que o usuário pode mudar são tabelas cadastradas.
- 2026-11-18 (levantamento 12, respostas 320 a 324): módulo **Tarefas e conversas** (app `comunicacao`, `14_tarefas.md`):
  toda a comunicação interna no sistema, para todos os usuários, inclusive representantes e motoristas (320); só texto, com ditado
  pelo navegador (321); avisos só dentro do App, sem notificação externa (322); a diretoria consulta tudo, com permissão própria e
  registro (323); entra **logo depois da virada**, no início da etapa 2 (324), e as tarefas de licitações passam a 2.5 a 2.9.
  Atende as tarefas do CRM e por setor (dec. 134, 195) e a central de chamados (dec. 159); o chat com clientes continua fora (dec. 146).
- 2026-11-18 (dec. 317, modelo recebido): plano de contas do dono transcrito em `docs/dados/plano_contas_modelo.csv`, hoje `plano_financeiro.csv` (22 grupos,
  116 contas), com os códigos atuais (código único dentro do mesmo nível), linha do DRE proposta por conta (a conferir com o
  contador) e contas automáticas por parâmetro de cada empresa. Perguntas 325 a 328 (marketplaces, serviços, fazenda e despesas
  pessoais, conta de vendas por empresa) em aberto no levantamento 13.
- 2026-11-18 (levantamento 13, respostas 325 a 328): o modelo enviado é o **plano financeiro**; o sistema terá também o **plano de
  contas** (ativo, passivo, receita, despesa, resultado), com de-para das categorias, e o dono vai enviar o **modelo de DRE**.
  Todas as empresas vendem em sites e marketplaces, com integração por API a definir (325); sem NFS-e, serviços só no financeiro
  (326); fazenda, terrenos e despesas pessoais saíram do plano (327); o pedido terá a **conta de receita** (operação) do plano
  financeiro, além da empresa (328). Perguntas 329 a 333 em aberto.
- 2026-11-18 (levantamento 13, respostas 331 a 333): as vendas dos marketplaces vão para **outros estados** (empresas do Simples
  Nacional), com regras validadas com o contador (331); integração por um **hub** (332); entra na **etapa 7**, depois da nota fiscal
  (333), com especificação preliminar em `15_marketplaces.md` e tarefas 7.9 a 7.12. As vendas B2B continuam só na Bahia.
- 2026-11-18 (levantamento 13, respostas 329 e 330): o dono envia o modelo do plano de contas (329); **contabilidade em partidas
  dobradas desde a etapa 1** (330): app `contabilidade` (`16_contabilidade.md`), lançamento automático na mesma transação de cada
  operação pelas regras de contabilização, estorno em vez de alteração, diário, razão, balancete e conferência contábil diária com os
  módulos. Tarefas novas 1.39 e 1.40; importação e virada passam a 1.41 e 1.42. DRE no modelo do dono e balanço na etapa 9.
- 2026-11-18 (levantamento 14, modelo do plano de contas recebido, dec. 329): o plano do sistema atual (181 linhas, feito para
  posto) virou a proposta `docs/dados/plano_de_contas.csv`, na estrutura do CFC para microentidades (ITG 1000, Anexo 11; máscara
  N.N.N.NN.NN): ativo não circulante, patrimônio líquido, obrigações trabalhistas e fiscais, resultado financeiro e entrega e frota;
  DAS como dedução da receita; perdas, sobras e rebates no custo; IBS, CBS e contas de outros regimes inativas. O plano financeiro
  passa a `docs/dados/plano_financeiro.csv`, com conta contábil, contrapartida e uso de cada categoria. Feitos sem objeção: natureza
  Patrimônio líquido e contas redutoras; conta que exige pessoa; contrapartida por categoria; categorias só dos módulos fora do título
  manual; a diferença de ICMS das compras de outros estados credita ICMS a recolher; saldo de implantação no patrimônio líquido,
  zerado pelo balanço de abertura do contador. Perguntas 334 a 342 em aberto; validação do contador antes da tarefa 1.24.
- 2026-11-19 (levantamento 14, respostas 334 a 342 e pedidos 343 a 347): o contador externo valida o plano, e o dono devolve o
  modelo aprovado, que vira o padrão do sistema e pode ser alterado pelo usuário depois da liberação, com travas para conta com
  movimento (334, 346); há matriz e filial entre as empresas (335); despesas compartilhadas são **rateadas entre as empresas no próprio
  lançamento**, com lançamento espelho na outra empresa (336); retiradas dos sócios são distribuição de lucros (337); categorias 303 e
  217 sem mudança (338, 339); o **DAE da antecipação parcial** é lançado com a nota de entrada e rateado no custo, com o título do DAE
  (340); sem depreciação, contas inativas (341); categoria **4 Vendas licitações** (342); **extrato de cada conta** do plano em tela e
  relatório (343); **kardex** do produto (344); tarefa para o usuário, para **cada membro da equipe** ou para a equipe, que qualquer
  membro assume (345); **conta corrente com empresas participantes**, com o relatório de todas as empresas (347; `ContaFinanceira`
  passa a `CompartilhadoModel`, com empresa titular). Pergunta 348 (titular e acerto entre empresas) em aberto.
- 2026-11-19 (levantamento 14, resposta 348): contas compartilhadas **sem acerto nem devolução de valores entre as empresas**: cada
  empresa contabiliza os seus movimentos na conta (o saldo de cada uma é gerencial; a soma bate com o banco), e o rateio entre
  empresas (336) cria **um título por empresa**, com a parte dela, pago em baixa conjunta pela conta compartilhada. Saem o lançamento
  espelho e o relatório de acerto; créditos e débitos com empresas ligadas ficam para vendas e empréstimos entre empresas (etapa 5).
- 2026-11-21 (levantamento 15: telas do sistema atual, o b2click, e respostas M01 a M123, decisões 349 a 471, unificadas da outra
  conversa): **crédito do cliente vale em qualquer empresa**, com empréstimo entre as empresas (374); e-mail pela **Hostinger** (363);
  só o Inter, **sem OFX** (400); **centro de custo obrigatório** (402); **juros e multa à mão** (406); sessão de **30 minutos** e senha de
  8 caracteres criada pelo usuário (377, 378); **liberação por outro usuário** aprovador, pelo sino, Telegram ou código de uso único,
  expirando em 10 minutos (353, 427); notificações por sino, e-mail e **Telegram**, na hora ou em resumo (355, 356, 448); **desconto
  máximo de vendedor e gerente** em cascata (389); bloqueio pela **margem de contribuição** (458); compras **sem solicitação interna**
  (414); grupo de faturamento e fatura agrupada na **etapa 3** (359, 407); dados bancários de fornecedor com aprovação e 24 horas de
  carência (428); Painel 360 ampliado (418 a 426); usabilidade e desempenho (439 a 456); backup mensal por 12 meses, homologação
  mascarada e Cloudflare (433 a 435). Recusados: 2FA, restrição por IP, chat do sistema atual, SPC, tabela como desconto, campos
  personalizados, separação de funções nos pagamentos, avisos de acesso, contingência do balcão e LGPD ampliada. Perguntas 472 a 482
  em aberto.
- 2026-11-21 (levantamento 15, respostas 472 a 482): **só tarefas e processos, sem conversas** (472; o app `comunicacao` vira `tarefas`
  e a especificação, `14_tarefas.md`); ações que nunca são liberadas por outro usuário (473); faixa e promoção não somam, desconto
  sobre promoção só com liberação e promoção sem bloqueio de margem (474); venda de licitação comissiona pelo **lucro**, depois do
  frete e das despesas, e o desconto só reduz a base (475); **substituto da carteira** com a comissão dividida (476); desconto máximo
  pode variar por empresa (477); NF-e de várias vendas, referenciando as NFC-e, a validar com o contador (478); dispensas continuam
  por planilha e o Telegram aprova qualquer valor (479); alertas do servidor por e-mail e Telegram (480); **vendas não são
  importadas** na migração (481); boleto **sem juros e multa** (482). Pergunta 483 (percentual e despesas da comissão de licitação)
  em aberto.
- 2026-11-21 (levantamento 15, resposta 483 e 478 revista): **sem NF-e no lugar de NFC-e** nem juntando várias vendas (478, fora do
  escopo); na venda de licitação, **frete e outras despesas são lançados no pedido** para o cálculo da margem e da comissão, o Simples
  entra pela alíquota efetiva e o percentual fica em parâmetro por empresa (483).
- 2026-11-21 (levantamento 16): **revisão da linguagem para o desenvolvimento, sem mudar regra de negócio** — guia de leitura no
  `CLAUDE.md`, services únicos e eventos na arquitetura (2.8 e 2.9), cabeçalho e seção final padrão nas especificações, parâmetros e
  permissões citados pelo nome, models que faltavam (notificações, liberação, e-mail e borderô), índice completo de situações em
  `estados.md` e termos únicos ("central de notificações", "fila de liberações"). Perguntas 484 a 490 (melhorias) em aberto.
- 2026-11-21 (levantamento 16, respostas 484 a 490 e pedido 491): aviso e recusa de **título em duplicidade** (484); **CNPJ não
  ativo** bloqueia a venda a prazo, com liberação, e reconsulta a cada 90 dias (485); registro de **venda perdida** por falta de
  estoque (486); pagamento **sempre na data combinada** com o fornecedor, sem calendário de pagamentos (487); aviso de **pedido e
  reserva parados** (488); **mypy** (com django-stubs) e **pytest-cov** no CI (489); **drf-spectacular** na etapa 7 (490); o Claude
  Code **explica e sugere melhorias antes de cada ponto** e desenvolve depois da resposta, com foco na velocidade de resposta ao
  usuário (491).
- 2026-11-22 (levantamento 14, aprovação): **plano de contas aprovado pelo contador** (492); a linha do DRE de cada conta é o modelo do
  DRE. Ressalva atendida: o DRE detalha **vendas, custo e lucro bruto por categoria** (grupo de produto) **e por canal de venda** (493);
  o pedido grava o `canal_venda` desde a etapa 1, e o antigo campo `canal` (por onde o pedido entrou) passa a se chamar `origem`.
- 2026-11-22 (levantamento 14, correção do dono): **categoria é o micro negócio**, não o grupo de produto (494). Em cada venda
  escolhem-se a **categoria**, depois o **canal da venda** e o **status 2**, obrigatórios para aprovar; o canal é tabela cadastrada
  com tipo fixo, sugerido pela origem do pedido. O DRE abre vendas, custo e lucro bruto por categoria e por canal (493). Pergunta 495
  (o que é o status 2) em aberto.
- 2026-11-22 (levantamento 14, respostas 495 a 497): **status 2** serve só para filtrar o pedido, pode ser alterado mesmo com o
  pedido finalizado e não entra no DRE (495); **categoria** é cadastro único com as empresas em que pode ser usada (carga inicial:
  Pessoa Física B2C, Pessoa Jurídica B2B, Governo) e **canal** tem as categorias em que pode ser escolhido (carga inicial: Presencial,
  Televendas, Rota Externa, WhatsApp) (496); o DRE mostra **cada categoria com os seus canais abaixo**, com o lucro bruto em destaque
  (497). A `origem` do pedido passa a dizer só como ele entrou no App.
- 2026-11-22 (levantamento 14, resposta 498): **sem campo de origem no pedido**; categoria e canal unificam a informação. Os fluxos
  automáticos usam sempre a categoria e o canal parametrizados (`fluxo_licitacao_*`, `fluxo_balcao_*`; no marketplace, o cadastro da
  plataforma). Para não confundir com a categoria da venda, os parâmetros da conta de receita passam a `categoria_financeira_venda` e
  `categoria_financeira_licitacao`.
- 2026-11-22 (levantamento 17, análise do Manto App): feitos sem objeção — fluxo de caixa realizado por categoria do plano
  financeiro (visão de caixa; o DRE segue por competência), CSC da NFC-e na configuração fiscal, ações em lote com estoque mínimo e
  máximo e grupo tributário, segundo link de internet recomendado no balcão e no depósito. Perguntas 499 a 505 aguardando resposta.
- 2026-11-22 (levantamento 17, respostas 499 a 505): **prontidão fiscal** do produto e do cliente desde a etapa 1, com a tabela NCM
  oficial e o relatório Pendências fiscais; IE na consulta da SEFAZ na etapa 5 (499); XMLs do emissor atual: fica como está (500);
  **app de força de vendas sem sinal**, com registro de visita por hora e localização, na etapa 11 (501); **painel de sugestão de
  compra** com saldo em estoque, reservado, em pedidos, comprado a chegar, **saldo futuro**, média de vendas do período e sugestão (502);
  **inventário rotativo programado** pela curva ABC e acurácia do estoque, na etapa 8 (503); sem saldo flex (504) e sem cashback
  (505). Pergunta 506 (dias sem estoque na média) em aberto.
- 2026-11-22 (levantamento 17, vídeos do canal da Manto): feitos sem objeção — prontidão fiscal com "grupo sem regra" e contadores
  no relatório; `FormaPagamentoEmpresa` (forma ativa e conta sugerida por empresa, no lugar da conta única na forma); totais e
  exportação para Excel no painel de sugestão de compra; relatório de produtos parecidos (implantação e demais empresas); roteiro da
  empresa na tela (etapa 10). Comissão menor com desconto não foi proposta (dec. 475). Pergunta 507 (sócios em comum) em aberto.
- 2026-11-22 (levantamento 17, respostas 506 e 507): a média de vendas do painel de sugestão de compra conta **só os dias com
  estoque** (506); **sócios do cliente** guardados pela consulta do CNPJ, com aviso de sócio em comum no cadastro e na liberação de
  crédito, desde a etapa 1 (507).
- 2026-11-22 (levantamento 18, telas do Manto no teste de 7 dias): feitos sem objeção — vencimento em dia não útil conta atraso a
  partir do dia útil seguinte; tela vazia que orienta; atalhos Alt+1 a Alt+9 nas abas, busca global que acha telas e rodapé fixo de
  totais no orçamento e no pedido; perfil em grade módulo × ação. Perguntas 508 a 510 aguardando resposta.
- 2026-11-23 (levantamento 18, respostas 508 a 510): **disponível nas outras empresas** liberadas ao usuário, só consulta, na
  consulta de saldo e no item do pedido (508); **Pix dinâmico** pela API do Inter no caixa do balcão, no pedido (gerado a qualquer
  momento para enviar ao cliente, com o QR Code impresso no pedido) e na cobrança do financeiro, de um ou mais títulos, com baixa
  sozinha (509); **criador de relatórios** na etapa 9 (510).
- 2026-11-23 (pedido do dono, levantamento 18, dec. 511): **todo pedido faturado gera o documento gerencial** (número próprio,
  impressão sem valor fiscal); o **documento fiscal** é um documento a mais, com os mesmos itens e valores, gerado junto com o
  faturamento quando o tipo de nota é Fiscal ou depois pela ação "Gerar documento fiscal". Casos que podem ficar sem nota: a
  confirmar com o contador.
- 2026-11-23 (levantamento 19, revisão da conversa): feitos sem objeção — referências antigas corrigidas (conta sugerida da forma,
  central de notificações, parâmetros genéricos de lançamento automático retirados); `CobrancaPix` com situações e service único do
  Pix dinâmico; documento gerencial com os dados do cliente e do endereço do faturamento; tela Qualidade dos cadastros; testes de
  fluxo das etapas 1, 3, 5 e 6 completados e os das etapas 7 a 10 criados, com os marcos M7 a M11; ferramentas de conferência da
  documentação em `docs/ferramentas/`. Perguntas 512 a 515 aguardando resposta.
- 2026-11-23 (levantamento 19, respostas 512 a 515): **marcador** unificado com o status 2 — um campo só, opcional, com cor e a
  opção de subir na fila de separação, alterável mesmo com o pedido finalizado e fora do DRE; o status 2 sai e categoria e canal
  continuam obrigatórios (512); **ajuda de cada tela retirada até o fim do projeto** (tarefa 11.9) (513); fila **Notas a emitir** na
  etapa 5, com aviso depois de `horas_aviso_nota_a_emitir` (514); **escopo da etapa 1 fechado**: só muda por erro ou necessidade da
  piloto, e o próximo passo é a etapa 0 (515).
- 2026-11-23 (levantamento 20, pedido do dono, dec. 516): **visual do sistema com as cores e o logo da Mandey**, pelo manual de
  identidade visual — tema do daisyUI num arquivo só (`docs/marca/tema_mandey.css`), regras em `docs/identidade_visual.md`, logos,
  favicon e ícones em `docs/marca/` e tela de exemplo do pedido. Feitos sem objeção: fonte Inter nas telas, só tema claro, impressos
  com o logo da empresa do documento. Pergunta 517 (aprovação do tema) aguardando resposta.
- 2026-11-23 (levantamento 20, pedido do dono, dec. 518): a marca Mandey sai **sem o nome "Distribuidora e Logística"** no
  sistema (logo colorido e branco em `docs/marca/`); os arquivos recebidos ficam como vieram em `docs/marca/originais/`.
- 2026-11-23 (levantamento 21, pedido do dono, dec. 519): **Spedy** é a API fiscal preferida — cobre NF-e, NFC-e, notas recebidas
  com manifestação, contingência, IBS/CBS, várias empresas e sandbox gratuito; não tem MDF-e, CT-e, consulta de tributação por NCM
  nem consulta de IE. Perguntas 520 (confirmar no sandbox e pela proposta, sem comparar três) e 521 (retirar "Consultar tributação")
  aguardando resposta.
- 2026-11-23 (levantamento 21, resposta 521): o **"Consultar tributação"** do produto (dec. 117) fica; a indicação pelo NCM vem de
  **outra API**, procurada nos testes da tarefa 4.10, e a Spedy segue como preferida para a emissão. Pergunta 520 aguardando
  resposta.
- 2026-11-23 (levantamento 21, resposta 520): mantida a **comparação de ao menos três fornecedores** na tarefa 4.10, **de preferência
  com uma API que emita e também consulte a tributação pelo NCM**; candidatas pesquisadas: Spedy, NFE.io (a única com motor de
  cálculo pelo NCM), Focus NFe e PlugNotas; só para a consulta, Buscador NCM e LegisWeb.
- 2026-11-23 (levantamento 20, resposta 517): **tema da tela de exemplo aprovado como está** — menu azul com o logo branco, laranja só
  nos destaques, situações em cores próprias e fonte Inter; é a base do protótipo (tarefa 0.15) e do layout (tarefa 1.8).
- 2026-11-23 (levantamento 20, resposta 522): **menu lateral recolhível** como padrão — ícone e texto, só módulos ligados e
  permitidos, favoritos e recentes no topo, recolhido com só os ícones (escolha guardada no usuário, `menu_recolhido`), gaveta no
  tablet e no celular; a barra superior fica para o caminho, a empresa ativa, as notificações e o usuário.
- 2026-11-23 (levantamento 22, resposta 523): servidor **Hostinger KVM 4** (4 vCPU, 16 GB, 200 GB NVMe), data center no Brasil, já
  com os 16 GB desde o início; o **KVM 8** fica como próximo passo, pelo painel, quando o monitor indicar falta de memória, disco ou
  desempenho.
- 2026-11-27 (levantamento 23, resposta 524): **assinatura digital de PDF** na etapa 2 (tarefa 2.10), com a biblioteca pyHanko
  (aprovada): certificado da empresa (e-CNPJ, o da NF-e) ou da pessoa (e-CPF A1, senha digitada na hora), carimbo visível, versão
  assinada ao lado do original e conferência de documentos assinados; nos contratos do cadastro da pessoa, na proposta da dispensa e
  no orçamento enviado como proposta.
- 2026-11-27 (levantamento 24, pedidos do dono, dec. 525 e 526): **natureza de operação** com movimenta estoque, gera financeiro e
  permite documento fiscal, limitadas pelo tipo de operação — a venda sempre com estoque e financeiro; simples faturamento e remessa
  da entrega futura, demonstração e comodato, remessa de bem, complementar e ajuste, com as regras validadas pelo contador (etapa 5,
  tarefa 5.10); o documento fiscal sempre com os itens e valores do pedido (525). **Copiar pedido**, também para outro cliente, na
  etapa 1 (tarefa 1.34) (526).
- 2026-11-27 (levantamento 25, pedidos do dono, dec. 527 e 528): **dar entrada pela tela de manifesto**, importando o XML da nota
  recebida, já na etapa 5 (tarefa 5.7) (527); **nota digitada** na entrada simples com o modelo do documento — NF-e com a chave
  obrigatória e conferida, nota em papel modelo 1 ou 1-A e de produtor sem chave —, na etapa 1 (tarefa 1.32) (528).
- 2026-11-27 (levantamento 26, resposta 529): **grupo tributário com as abas NCM + CEST e Natureza de operação** — NCM completo, cada
  NCM + CEST num grupo só; regras por natureza, destino e tipo de cliente, com linhas "Todos" e a tela do resultado final; o tipo vira
  campo da natureza (devoluções e transferência também são naturezas); grupo do produto pela exceção na empresa, exceção do produto,
  NCM + CEST ou NCM; sugestão de grupo pela API de tributação; no pedido, só as naturezas com regra para todos os itens. Pergunta 530
  (melhorias nas parametrizações fiscais) aguardando resposta.
- 2026-11-28 (levantamento 26, respostas 530 e 531): **melhorias nas parametrizações fiscais**, todas na etapa 5 — vigência das
  regras, conferência tributária da nota de compra (com a marca no fornecedor para ignorá-la, desmarcada por padrão), simulador,
  mensagens obrigatórias automáticas, tributos aproximados pela tabela do IBPT, devolução com a tributação da nota original, matriz
  fiscal para o contador e painel de rejeições; a **alíquota do Simples continua informada mês a mês**, agora por competência (530).
  **Perfis que podem usar** cada natureza de operação (531).
- 2026-11-28 (levantamento 27, respostas 532 e 533): **margem quando a alíquota do Simples do mês muda** — pedido aberto
  recalcula; aprovado não volta para liberação; o faturamento grava a alíquota usada, marcada quando provisória; faturado não se
  recalcula, nem a comissão — e a **aba Margem** no pedido, com a margem sem e com o Simples, para quem vê margem, na etapa 1
  (tarefas 1.34, 1.35 e 1.37) (532). **Sem aviso** da receita somada das empresas com sócio em comum nem do sublimite do ICMS; o
  aviso de cada empresa continua, e a soma fica com o contador (533).
- 2026-11-28 (levantamento 28, revisão de todas as regras fiscais): o formato atual fica, com melhorias propostas. Feito sem
  objeção: XMLs sem prazo para apagar; Transferência só entre matriz e filial; intermediador na NF-e dos marketplaces; dúvida da
  isenção nas vendas ao governo da Bahia para o contador. Perguntas 534 a 543 aguardando resposta.
- 2026-11-28 (levantamento 28, respostas 535 e 541): **mantido o formato da venda** — toda venda faturada com o documento
  gerencial (estoque e financeiro), o documento fiscal por decisão posterior, pelo tipo de nota do pedido, e a carga sempre pelo
  documento gerencial, sem esperar a nota (535); **bonificação em nota própria**, separada da venda (541). Perguntas 534, 536 a 540,
  542 e 543 aguardando resposta.
- 2026-11-28 (levantamento 29, revisão da solução para iniciar): feito sem objeção — conferência da documentação no CI;
  banco e Redis sem porta publicada no servidor, conferido na tarefa 0.11. Perguntas 544 a 549 e pendências para iniciar
  aguardando resposta; continuam abertas as perguntas 534, 536 a 540, 542 e 543.
- 2026-11-29 (levantamentos 28 e 29): **alíquota do Simples do mês com as partes do ICMS, da CBS e do IBS** (534 a); **"compra
  para"** no cadastro do cliente e no pedido (537 a); **número do pedido do cliente** no pedido e na nota, e empenho e contrato nos
  campos próprios da nota (538 d); **diferença de ICMS só de fornecedor de fora da Bahia**, na entrada e no Mapa de Cotação (539 a);
  ordem das etapas mantida, o volume de notas é pequeno (544); **hooks do Claude Code**, sem cota de disco (545); dados conferidos na
  virada (546); guia do servidor, modelo de dados e protótipo adiantados (547); roteiro de homologação por bloco (548); e-mail ao
  contador (549); **origem documental no Kardex** (550). Nota manual confirmada como modelo 1.
- 2026-11-29 (levantamentos 28 e 29, segunda parte): **campos do Simples na nota** — código de atividade no grupo tributário,
  regime do IBS e da CBS, esfera do órgão e retorno por recusa (534); **MDF-e exigido**, na etapa 5 (tarefa 5.11), com outra API a
  analisar na tarefa 4.10 (536); órgão público pelo CNPJ e NF-e no balcão para revenda (537); o que a nota tira do pedido (538);
  alíquota interna pelo grupo, antecipação total da ST e margem da ST (539); notas recebidas e devoluções (540); usabilidade do
  fiscal, com o perfil Contador (542); exceção tributária em lote (543); **Cloudflare no fim do desenvolvimento**, tarefa 10.2 (551).
- 2026-11-29 (levantamento 30): **aprovação por bloco**, com o plano do bloco num pull request, commit e pull request de cada
  tarefa sem pedir (o merge é do dono), sugestões lidas por semana e os comandos `/bloco`, `/tarefa` e `/conferir` (552); **plano
  Max** (553); **recursos entre empresas na tarefa 10.0**, antes da segunda empresa (554); **etapa 1 em duas partes**, 1A até a
  virada e 1B logo depois (555); **tela genérica de tabela simples** (556); **protótipo aprovado como base das telas** (557).
  Perguntas 558 a 564 em aberto.
- 2026-11-29 (levantamento 30, segunda parte): **bloco em série** com o `/executar-bloco`, uma conversa limpa por tarefa (559);
  **revisor automático** antes de cada pull request (560); **componente de relatório** na tarefa 1.10, com exportação em XLSX (561);
  importação pela **planilha modelo** mantida (562); **testes rápidos**, com o `pytest-xdist` aprovado (563); conta do GitHub
  gratuita: valem as travas do servidor, e o CI só publica o merge de pull request (564). Upgrade para o Max e Remote Control em
  avaliação (553, 558).
- 2026-11-29 (levantamento 30, terceira parte): **Remote Control** no guia, na tarefa 0.5, no Pro ou no Max, com os avisos no
  celular e só aparelhos verificados (558); os modelos de planilha da importação ficam para a tarefa 1.41.
- 2026-11-29 (levantamento 31): protótipo ampliado para as 16 telas do menu; **encontro de contas na 1A**, na tarefa 1.27, com o
  fluxo de caixa e o relatório de vencimentos passando para a tarefa 1.38 e o bloqueio automático por atraso para a 1.35 (565).
- 2026-11-29 (levantamento 32): **orçamento com as abas do pedido** — Pagamento com várias formas, Entrega e frete e Margem —,
  número do pedido do cliente e últimas 3 compras do item (566); **frete**: cobrar ou não do cliente e custo do frete interno
  (567); **endereço de entrega** entre os do cliente ou incluído na hora (568); **margem sem e com impostos** na tela (569).
  **Frete na margem** do orçamento e do pedido inteiros, não na do item: o cobrado, menos o Simples sobre ele, menos o custo do
  frete; sem custo informado, o estimado pela rota, a partir da etapa 4; a comissão não incide sobre o frete (570).
- 2026-12-05 (levantamento 33): **só o `admin` e o `dev` entram no servidor**: o root entra uma única vez, pela senha, para
  criar o `admin`, e depois fica travado; chaves SSH só do `admin` e do `dev` (571). Pergunta 572 (usuário `deploy`) em aberto.
- 2026-12-05 (levantamento 33): **o sistema passa a se chamar App** (antes, ERP) em todos os documentos, inclusive o histórico, e nos nomes técnicos: repositório,
  pasta, sessões, atalhos do SSH e pilhas `app-homolog` e `app-prod` (573).
