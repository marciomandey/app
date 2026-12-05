# Levantamento 17 — Análise do Manto App (2026-11-22)

Pedido do dono: analisar o Manto, o sistema que mais se parece com o App que estamos construindo.
Fonte: site público da Manto Sistemas (início, comparativo de produtos, Manto App e App Litos), lido em 2026-11-22. Sem acesso às
telas: a comparação é pelas funções anunciadas. Usamos o conceito, não a cópia.
Situação: itens 1 a 4 feitos sem objeção; **respondido em 2026-11-22** (499 a 505); vídeos do canal analisados no mesmo dia
(itens 5 a 9 sem objeção); 506 e 507 respondidas no mesmo dia. As telas, vistas no teste de 7 dias, estão em
`18_telas_manto.md`.

## O que é
- **Manto Sistemas**: software de gestão para atacado, distribuição e indústria, com dois produtos do mesmo time:
  - **Manto App**: atacado e distribuição B2B, mais de um CNPJ, vendedores externos; 100% no navegador (nuvem AWS), para desktop,
    notebook e tablet (no celular, pede para girar a tela ou usar o computador).
  - **App Litos**: alto volume de notas, indústria com produção (PCP), frota, montagem de carga e entrega própria.
- Módulos complementares contratados à parte: PDV, loja B2B, marketplaces, conversas por WhatsApp, CRM, WMS, TMS e roteirização.
- Aplicativos nativos que funcionam sem sinal: força de vendas, separação, entregas e contagem.
- Comercial: teste grátis de 7 dias, sem taxa de implantação e sem fidelidade; suporte por chamado e WhatsApp, das 8h às 18h.

## Comparação
Situação: **igual** (já temos), **futuro** (já no plano), **fora** (fora do escopo) ou o item e a pergunta deste levantamento.

| Área | Manto (e Litos) | Nosso App | Situação |
| --- | --- | --- | --- |
| Plataforma | Nuvem AWS, backup contínuo; desktop e tablet | Servidor próprio, backup contínuo (perda máxima de 15 min, dec. 245); celular para pedido, aprovações, inventário e conferência (dec. 445) | Igual; vamos além no celular |
| Multiempresa | Série, CSC, certificado e aprovação por filial; módulos por CNPJ | Configuração fiscal e parâmetros por empresa; módulos ligados por empresa; cadastros compartilhados | Igual; CSC: item 2 |
| Pedido | Saldo, crédito, desconto máximo e preço mínimo; aprovação por filial; parcelas; faturamento em lote | Os mesmos bloqueios (margem mínima em cascata no lugar do preço mínimo), liberação por outro usuário, várias formas de pagamento, faturar a carga | Igual |
| Preços | Tabelas com escalonamento e por cliente; formação de preço | Faixas de quantidade, regras de tabela, formação de preço e reajuste em massa | Igual |
| Comissão e metas | Percentual congelado no item; estorno na devolução; metas com positivação e projeção | Comissão prevista grava o percentual; devolução estorna; metas mensais e diárias, com projeção e ranking | Igual |
| Saldo flex e cashback | Conta de margem do vendedor; cashback com validade | Desconto máximo de vendedor e gerente, com liberação; sem cashback | Perguntas 504 e 505 |
| Reposição | Giro, curva ABC, cobertura, capital parado e venda perdida estimada | Sugestão por giro, ponto de pedido, estoque máximo, dias de estoque, vendas perdidas registradas (dec. 486), produtos sem movimento | Pergunta 502 |
| Inventário | Cíclico, contagem cega, app de contagem | Geral e rotativo (por curva ABC), contagem cega, coletor | Igual; programação: pergunta 503 |
| Depósito | Endereçamento, ondas com FEFO, conferência volume a volume | Separação por carga, FEFO, etiqueta de volume e conferência do carregamento (dec. 220) | Igual; endereçamento fora |
| Compras | Alçada, envio ao fornecedor, cotação, entrada pela SEFAZ, manifestação | Os mesmos (`06_compras.md`) | Igual |
| Financeiro | Contas a receber, inadimplência, fluxo projetado; conta digital com Pix, boleto, cartão e link de pagamento | Inter pela API (boleto, Pix e pagamentos em lote), fluxo de caixa realizado e previsto, recorrentes, rateio | Igual; visão de caixa: item 1 |
| DRE | Por competência ou por caixa | Por competência, com categoria e canal (dec. 493, 497) | Item 1 |
| Fiscal | NF-e, NFC-e, CC-e, SPED, reforma tributária; prontidão fiscal por item; grade tributária de terceiro | API fiscal; conferência antes de transmitir (dec. 471); consulta de tributação por NCM; modelo com CBS e IBS; SPED com o contador | Pergunta 499 |
| Cadastro pelas notas | Cadastros refeitos a partir dos XMLs das notas emitidas | Importação por planilhas (dec. 292); notas digitadas no emissor atual até a etapa 5 (dec. 297) | Pergunta 500 |
| Contabilidade | Plano de até 5 níveis; DRE com IBS e CBS | Partidas dobradas desde a etapa 1, plano aprovado (dec. 492), contas de IBS e CBS | Vamos além |
| Painéis e perguntas livres | Painel; assistente que responde perguntas em linguagem natural | Painéis (etapa 9); integração com o Claude adiada (tarefa 11.8, levantamento 10) | Futuro |
| Segurança | Isolamento por empresa, permissões por perfil e ação, auditoria | Os mesmos, mais liberação por outro usuário e registro de ações sensíveis | Igual |
| PDV | Navegador, PIN, leitor, NFC-e, modo sem internet | Venda direta no balcão (etapa 5), troca de operador por PIN (dec. 453), contingência da NFC-e pela API | Igual; internet: item 4 |
| Loja B2B | Autosserviço para clientes PJ | Portal B2B (tarefa 11.3) | Futuro |
| Marketplaces | Hub de anúncios, estoque, pedidos e NF-e | Etapa 7, por hub | Igual |
| Conversas | WhatsApp oficial com caixa compartilhada | Envio com um clique (dec. 447); conversas fora (dec. 472) | Fora |
| CRM | Carteira, agenda, funil, roteiro de visitas, check-in com localização | Carteira, lista do dia, cobertura, orçamento como funil (dec. 137), Painel 360 | Igual; check-in: pergunta 501 |
| Entregas e frota | Veículos, rotas, ocorrências, tabela de frete, acerto, MDF-e; aviso por SMS | Viagem, romaneio, ocorrências, acerto e custo da viagem; aviso por WhatsApp (dec. 223); MDF-e na tarefa 11.1 | Igual; tabela de frete fora |
| Roteirização | Ordem das paradas, distância e duração | Manual; automática na tarefa 11.4 | Futuro |
| Aplicativos | Força de vendas, separação, entregas e contagem, todos sem sinal | App do motorista sem sinal (dec. 250); separação, conferência e inventário no celular; força de vendas na tarefa 11.2 | Pergunta 501 |
| Litos: produção, kit físico, número de série | PCP, composição e decomposição, série | Kit virtual; sem produção, kit físico e número de série | Fora |
| Litos: Serasa e Sintegra | Consultas integradas | Registro da consulta Serasa; link para o Sintegra | Igual; IE: pergunta 499 |
| Litos: ajuste em lote | Preços, tributação, custos, estoque mínimo e comissão | Reajuste em massa; ações em lote (grupo, marca e NCM) | Item 3 |
| Litos: TEF e link de pagamento | Cartão integrado ao caixa; link de pagamento | Maquininha separada; Pix e boleto pelo Inter | Não proposto |

## Onde já vamos além
Contabilidade em partidas dobradas na mesma transação, crédito do cliente em qualquer empresa, conta compartilhada e rateio entre
empresas, liberação por outro usuário (sino, Telegram ou código), licitações (dispensas, empenhos e contratos), tarefas e processos,
custo histórico com recálculo desde uma data, DRE por categoria e canal e uso pelo celular.

## Não proponho copiar
Venda consignada (ciclo fiscal próprio, sem uso nas distribuidoras), TEF e link de pagamento por cartão, aviso por SMS, conversas por
WhatsApp, endereçamento de depósito, tabela de frete, produção e número de série: fora do escopo ou sem uso no B2B das empresas.

## Referência para a comercialização (tarefa 11.7)
O Manto vende por assinatura: teste grátis de 7 dias, sem taxa de implantação, sem fidelidade, cancelamento pelo próprio sistema e
módulos complementares à parte. O nosso caminho é uma instalação por cliente (`arquitetura.md`); os módulos ligados por empresa já
permitem montar planos.

## Feito sem objeção
1. **Visão de caixa do resultado:** o fluxo de caixa realizado abre por categoria do plano financeiro, mês a mês; o DRE continua por
   competência (`03_financeiro.md`, tarefa 1.27).
2. **CSC da NFC-e:** CSC e identificador do CSC na configuração fiscal da empresa, criptografados, enviados à API fiscal
   (`07_fiscal.md`, tarefa 5.1).
3. **Ações em lote de produtos:** também o estoque mínimo e máximo na empresa ativa e, a partir da etapa 5, o grupo tributário, com
   prévia e registro em `LogAcaoSensivel` (`02_produtos.md`, dec. 395).
4. **Internet reserva:** o App é web; sem internet não há venda nem separação (só o app do motorista segue sem sinal). Recomendado
   um segundo link (ex.: 4G, com troca automática) no balcão e no depósito, testado antes da virada (`requisitos_nao_funcionais.md`,
   `13_implantacao.md`).

## Vídeos do canal (últimos 60 dias)
Fonte: os 27 vídeos publicados no canal da Manto Sistemas no YouTube nos 60 dias até 22/11/2026: a série "Primeiros passos" (passos 1
a 10; o 8 não está publicado), 16 tutoriais de cadastro e operação e a demonstração completa (31 minutos). Lidos pela transcrição
automática e por quadros das telas (sem áudio).

| Assunto | O que os vídeos mostram | Para o nosso App |
| --- | --- | --- |
| Primeiros passos (1 a 10) | Roteiro de implantação: conta, filial (regime, série e próximo número, certificado, reserva ao confirmar, estoque negativo), natureza de operação, tributação, pagamentos, depósito, importação de produtos, saldo inicial, vendedor e o primeiro pedido com NF-e | Igual na configuração por empresa; roteiro na tela: item 9 |
| Cliente | Busca do CNPJ (contribuinte, CEP, regime); abas de contatos, endereços, localização, financeiro (tabela padrão — a do canal, se vazia —, transportadora preferencial, limite, grupo econômico, inadimplência: só alertar ou bloquear), condições e formas permitidas, crédito do cliente, histórico, **sócios e CNAEs**, arquivos e acesso ao portal B2B | Igual; sócios: pergunta 507 |
| Grupo econômico | O limite do grupo limita o de cada cliente; o disponível é do grupo | Igual (dec. 125, 147, 168) |
| Grupos e categorias | Grupo e subgrupo; categorias em até 4 níveis com atributos herdados; IA sugere categorias e atributos; limpeza de duplicados; ajuste em lote | Grupos em 2 níveis e ações em lote; atributos fora (campos extras configuráveis); duplicados: item 8; IA: tarefa 11.8 |
| Formas e condições de pagamento | Forma com código da SEFAZ, parcelamento, autorização ao faturar e **disponível e padrão por filial**; condição à vista, a prazo, parcelada, entrada mais parcelas e parcelamento livre, com multa, juros e desconto | Forma por empresa: item 6 |
| Perfis e regras fiscais | Regra por CFOP, UF de origem e destino, PF ou PJ, finalidade, regime da empresa e do cliente, NCMs (aceita prefixo), ICMS, IPI, PIS e COFINS, IBS e CBS (CST, cClassTrib, alíquotas) | Igual ao grupo tributário (`07_fiscal.md`), com as regras validadas pelo contador |
| Natureza de operação e fluxo do pedido | A natureza define estoque, duplicata, custo, perfil fiscal, conta contábil e o **fluxo do pedido**, desenhado na tela (estágios e transições), com modelos prontos (simples, balcão, B2B, com aprovação, com separação) e aprovação de todos os pedidos ou só dos com pendência | Não proposto: situações fixas e fluxos parametrizados por categoria e canal (dec. 498); referência para a comercialização (tarefa 11.7) |
| Pedido de venda e NF-e | Abas com Alt+1 a Alt+5; lançamento rápido de itens pelo teclado e modo de leitura do código de barras; sugestões; rodapé com subtotal, frete, desconto e total; botão de lucratividade; dados do cliente congelados no pedido; confirmar, faturar, ver a prévia da nota e emitir | Igual (digitação rápida, dec. 450 a 452; atalhos, dec. 281 e 449) |
| Separação | Ondas de pedidos, separação com endereço e código de barras obrigatórios por filial, expedição com conferência e etiqueta com peso e medidas | Igual, sem endereçamento (separação por carga, etiquetas, conferência do carregamento) |
| Compras e estoque | Pedido de compra com previsão de chegada, frete, outras despesas, parcelas e ordem de compra impressa; confirmado não muda; saldo inicial pelo produto e ajuste manual com motivo | Igual |
| Importação por planilha | Modelos; liga as colunas, mostra a prévia e os problemas de cada linha, cria ou atualiza, confirma tudo ou parte, em segundo plano; também pelos XMLs de saída | Igual na essência (comando com modo conferência, `13_implantacao.md`), sem tela por decisão (dec. 292) |
| Plano de contas | Padrão de mercado já carregado, editável em árvore | Igual (dec. 492) |
| Comissão × desconto | Faixas de desconto com comissão menor, por categoria | Não proposto: já decidido que o desconto só reduz a base (dec. 475) |
| Vendedor e app | Funcionário ligado ao usuário, "pode vender", comissão, desconto máximo em % e em R$, supervisor; aprovar exige a chave no funcionário e a permissão no perfil; licença do app por usuário | Igual na liberação (dec. 353); desconto pela cascata (dec. 389, 477) |
| Contratação e ajuda | Proposta aceita com código por e-mail; pagamento por Pix, cartão ou boleto; licenças por usuário e por módulo; manual com busca; assistente de suporte | Referência para a comercialização (tarefa 11.7) |
| Demonstração completa | Painel inicial; CRM com agenda Google, funil, rotas e auditoria de visitas pelo raio; mapas de clientes e de faturamento; assistência técnica e RMA; análise de reposição; kits; quarentena; TMS com roteirização e tabela de frete; boletos por CNAB e pela API de vários bancos; régua de cobrança; conta digital; DRE pelo plano de contas; assistente fiscal; SPED; saneamento iMendes; WhatsApp; relatórios montados pelo usuário; PDV com TEF que registra a venda sem internet | Já na comparação acima; nada novo além dos itens 5 a 9 |

### Telas vistas
- **Análise de reposição:** colunas produto, curva, saldo, venda por dia, cobertura em dias, ponto de pedido, em pedido, sugestão
  (editável), custo, margem, custo total e última compra; no topo, itens em ruptura, valor da sugestão, venda perdida estimada,
  capital parado e cobertura média; filtros por filial e período (90 dias); imprimir e exportar.
- **Assistente fiscal:** comercializáveis, aptos e pendentes; filtros sem NCM, sem origem, sem perfil, perfil sem regra e CEST
  inválido; abas diagnóstico, perfis base, parametrização em lote e confirmação.
- **Fluxo de caixa:** entradas e saídas realizadas e previstas, por vencimento; abas série diária, a receber, a pagar e últimos
  movimentos; antecipados em aberto no banco.
- **Pedido:** filial, data, vendedor, canal de venda, previsão de entrega, natureza, região e campanha; cliente; tabela, condição e
  forma; rodapé com os totais.
- **Menu lateral** por módulo, com favoritos, e busca de telas (Ctrl+K) no topo: já previstos (dec. 440).

### Feito sem objeção (vídeos)
5. **Prontidão fiscal** (dec. 499): também "grupo tributário sem regra para a venda" (etapa 5); o relatório mostra no topo quantos
   estão prontos e quantos têm cada pendência, e um clique filtra por ela (`02_produtos.md`).
6. **Forma de pagamento por empresa:** `FormaPagamentoEmpresa`, com a forma ativa ou não na empresa e a conta sugerida dela. A conta
   única na forma não servia: cada empresa tem as suas contas (`03_financeiro.md`, tarefa 1.15).
7. **Painel de sugestão de compra** (dec. 502): no topo, o valor da sugestão pelo último custo (para quem vê custo) e quantos itens
   estão no ponto de pedido; exporta para Excel, para mandar ao fornecedor (`06_compras.md`).
8. **Produtos parecidos:** relatório de possíveis duplicados (descrição parecida, pelo `pg_trgm`, com a mesma marca ou o mesmo NCM),
   na implantação da piloto e na conferência das demais empresas, quando os catálogos se juntam; o usuário decide, nada é unido
   sozinho (`02_produtos.md`, `13_implantacao.md`).
9. **Roteiro da empresa na tela** (etapa 10): o que falta configurar em cada empresa antes de ligar os módulos (configuração fiscal,
   contas e caixas, formas de pagamento, parâmetros, usuários e módulos), com o que já está pronto marcado (`13_implantacao.md`,
   tarefa 10.1).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 499 | Prontidão fiscal do cadastro | Sim: indicador "pronto para nota" e relatório Pendências fiscais desde a etapa 1, com a tabela NCM oficial; IE na consulta da SEFAZ na etapa 5 | `02_produtos.md`, `01_cadastro_pessoas.md`, `07_fiscal.md`, `arquitetura.md` |
| 500 | XMLs das notas do emissor atual | Não: fica como está (dec. 297) | — |
| 501 | App de força de vendas | Sim: funciona sem sinal e registra a visita com hora e localização; continua na etapa 11 | `04_vendas.md`, `arquitetura.md` |
| 502 | Painel de sugestão de compra | Colunas: saldo em estoque, reservado, em pedidos, comprado a chegar, saldo futuro, média de vendas do período e sugestão de compra | `06_compras.md` |
| 503 | Inventário rotativo programado | Sim: lista semanal pela curva ABC e acurácia do estoque, na etapa 8 | `05_estoque.md`, `parametros.md`, `rotinas.md` |
| 504 | Saldo flex do vendedor | Não implementar | `CLAUDE.md`, `04_vendas.md` |
| 505 | Cashback para clientes | Não precisa | `CLAUDE.md`, `04_vendas.md` |
| 506 | Média de vendas da sugestão de compra | Só os dias com estoque | `06_compras.md` |
| 507 | Sócios em comum | Sim: sócios guardados pela consulta do CNPJ e aviso no cadastro e na liberação de crédito, desde a etapa 1 | `01_cadastro_pessoas.md`, `04_vendas.md` |

## Respostas (2026-11-22)
- **499** OK. **500** fica como está. **501** perfeito. **503** OK. **504** não implementar saldo flex. **505** não precisa.
- **506** só os dias com estoque, como proposto. **507** sim.
- **502:** criar o painel de sugestão de compra com a análise do saldo: saldo em estoque − reservado − itens em pedidos + itens
  comprados que não chegaram = **saldo futuro**; depois, a coluna da média de vendas do período selecionado e a coluna da sugestão de
  compra. (A resposta diz "painel de sugestão de venda"; pelas colunas, entendido como o painel de sugestão de compra.)

## Perguntas feitas (506 e 507)

**506.** **Média de vendas do painel de sugestão de compra:** conto todos os dias do período selecionado ou só os dias em que o
produto tinha estoque? Contando todos, o produto que faltou parece vender menos e recebe sugestão menor. Recomendo só os dias com
estoque.

**507.** **Sócios em comum:** a consulta do CNPJ (BrasilAPI, já usada) traz o quadro de sócios, e o Manto mostra os sócios no
cliente. Proposta: guardar os sócios de cada cliente e avisar, no cadastro e na liberação de crédito, quando ele tem sócio em comum
com outro cliente — principalmente bloqueado, em atraso ou de grupo econômico —, sugerindo o grupo. Pega quem abre outro CNPJ para
comprar a prazo. Recomendo, na etapa 1.

## Perguntas feitas (499 a 505)

**499.** **Prontidão fiscal do cadastro, antes da etapa 5:** hoje o cadastro do cliente e do produto só é conferido na hora de
transmitir a nota (dec. 471, etapa 5). Proposta: desde a etapa 1, cada produto e cada cliente mostra se está **pronto para nota**, e
um relatório lista o que falta — produto: NCM existente na tabela oficial (hoje só o formato), CEST quando o NCM exige, origem,
unidade e grupo tributário (etapa 5); cliente: IE no formato da UF e indicador de IE, município pelo IBGE, CEP e endereço completos,
e-mail para o XML. Na etapa 5, a IE também é conferida na consulta de cadastro da SEFAZ, se a API fiscal oferecer. Não bloqueia a
venda antes da etapa 5; o cadastro chega limpo à primeira nota. Recomendo.

**500.** **XMLs das notas do emissor atual:** até a etapa 5, as notas continuam digitadas no emissor atual (dec. 297). Proposta:
importar no App os XMLs dessas notas (arquivo compactado por período, exportado do emissor) para (a) ligar cada nota ao seu pedido
(chave de acesso no pedido, útil nas devoluções); (b) listar as divergências: pedido faturado sem nota, nota sem pedido, cliente,
quantidade ou valor diferentes; e (c) na implantação, conferir NCM, CEST, código de barras e origem dos produtos e IE e endereço dos
clientes com as notas dos últimos 12 meses. Nada é gravado no cadastro sem conferência. O emissor atual exporta os XMLs por
período? Recomendo, na etapa 1.

**501.** **App de força de vendas (tarefa 11.2), sem sinal e com registro de visita:** no interior, o representante fica sem sinal.
Proposta para o app: funciona sem internet, como o app do motorista (catálogo, preço da tabela do cliente, limite, títulos em aberto
e histórico baixados no início do dia; o pedido fica no aparelho e é enviado quando o sinal volta, e o App confere crédito, estoque
e preço ao receber); e registro de visita com hora e localização (check-in), que aparece no painel de cobertura junto às visitas
planejadas. Continua na etapa 11, salvo se quiser antecipar. Recomendo.

**502.** **Ruptura na sugestão de compra (etapa 6):** a venda média diária da sugestão conta todos os dias do período; o produto que
ficou sem estoque parece vender menos e recebe sugestão menor. Proposta: venda média só dos dias com saldo; mostrar os dias em
ruptura no período e a venda estimada perdida (venda média × dias sem saldo), ao lado das vendas perdidas registradas (dec. 486); e
o nível de atendimento (quantidade atendida ÷ quantidade pedida) no painel. Recomendo.

**503.** **Inventário rotativo programado (etapa 8):** hoje o rotativo existe, mas os itens são escolhidos à mão. Proposta: o
sistema monta a lista de contagem da semana pela curva ABC (ex.: A a cada 30 dias, B a cada 90, C a cada 180, em parâmetros) e mostra
a acurácia do estoque (itens contados sem diferença ÷ itens contados). Recomendo.

**504.** **Saldo flex do vendedor:** alguns sistemas (o Manto inclusive) dão ao vendedor uma conta de margem: vender acima do preço
gera saldo, e o saldo paga descontos além do limite, sem pedir liberação. Hoje temos o desconto máximo de vendedor e de gerente em
cascata, com liberação. Quer o saldo flex? Recomendo não por ora; se quiser, entra nas políticas comerciais da etapa 7.

**505.** **Cashback para clientes:** parte do valor faturado vira crédito do cliente para a próxima compra, com validade e estorno na
devolução. Quer? Recomendo não: no B2B, faixas de quantidade, promoções e campanhas de bonificação já cumprem esse papel; se quiser,
usaria o crédito do cliente (dec. 374).
