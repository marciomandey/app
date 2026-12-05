# Levantamento 09 — Revisão geral: estamos no caminho certo? (2026-11-18)

Pedido do dono: analisar de novo toda a base, sugerir melhorias e dizer se estamos no caminho certo.
Situação: **respondido em 2026-11-18** (291 a 308).

## Avaliação
**Sim, estamos no caminho certo.** As decisões são coerentes com uma distribuidora B2B do Simples que vende só na Bahia; a stack
(Django + HTMX, mínimo de JavaScript) combina com quem programa em Python; a construção por etapas com uso real e homologação por
blocos reduz o risco; a base tem rastreabilidade (decisão → especificação → tarefa) e catálogos de permissões, parâmetros, rotinas
e estados. **A base está madura para começar a etapa 0.**

Riscos que merecem atenção:
1. **Tamanho da etapa 1:** 40 tarefas, depois das 15 da etapa 0; a piloto só entra em uso no fim. Mitigação: congelar o escopo da
   etapa 1 (pergunta 291) e homologar por blocos (dec. 283).
2. **Digitação dupla:** até a etapa 5, a venda com nota é digitada no App e no emissor atual; até a etapa 3, o boleto é gerado à mão
   no Inter (pergunta 297).
3. **Implantação sem especificação:** a tarefa de importação (hoje 1.41) tinha uma linha; faltam a origem dos dados, os campos, as regras e o plano da
   virada (perguntas 292 a 296 e itens 1 a 3 abaixo).
4. **Volume de decisões (290):** risco de contradição entre documentos. A conferência automática desta revisão (tarefas e decisões
   citadas, permissões, diagramas) achou os itens corrigidos abaixo.

## Corrigido direto
- `05_estoque.md`: o custo médio estava no saldo de cada local e lote, o que daria custos diferentes para o mesmo produto e
  contrariava "custo médio, sem FIFO por lote". Agora o custo médio é **único por produto em cada empresa** (`CustoProduto`), igual
  em todos os locais e lotes; transferência entre locais não muda o custo.
- `estados.md` (título): faltava a volta de Quitado para Aberto quando todas as baixas são estornadas (necessária para a decisão
  290); o ajuste do restante também quita o título parcial (decisão 288).
- `arquitetura.md`: decisões registradas em `docs/decisoes.md`; Docker com redis, worker e beat desde a etapa 1, também no
  desenvolvimento; árvore de `docs/` e `prototipos/` atualizada; NFC-e e pagamentos em lote na tabela de integrações; exemplo de
  branch com a numeração atual.
- Tamanho do servidor: o plano dizia 8 GB e a arquitetura 16 GB. Agora: 8 GB para começar e 16 GB antes da virada (hoje tarefa 1.42).
- Tarefa de importação (hoje 1.41): a importação é desenvolvida com arquivos fictícios no mesmo formato (dado real não entra no desenvolvimento); a carga
  real roda na homologação, pelo `admin`.
- `07_revisao_gerencial.md`: a "tarefa 10.4" citada é da numeração antiga do plano.

## Feito sem objeção ("salvo objeção")
1. **Clientes importados** mantêm limite, situação financeira e carteira do sistema atual (o limite zero vale para cliente novo
   cadastrado no App) e trazem a **data da última venda**, base da carteira e do status comercial.
2. Campo código anterior em pessoas e produtos: **retirado** (dec. 308; o código antigo não é guardado).
3. **Especificação da implantação** (`especificacoes/13_implantacao.md`): ordem da importação, arquivos e campos, validações,
   conferência por amostra, checklist da virada (saldos das contas e do caixa, estoque, títulos em aberto) e plano de volta.
4. **Custos unitários com 6 casas decimais** (hoje 4): o estoque fica na unidade mínima, e item barato vendido em caixa grande perde
   precisão. O `CLAUDE.md` passa a dizer isso (hoje fala só em 2 casas para dinheiro, o que conflita com as especificações).
5. **Arredondamento "meio para cima"** (ROUND_HALF_UP) num helper único; o padrão do Python arredonda diferente e gera centavos de
   diferença.
6. **Rateios:** desconto geral do pedido rateado entre os itens pelo valor (entra no preço líquido, na margem e na comissão); frete e
   despesas da nota de compra rateados pelo valor dos itens (como na NF-e); centavos no item de maior valor.
7. **Admin do Django desligado na produção:** as telas do App fazem a administração; numa emergência, é ligado por variável de
   ambiente e acessado só por túnel SSH.
8. Na etapa 1, até a logística da etapa 4: impressão do pedido para separação **ordenada pela localização** e relatório de **pedidos
   faturados por rota e data** (peso, volume, valor e endereço) para organizar as entregas.
9. **Regime de IBS/CBS por empresa e semestre** (no DAS ou regular) no cadastro da empresa, já no modelo de dados (pergunta 300).
10. Etapa 10: a importação de cada empresa confere duplicados (mesmo CPF/CNPJ, mesmo código de barras) e conflitos de carteira e limite.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 291 | Congelar o escopo da etapa 1 | Escopo continua aberto | — |
| 292 | Exportação do sistema atual | Excel | `13_implantacao.md` |
| 293 | Estoque inicial na virada | Inventário geral com o custo do sistema atual | `13_implantacao.md`, `05_estoque.md` |
| 294 | Pedidos em aberto na virada | Não importar pedidos | `13_implantacao.md` |
| 295 | Virada direta ou em paralelo | Virar direto | `13_implantacao.md` |
| 296 | Quem lança os pedidos dos representantes | O vendedor interno | `04_vendas.md`, `13_implantacao.md` |
| 297 | Emissor atual importa arquivo | Não; a nota continua digitada no emissor até a etapa 5 | `plano_construcao.md` |
| 298 | Empenho dispensa o bloqueio de crédito | Sim | `04_vendas.md`, `12_licitacoes.md` |
| 299 | Desconto de boletos e duplicatas | Não | — |
| 300 | IBS/CBS fora do DAS | Não | `07_fiscal.md` |
| 301 | LGPD | Exportação de dados pessoais só com permissão; sem anonimização; sem aviso no app do motorista | `arquitetura.md`, `01_cadastro_pessoas.md` |
| 302 | Serviço de e-mail | Google Workspace; se não atender, outro serviço indicado | `arquitetura.md` |
| 303 | Testes de navegador (Playwright) | Sim | `arquitetura.md`, `plano_construcao.md` |
| 304 | Guia rápido de uso | Não precisa | — |
| 305 | Código do produto | Pode ser digitado (códigos de fornecedores); em branco, segue a sequência | `02_produtos.md`, `13_implantacao.md` |
| 306 | Produto nos lançamentos | Aceita código do produto, código de barras e SKU | `02_produtos.md` |
| 307 | Início dos códigos automáticos | Parâmetros de início dos códigos de pessoa e de produto (padrão alterado pela 308) | `parametros.md`, `01_cadastro_pessoas.md`, `02_produtos.md` |
| 308 | Padrão dos códigos | 6 dígitos (início em 100001); a importação traz os códigos no padrão; o código antigo não é guardado | `parametros.md`, `01_cadastro_pessoas.md`, `02_produtos.md`, `13_implantacao.md` |

## Pedido do dono (2026-11-18)
O cadastro do produto aceita um **código digitado** (para manter códigos de fornecedores); sem código digitado, segue a sequência.
Nos lançamentos, o produto é encontrado pelo **código, código de barras ou SKU** (decisões 305 e 306).
Em seguida (dec. 307 e 308): os códigos automáticos de pessoa e de produto começam em **100001** (parâmetros), para todos terem
6 dígitos. Na importação, os códigos já vêm nesse padrão nas planilhas, e o código do sistema antigo não é guardado.

## Perguntas feitas (texto original)
291. Congelar o escopo da etapa 1 a partir de agora (ideia nova vai para as etapas seguintes, salvo se impedir a virada)?
292. Qual é o sistema atual da Mandey e como ele exporta os dados (Excel ou CSV, relatórios, acesso ao banco)?
293. Estoque inicial na virada: importar o saldo do sistema atual ou fazer inventário geral na véspera, com o custo do sistema atual?
294. Pedidos em aberto na virada: terminar no sistema atual ou redigitar no App?
295. Virada direta ou alguns dias em paralelo com o sistema atual?
296. Depois da virada, os representantes lançam os pedidos direto no App pelo celular? (O app de força de vendas só vem na etapa 11.)
297. Até a etapa 5, a venda com nota é digitada no App e no emissor atual. O emissor importa pedido ou nota por arquivo (TXT, XML ou
     planilha)? Se importar, o App gera esse arquivo no faturamento.
298. Pedido ligado a empenho dispensa o bloqueio de crédito, já que o empenho garante o pagamento?
299. As empresas descontam (antecipam) boletos ou duplicatas no banco? Se sim, entra a operação de desconto no financeiro (etapa 3).
     (A duplicata escritural, quando chegar às empresas pequenas, afeta principalmente quem negocia recebíveis.)
300. Reforma tributária: alguma empresa vai recolher IBS/CBS fora do DAS (regime regular), para o cliente de Lucro Real ou Presumido
     aproveitar o crédito integral? A próxima janela de opção é março de 2027, valendo no 2º semestre (Resolução CGSN 186/2026).
     Pergunta para o dono e o contador; muda a etapa 5 e a formação de preço.
301. LGPD: exportação de dados pessoais só com permissão e registrada, anonimização de pessoa física a pedido (respeitando os prazos
     fiscais) e aviso de privacidade no app do motorista (GPS e fotos)?
302. Qual serviço o App usa para enviar e-mails (Google Workspace da empresa ou um serviço de envio)? Entra na etapa 0, com SPF,
     DKIM e DMARC no domínio, para os e-mails não caírem no spam.
303. Testes automáticos de navegador (Playwright) nos fluxos principais (pedido, baixa, caixa)? É dependência nova, só de teste, e
     pega erro de tela que o pytest não pega.
304. Guia rápido de uso (uma página por tela principal) junto com cada bloco da etapa 1, para o treinamento?

## Fontes consultadas
- Prazos de opção do Simples e do regime regular de IBS/CBS para 2027: [Portal CPA](https://netcpa.com.br/colunas/cgsn-define-prazos-de-opcao-pelo-simples-nacional-e-pelo-regime-regular-do-ibs-e-da-cbs-para-2027/28202).
- Crédito do comprador B2B de empresa do Simples: [Nota Gateway](https://notagateway.com.br/blog/reforma-tributaria-simples-nacional-b2b/).
- Duplicata escritural (situação em 2026): [Lefosse](https://lefosse.com/noticias/alerta/duplicatas-escriturais-o-que-muda-na-emissao-no-registro-e-na-negociacao-de-recebiveis).
