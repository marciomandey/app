# Levantamento 15 — Telas do sistema atual (b2click) e melhorias (2026-11-20)

Feito em outra conversa e unificado aqui em 2026-11-21. Fonte: planilha "Levantamento do sistema atual"
(https://claude.ai/artifact/6CoA6mJGKX1Ytd16jMuP63), com os prints do sistema atual (b2click, GAS Corp Plus), em quatro abas:
- **Levantamento** (Módulo Padrão, 121 itens): usuário, níveis, configuração, parametrização, empresa, notificações, consulta ao log,
  agentes (pessoas), segmento, grupo de faturamento e grupo econômico.
- **Levantamento Operacional** (71 itens): painel de vendas, formas de pagamento, setores, tabela de preço, grupos, fabricantes,
  produtos, inventário, estoque, custos, consulta de vendas, nota fiscal, CMV e resumo financeiro.
- **Levantamento Financeiro** (38 itens): painel financeiro, centro de custo, plano de contas, contas correntes, extrato, conciliação,
  planilhas, títulos, faturamento, compras, conferência de compras e conciliação de cartões.
- **Melhorias e Perguntas** (M01 a M123), respondidas pelo dono: viram as **decisões 349 a 471** (decisão = 348 + número da M).

Situação: respostas 472 a 483 em 2026-11-21 (a 478 revista pelo dono no mesmo dia).

Cada item das três primeiras abas tem a situação no App (Já previsto, Incluir, Adaptar, Validar, Descartar) e como fica. Os itens
de posto de combustível (ANP, bombas, encerrantes, fidelidade, frota do cliente, RFID), do fornecedor (Redmine, créditos b2click,
Consync, PIX b2click) e as obrigações acessórias (SPED, EFD-Reinf) ficam fora. A coluna "Etapa" da planilha era sugestão: valem as
etapas do plano (dec. 243). A planilha continua como registro detalhado; o que vale para construir está nas especificações.

## O que muda em relação ao que estava decidido
- **Crédito do cliente vale em qualquer empresa** (374; antes, só na de origem): a empresa que aceitou lança empréstimo concedido e a
  de origem, empréstimo obtido; a comissão é da empresa que vendeu (460).
- **E-mail do App pela Hostinger** (363), no lugar do Google Workspace (dec. 302, que já previa a troca).
- **Só o Banco Inter**, pela API, sem importação de OFX (400).
- **Centro de custo obrigatório** (402); nos lançamentos automáticos, vem da categoria ou do padrão da empresa.
- **Juros e multa lançados à mão** na baixa (406), sem cálculo automático.
- **Sessão expira com 30 minutos** sem uso (378; antes 60). Senha com no mínimo 8 caracteres, criada pelo próprio usuário (377).
- **Liberação por outro usuário** (353, 427): quem tem a permissão da ação e está marcado como aprovador libera pelo sino, pelo
  Telegram ou por código de 6 dígitos; vale para aquela operação, expira em 10 minutos e ninguém libera o próprio pedido
  (amplia a dec. 158, que continua: nada de senha do supervisor na tela do vendedor).
- **Notificações** (355, 356, 448): sino, e-mail e **Telegram**; começam com os pedidos de liberação e os pedidos; cada usuário escolhe,
  por evento, na hora ou resumo diário.
- **Desconto máximo de vendedor e de gerente** na cascata produto → grupo filho → grupo pai (389), no lugar da alçada de desconto do
  perfil e do desconto máximo do produto por empresa.
- **Margem mínima pela margem de contribuição** (458): desconta Simples, comissão, taxa da forma de pagamento e bonificação.
- **Compras sem solicitação interna** (414): sugestão → cotação (opcional) → pedido → recebimento.
- **Grupo de faturamento e fatura agrupada na etapa 3** (359, 407), antes na etapa 4.
- Backup mensal guardado por **12 meses** (435); **homologação com mascaramento obrigatório** e Telegram desligado (434);
  **Cloudflare** gratuito na frente do servidor (433).

## Feito sem objeção (2026-11-21)
- O nome continua **Painel 360** (na planilha, "Visão 360"), na etapa 7; desde a etapa 1, o painel do cliente na tela do pedido já
  mostra últimas compras, títulos e crédito disponível em todas as empresas (AG29).
- **Custo e margem** continuam pelas opções do usuário (`ve_custo`, `ve_margem`), não pelo perfil (431): o efeito pedido é o mesmo.
- Valores que já estavam definidos: validade do orçamento em parâmetro, padrão 7 dias (462); prazo de devolução de 7 dias (dec. 257,
  464); aviso de lote a vencer em parâmetro, com FEFO (465); dias sem compra para o televendas e para a carteira vencer em parâmetro
  (467); tempo para voltar ao ar (RTO) de 4 horas (435).
- Desconto vazio em toda a cascata = desconto manual só com liberação (389). Acima do limite do gerente, libera quem tem
  `vendas.liberar_desconto`.
- Telegram sem biblioteca nova (chamadas pela API com `httpx`), um robô do sistema, vínculo por código gerado no App.
- **Temperatura** de compra: quente até 1 ciclo sem comprar, morno até 2, frio acima (418); **queda de compras**: média mensal dos
  últimos 3 meses 30% abaixo da média dos 12 meses anteriores gera aviso, uma vez por mês (425).
- **Alíquota efetiva do Simples** por empresa em parâmetro mensal (informada pelo contador), usada na margem e na formação de preço;
  o cálculo pela receita de 12 meses entra com as notas (etapa 5), a confirmar com o contador (468).
- Itens das abas que não estavam previstos e entram: chave Pix e contas bancárias da pessoa (AG25), contato que recebe NF-e e boletos
  (AG32), lembrete na venda (AG31), contador como pessoa (E08), cor e logos da empresa (E11), favoritos e telas recentes (D04, D05),
  limite de cheque especial no fluxo de caixa (FC07), regras de classificação do extrato (FC06), replicar dados do produto para outras
  empresas (PR13), cliente avulso pessoa física no balcão (A01).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 349 | Verificação em duas etapas (M01) | Sem 2FA (mantida a dec. 83) | `arquitetura.md` |
| 350 | Login por IP ou horário (M02) | Não: sai junto com as máquinas autorizadas | — |
| 351 | Bloqueio por tentativas (M03) | 15 minutos após 5 tentativas erradas (já previsto) | `arquitetura.md` |
| 352 | Perfis em árvore (M04) | Módulo, tela e ação, com ações especiais e a lista de usuários do perfil | `11_configuracoes.md` |
| 353 | Liberação por outro usuário (M05) | Ação sem permissão é liberada por quem tem a permissão e é marcado "aprova liberações" | `11_configuracoes.md`, `04_vendas.md`, `CLAUDE.md` |
| 354 | Parâmetros (M06) | Valor geral com sobrescrita por empresa, histórico, exportar e importar | `11_configuracoes.md` |
| 355 | Canais de notificação (M07) | Sino, e-mail e Telegram (robô com Aprovar e Recusar) | `11_configuracoes.md`, `arquitetura.md` |
| 356 | Eventos iniciais (M08) | Pedidos de liberação e pedidos | `11_configuracoes.md` |
| 357 | Filtros salvos (M09) | Com datas relativas, visibilidade e envio agendado por e-mail | `arquitetura.md`, `11_configuracoes.md` |
| 358 | Grupo econômico (M10) | Opcional por cliente (já previsto, dec. 125) | `01_cadastro_pessoas.md` |
| 359 | Grupo de faturamento (M11) | Na etapa 3, junto com a fatura agrupada (dec. 193) | `04_vendas.md` |
| 360 | Formas de pagamento por cliente (M12) | Continuam as regras definidas (dec. 128) | `01_cadastro_pessoas.md` |
| 361 | Empresas que vendem ao cliente (M13) | Não: todas vendem para todos | — |
| 362 | Lembrete na venda (M14) | Aparece ao abrir orçamento e pedido | `01_cadastro_pessoas.md`, `04_vendas.md` |
| 363 | E-mail do App (M15) | Serviço da Hostinger, no lugar do Google Workspace (dec. 302) | `arquitetura.md`, `11_configuracoes.md` |
| 364 | Responsável legal e documentos (M16) | Já previstos (dec. 161 e licitações) | `11_configuracoes.md`, `12_licitacoes.md` |
| 365 | Contador (M17) | Pessoa com papel Contador, a mesma nas 6, ligada a cada empresa | `11_configuracoes.md`, `01_cadastro_pessoas.md` |
| 366 | Módulos por instalação (M18) | Para o futuro; a base é o módulo por empresa (dec. 249) | `11_configuracoes.md` |
| 367 | Chat interno (M19) | Sem chat nem conversas: só tarefas (dec. 472) | `14_tarefas.md` |
| 368 | Consulta geral de auditoria (M20) | Período, usuário, operação, tabela, só diferenças, antes e depois | `arquitetura.md`, `11_configuracoes.md` |
| 369 | Painel do administrador (M21) | Usuários, acessos, falhas de login, parâmetros alterados, vencimentos | `11_configuracoes.md` |
| 370 | Feriados (M22) | Nacionais importados pela API (já previsto, dec. 153) | `11_configuracoes.md` |
| 371 | Ambiente visível (M23) | Faixa de Desenvolvimento e Homologação e versão no rodapé | `arquitetura.md` |
| 372 | Telas sem print do Módulo Padrão (M24) | Não serão enviadas: itens descartados | — |
| 373 | SPC (M25) | Não usa | — |
| 374 | Crédito do cliente em outra empresa (M26) | Vale em qualquer empresa; empréstimo concedido na que aceitou e obtido na de origem | `03_financeiro.md`, `16_contabilidade.md`, `04_vendas.md`, `CLAUDE.md` |
| 375 | Tabela de preço como desconto (M27) | Não | — |
| 376 | Campos personalizados (M28) | Não (fora do escopo) | — |
| 377 | Política de senha (M29) | Mínimo de 8 caracteres; o usuário cria a senha por link; o administrador nunca vê | `arquitetura.md`, `11_configuracoes.md` |
| 378 | Sessão inativa (M30) | 30 minutos (antes 60) | `arquitetura.md`, `requisitos_nao_funcionais.md` |
| 379 | Usuário ligado à pessoa (M31) | Já previsto | `01_cadastro_pessoas.md` |
| 380 | E-mail integrado (M32) | Só histórico dos enviados e respostas na caixa real; a caixa nfe@ dá lugar à busca na SEFAZ | `11_configuracoes.md` |
| 381 | Painel de vendas (M33) | Como o atual, por canal (B2B, balcão, marketplace e site, licitação), separado ou somado | `10_controladoria.md` |
| 382 | Margem e markup (M34) | Margem = lucro ÷ venda; markup = lucro ÷ custo; margem mínima sobre a venda | `04_vendas.md`, `10_controladoria.md` |
| 383 | DRE (M35) | Formato padrão, por competência, por empresa ou consolidado (já previsto) | `10_controladoria.md`, `16_contabilidade.md` |
| 384 | Forma e condição de pagamento (M36) | Separadas (já previsto) | `03_financeiro.md` |
| 385 | Taxas de cartão (M37) | Por adquirente, bandeira, modalidade e parcelas; Pix do Inter sem taxa | `03_financeiro.md` |
| 386 | Locais de estoque (M38) | Vários por empresa, com transferência (já previsto) | `05_estoque.md` |
| 387 | Transferência entre empresas (M39) | Existe hoje (já previsto) | `05_estoque.md` |
| 388 | Tabela de preço (M40) | Preço fixo e faixa por quantidade (já previsto) | `04_vendas.md`, `02_produtos.md` |
| 389 | Desconto máximo (M41) | Limite de vendedor e de gerente, em cascata produto → grupo filho → grupo pai | `02_produtos.md`, `04_vendas.md`, `11_configuracoes.md` |
| 390 | Formação de preço (M42) | Simulador com custo, Simples, frete, comissão e margem; replicar para outras empresas | `04_vendas.md`, `02_produtos.md` |
| 391 | Inventário (M43) | Celular, contagem cega, recontagem e ajuste com aprovação (já previsto) | `05_estoque.md` |
| 392 | Promoção (M44) | Vale para todos os canais | `04_vendas.md` |
| 393 | Sugestão de compra (M45) | Depois da etapa 1 (etapa 6) | `06_compras.md` |
| 394 | Ajuste manual de custo (M46) | Só pelo recálculo de custo desde uma data (já previsto) | `05_estoque.md` |
| 395 | Ações em lote (M47) | Reajuste, inativação e troca de grupo, marca ou NCM, com prévia | `02_produtos.md`, `04_vendas.md` |
| 396 | Campos do produto (M48) | Ficam NCM, CEST, GTIN por embalagem, peso, fabricante, lote e código no fornecedor; saem balança e série | `02_produtos.md` |
| 397 | Telas sem print do Operacional (M49) | Não serão enviadas | — |
| 398 | Metas (M50) | Por vendedor (já previsto) | `04_vendas.md` |
| 399 | Conta bancária por empresa (M51) | Cada empresa tem a sua conta no Inter; as compartilhadas seguem as dec. 347 e 348 | `03_financeiro.md` |
| 400 | Bancos e extrato (M52) | Só o Inter, pela API; sem OFX | `03_financeiro.md`, `arquitetura.md`, `CLAUDE.md` |
| 401 | Conciliação automática (M53) | Regras de classificação do extrato; Pix identifica o cliente | `03_financeiro.md` |
| 402 | Centro de custo (M54) | Obrigatório | `03_financeiro.md` |
| 403 | Plano de contas (M55) | O dono envia depois da análise do contador (levantamento 14) | `16_contabilidade.md` |
| 404 | Planilhas do sistema atual (M56) | Viram baixa em lote e borderô de pagamento com aprovação | `03_financeiro.md` |
| 405 | Pagamentos (M57) | Código de barras e Pix copia e cola; aprova quem tem a permissão | `03_financeiro.md` |
| 406 | Juros e multa (M58) | Lançados à mão na baixa | `03_financeiro.md` |
| 407 | Faturamento periódico (M59) | Pelo grupo de faturamento, juntando matriz e filiais do cliente | `04_vendas.md` |
| 408 | Cobrança da carteira (M60) | O vendedor vê a cobrança dos clientes da sua carteira | `03_financeiro.md` |
| 409 | Fluxo de caixa (M61) | Previsto com títulos, recorrentes, pedidos e licitações ganhas × realizado | `03_financeiro.md` |
| 410 | Painel financeiro (M62) | A pagar, a receber, vencidos, saldos, inadimplência e último extrato | `10_controladoria.md` |
| 411 | Telas sem print do Financeiro (M63) | Não serão enviadas | — |
| 412 | Pedido de compra (M64) | Depois da etapa 1; aprovação por permissão, envio por e-mail, último custo | `06_compras.md` |
| 413 | Cotação (M65) | Com mais de um fornecedor (já previsto) | `06_compras.md` |
| 414 | Solicitação de compra (M66) | Não: o comprador faz o pedido direto | `06_compras.md` |
| 415 | Entrada pela SEFAZ (M67) | Notas contra o CNPJ, manifestação e vínculo ao pedido (já previsto) | `06_compras.md`, `07_fiscal.md` |
| 416 | Conferência física (M68) | Cega pelo celular, com o código do fornecedor (já previsto) | `06_compras.md` |
| 417 | Conciliação de cartões (M69) | NSU, valor e data, com alerta de taxa diferente | `03_financeiro.md` |
| 418 | Painel 360: cabeçalho (M70) | Curva ABC, ranking, ciclo, próxima compra e temperatura | `04_vendas.md` |
| 419 | Ciclo por grupo de produto (M71) | Sim | `04_vendas.md` |
| 420 | Painel 360: vendas (M72) | Totais, ticket, peso e pedidos; margem só para quem vê margem | `04_vendas.md` |
| 421 | Painel 360: financeiro (M73) | Atraso, a vencer, limite usado, crédito, título mais antigo e prazo médio real | `04_vendas.md` |
| 422 | Painel 360: rankings (M74) | Por vendedor e por fabricante | `04_vendas.md` |
| 423 | Painel 360: mix e oportunidades (M75) | Top 50 produtos e oportunidades do segmento | `04_vendas.md` |
| 424 | Painel 360: relacionamento (M76) | Linha do tempo e ações rápidas; WhatsApp registrado à mão | `04_vendas.md` |
| 425 | Painel 360: alertas (M77) | Queda de 30% abaixo da média gera aviso | `04_vendas.md` |
| 426 | Painel 360: extras (M78) | Licitações, empenhos, devoluções, preço × tabela e canal | `04_vendas.md` |
| 427 | Liberação sem expor senha (M79) | Telegram, sino ou código de 6 dígitos; expira em 10 minutos; ninguém aprova o próprio pedido | `11_configuracoes.md`, `04_vendas.md` |
| 428 | Dados bancários de fornecedor (M80) | Aprovação de outro usuário, aviso e 24 horas de carência | `01_cadastro_pessoas.md`, `03_financeiro.md` |
| 429 | Separação de funções nos pagamentos (M81) | Não | — |
| 430 | Avisos de acesso e sessões (M82) | Não | — |
| 431 | Custo e margem (M83) | Só para quem tem as opções do usuário | `11_configuracoes.md`, `CLAUDE.md` |
| 432 | Segredos guardados (M84) | Criptografados, chave fora do banco, nunca exibidos | `arquitetura.md` |
| 433 | Proteção do servidor (M85) | VPS, com Cloudflare gratuito na frente | `arquitetura.md` |
| 434 | Homologação com dados reais (M86) | Mascaramento obrigatório; integrações e Telegram desligados | `arquitetura.md` |
| 435 | Backup (M87) | 7 diários, 4 semanais e 12 mensais, criptografado e contínuo; RTO de 4 horas | `arquitetura.md` |
| 436 | Contingência do balcão (M88) | Sem contingência; os alertas ficam (dec. 480) | `arquitetura.md` |
| 437 | LGPD (M89) | Não, por ora (dec. 301) | — |
| 438 | Integrações e Telegram (M90) | Usuário técnico por integração; Telegram por código; dispensas por planilha (dec. 479) | `arquitetura.md`, `11_configuracoes.md` |
| 439 | Tela inicial por perfil (M91) | Sim | `arquitetura.md` |
| 440 | Busca global (M92) | Sim, com Ctrl+K | `arquitetura.md` |
| 441 | Bloqueio que explica (M93) | Motivo claro e botão "Pedir liberação" | `arquitetura.md`, `11_configuracoes.md` |
| 442 | Empresa ativa visível (M94) | Nome e cor da empresa no topo | `arquitetura.md`, `11_configuracoes.md` |
| 443 | Listas (M95) | Colunas, totais, ações na linha e visões salvas | `arquitetura.md` |
| 444 | Formulários enxutos (M96) | Essencial primeiro; cliente novo só com o CNPJ; rascunho | `arquitetura.md`, `01_cadastro_pessoas.md` |
| 445 | Celular (M97) | Painel 360, pedido, aprovações, inventário e conferência | `arquitetura.md` |
| 446 | Nomes claros e ajuda (M98) | Termos novos e ajuda em cada tela | `arquitetura.md` |
| 447 | Enviar com um clique (M99) | E-mail ou WhatsApp com texto pronto, com registro | `arquitetura.md`, `04_vendas.md` |
| 448 | Notificações sem excesso (M100) | Na hora ou resumo diário, por evento | `11_configuracoes.md` |
| 449 | Teclado (M101) | Atalhos do sistema atual (já previstos, dec. 281) | `arquitetura.md` |
| 450 | Pedido rápido (M102) | Código, EAN ou nome; repetir; itens atrasados; colar lista | `04_vendas.md` |
| 451 | Valores já preenchidos (M103) | Do último pedido do cliente | `04_vendas.md` |
| 452 | Código de barras (M104) | Em tudo; o EAN da caixa lança a embalagem | `04_vendas.md`, `arquitetura.md` |
| 453 | Troca de operador no balcão (M105) | PIN curto por operador | `04_vendas.md` |
| 454 | Segundo plano (M106) | Relatórios, notas, boletos, SEFAZ e e-mails | `arquitetura.md` |
| 455 | Painéis pré-calculados (M107) | Painéis a cada 15 minutos; Painel 360 de madrugada e ao faturar | `10_controladoria.md`, `04_vendas.md` |
| 456 | Desempenho (M108) | Tela em até 1 segundo; busca em até 0,3 segundo | `requisitos_nao_funcionais.md` |
| 457 | Ordem do preço (M109) | Tabela → faixa ou promoção → desconto → margem → liberação (dec. 474) | `04_vendas.md` |
| 458 | Margem que bloqueia (M110) | Margem de contribuição | `04_vendas.md` |
| 459 | Crédito disponível (M111) | Limite − títulos em aberto − pedidos aprovados, e o grupo econômico | `03_financeiro.md` |
| 460 | Comissão em casos especiais (M112) | Devolução estorna; bonificação não comissiona; crédito de outra empresa comissiona pela que vendeu; licitação pelo lucro (dec. 475) | `09_comissoes.md` |
| 461 | Fechamentos travados (M113) | Já previstos (trava de movimentação e fechamento da comissão) | `11_configuracoes.md`, `09_comissoes.md` |
| 462 | Etapas do pedido (M114) | Sim; validade do orçamento em parâmetro (7 dias) | `04_vendas.md` |
| 463 | Transferência × venda entre empresas (M115) | Pela raiz do CNPJ (já previsto); confirmar com o contador | `05_estoque.md` |
| 464 | Devoluções (M116) | Na empresa que vendeu; dinheiro ou Pix com aprovação; 7 dias (dec. 257) | `04_vendas.md` |
| 465 | Lote e validade (M117) | FEFO, lote vencido bloqueado e aviso em parâmetro (já previsto) | `05_estoque.md` |
| 466 | Licitação depois do ganho (M118) | Preço ganho travado, saldo da ata ou empenho, alerta de margem | `12_licitacoes.md` |
| 467 | Carteira e televendas (M119) | Prazos em parâmetro; substituto com comissão dividida (dec. 476) | `04_vendas.md` |
| 468 | Simples Nacional (M120) | Receita de 12 meses, aviso do limite e alíquota efetiva; confirmar com o contador | `07_fiscal.md` |
| 469 | Sites e marketplaces (M121) | Falta definir (etapa 7) | `15_marketplaces.md` |
| 470 | Histórico na migração (M122) | Não importa as vendas (dec. 481) | `13_implantacao.md` |
| 471 | Conferência fiscal antes de emitir (M123) | Sim | `07_fiscal.md` |
| 472 | Conversas internas | Não: só tarefas e processos, sem conversas; app `tarefas` | `14_tarefas.md`, `CLAUDE.md`, `arquitetura.md` |
| 473 | Ações que nunca são liberadas | Dados bancários da própria pessoa, trava, perfis e permissões, títulos conciliados | `11_configuracoes.md` |
| 474 | Promoção, desconto e margem | Faixa e promoção não somam; desconto sobre promoção só com liberação; promoção sem bloqueio de margem | `04_vendas.md` |
| 475 | Comissão em licitação, desconto e tabela | Licitação comissiona pelo lucro, abatendo frete e despesas; desconto só reduz a base; sem comissão por tabela | `09_comissoes.md`, `12_licitacoes.md` |
| 476 | Substituto da carteira | Sim, com a comissão dividida como no televendas | `04_vendas.md`, `09_comissoes.md` |
| 477 | Desconto máximo por empresa | Pode variar por empresa, como a comissão | `02_produtos.md`, `04_vendas.md` |
| 478 | NF-e de várias vendas | Não: sem NF-e no lugar de NFC-e nem juntando vendas (revista) | `07_fiscal.md`, `CLAUDE.md` |
| 479 | Dispensas e Telegram | A rotina continua gerando a planilha; Telegram sem limite de valor | `11_configuracoes.md`, `12_licitacoes.md` |
| 480 | Alertas do servidor | Ficam, por e-mail e Telegram; só a contingência do balcão sai | `arquitetura.md` |
| 481 | Histórico de vendas na migração | Não importa as vendas; virada direta mantida | `13_implantacao.md` |
| 482 | Juros e multa no boleto | Não: as empresas não cobram juros; boleto sem instrução | `03_financeiro.md` |
| 483 | Comissão de licitação: dados | Frete e outras despesas lançados no pedido; Simples pela alíquota; percentual por empresa | `09_comissoes.md`, `12_licitacoes.md`, `04_vendas.md` |

## Respostas (2026-11-21)
- **472:** saem as conversas (diretas, de equipe e de avisos); ficam as tarefas, com comentários, e os processos, que são roteiros de
  tarefas. O app `comunicacao` virou `tarefas`, e a especificação, `14_tarefas.md`.
- **475:** venda de licitação tem a margem própria e comissiona pelo lucro, depois do frete e das despesas; (a) e (c), sem objeção,
  ficam como propostos: o desconto só reduz a base e não há comissão por tabela de preço.
- **478 (revista):** não haverá NF-e no lugar de NFC-e nem juntando várias vendas.
- **483** (respondida como "479"): o frete e as outras despesas são lançados no pedido de licitação, para o cálculo certo; o Simples
  entra pela alíquota efetiva da empresa e o percentual fica em parâmetro por empresa, como proposto (sem objeção).
- **479:** "sim" às duas propostas: a planilha continua e o Telegram aprova qualquer valor.
- **482:** sem juros (e, por extensão, sem multa) no boleto; se precisar, juros e multa são lançados à mão na baixa.

## Pergunta feita (483)

**483.** **Comissão de licitação** (475): (a) o percentual sobre o lucro é um só por empresa (parâmetro) ou o da cascata do produto?
(b) "outras despesas" são o Simples, o frete da entrega e as despesas lançadas no pedido (taxas, garantia)? Proposta: percentual
próprio por empresa e essas três despesas; enquanto o frete real não é lançado, vale o estimado.

## Perguntas feitas (472 a 482)

**472.** **Conversas** (etapa 2, dec. 320 a 324) × **"sem chat"** (M19): na planilha você descartou o chat interno do sistema atual.
As conversas do App são outra coisa: mensagens ligadas a tarefas, pedidos e clientes, com a diretoria vendo tudo e os motoristas no
app. Mantenho o módulo como está (recomendo) ou deixo só as tarefas, sem conversas?

**473.** **Ações que nunca podem ser liberadas** por outro usuário (M79). Proposta: alterar dados bancários do próprio usuário que
pede; recuar a trava de movimentação; alterar perfis, permissões e opções de ver custo e margem; estornos e cancelamentos de
títulos já conciliados. Ok, falta ou sobra alguma?

**474.** **Promoção, desconto e margem** (M109). Proposta: entre faixa por quantidade e promoção vale o menor preço (não somam);
desconto manual sobre item em promoção só com liberação; a promoção já aprovada não passa pelo bloqueio de margem, mas o cadastro
dela avisa quando fica abaixo da margem mínima. Ok?

**475.** **Comissão** (M112 e a dúvida que já existia): (a) desconto reduz a comissão? Proposta: a comissão é sobre o valor líquido
(já é assim), sem outra redução; (b) venda de licitação tem comissão? Proposta: sim, pelo percentual normal da cascata, só se houver
vendedor no pedido; (c) comissão diferente por tabela de preço? Proposta: não.

**476.** **Substituto da carteira** em férias ou afastamento (M119). Proposta: o gestor define titular, substituto, início e fim; no
período o substituto vê e vende para os clientes do titular, e a comissão é dividida como no televendas (dec. de 2026-11-15). Ok? O
cliente que estava na base do televendas e volta a comprar continua voltando para uma carteira só por atribuição manual (já decidido).

**477.** **Desconto máximo por empresa** (GR03): o limite de vendedor e de gerente é o mesmo nas 6 empresas (recomendo, como a margem
mínima) ou pode variar por empresa, como a comissão?

**478.** **Agrupar vendas gerenciais numa NF-e** (NF03): na etapa 5, emitir uma nota para várias vendas já entregues do mesmo cliente
(ex.: fatura do período)? É regra fiscal: confirmo com o contador antes de especificar. Você quer?

**479.** **Rotina de dispensas e Telegram** (M90): (a) a rotina do Windows continua gerando a planilha que o App importa (como está
decidido; recomendo) ou passa a enviar direto para a API do App, com um usuário técnico? (b) A partir de que valor a liberação pelo
Telegram exige abrir o App? Proposta: sem limite por ora.

**480.** **Alertas do servidor** (M88): ficou só a contingência do balcão de fora? Proposta: manter os alertas que já existem (monitor
externo por e-mail, disco cheio, backup com falha) e mandá-los também pelo Telegram do administrador.

**481.** **Histórico na migração** (M122): as decisões 294 e 295 dizem que pedidos não são importados e que a virada é direta, sem
paralelo. Proposta: manter a virada direta e importar só um **resumo de 24 meses de vendas** (cliente, produto, mês, quantidade,
valor e custo), por planilha exportada do b2click, para o Painel 360, a curva ABC e os painéis. Ok? A Mandey usa esse b2click das telas?

**482.** **Boleto do Inter com juros e multa** (M58): os juros e a multa são lançados à mão na baixa; o boleto deve sair com instrução
de juros e multa para o banco cobrar no pagamento atrasado? Se sim, quais percentuais?
