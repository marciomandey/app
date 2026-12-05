# Especificação — Licitações e vendas ao governo (app `licitacoes`)

**App Django:** `licitacoes` · **Etapas:** 2

Módulo próprio (decisão 2026-11-15) para as vendas ao setor público: empresas habilitadas e seus documentos, acompanhamento de
dispensas, três painéis — **Painel de cotação** (Mapa de Cotação, pelo código do item do governo da Bahia), **Dispensas ativas** e
**Resultados** (de onde se gera o pedido de venda) — e contratos e atas. Movimentos por empresa (`EmpresaModel`).
O pedido de venda continua em `04_vendas.md`; este módulo cuida do que vem antes (disputa) e do que amarra depois (contrato e saldo).

## 1. Empresas ativas para licitação
`EmpresaLicitacao` (1 para 1 com `Empresa`):
| Campo | Regra |
| --- | --- |
| ativa_para_licitacao | só empresas marcadas aparecem no módulo e podem participar de oportunidades |
| porte | ME, EPP, demais (usado em benefícios de desempate) |
| representante_legal | nome, CPF, cargo; quem assina propostas e contratos |
| registros cadastrais | lista: nome do cadastro (ex.: cadastro de fornecedores do Estado), número, validade |
| dados para proposta | banco, agência e conta para pagamento; e-mail e telefone de contato; validade padrão da proposta (dias) |
| observações | texto |

### Documentos da empresa (certidões, contratos e habilitação)
Cada empresa ativa tem a sua pasta, com o mesmo componente de arquivos das pessoas: nome do arquivo, descrição, data de inserção,
**data de validade** e **dias de antecedência do aviso** (padrão 10); PDF e imagens; arquivos privados.
- Exemplos: Cartão CNPJ, contrato social e alterações, CND Federal, CND Estadual, CND Municipal, CRF do FGTS, CNDT (trabalhista),
  alvará, atestados de capacidade técnica, balanço, procurações.
- Situação por cores (válido, vence em breve, vencido, sem validade) e aviso na central de notificações.
- **Kit de habilitação:** selecionar documentos e baixar todos de uma vez (.zip) para enviar numa disputa; o sistema avisa se
  algum estiver vencido ou vencer antes da data da sessão.
- Visão geral: uma tabela **empresas × documentos**, mostrando de relance qual empresa está com a habilitação em dia.

## 2. Dispensas (PCEs do Comprasnet.BA) e outras licitações

A dispensa entra no sistema **no mesmo formato da planilha diária de dispensas** que o dono já gera a partir do painel do
fornecedor e do Comprasnet.BA (uma linha por item):

| Coluna da planilha | Campo no sistema |
| --- | --- |
| Nº do PCE | `Dispensa.numero_pce` (identifica a dispensa; único) |
| Data da Disputa | `data_disputa` |
| Período | `periodo` (horário da disputa) |
| Órgão | `orgao` (texto) |
| Unidade | `unidade` (texto) |
| Prazo de Entrega | `prazo_entrega` |
| Cidade | `cidade` |
| Nro | `DispensaItem.numero` (número do item na dispensa) |
| Descrição Resumida | `DispensaItem.descricao` |
| **COD ITEM** | `DispensaItem.codigo_item` — **código do item do governo da Bahia** (formato `00.00.00.00000000-0`); liga o item à cotação |
| UF | `DispensaItem.unidade_fornecimento` (unidade de medida do governo) |
| Qtde | `DispensaItem.quantidade` |
| Link | `link` (página da dispensa no Comprasnet.BA) |

Campos acrescentados pelo sistema: empresa participante (uma das empresas ativas para licitação), responsável, situação
(Nova, Em análise, Vamos participar, Não vamos participar, Proposta enviada, Em disputa, Encerrada), cliente vinculado
(`Pessoa` do órgão/unidade, ver 3.3), anexos e histórico.

**Entrada das dispensas (decisão do dono em 2026-11-16):** o App **não acessa o portal**. A coleta continua sendo feita por uma
**rotina no Claude para Windows**, no navegador do próprio usuário (já logado no painel do fornecedor), que gera a planilha diária.
O App recebe o resultado dessa rotina:
- **Importação da planilha diária** (`dispensas_DD-MM-AAAA.xlsx`), nas colunas acima, por uma tela de envio do arquivo (`licitacoes.importar_planilhas`).
- PCE já existente é atualizado; item novo é acrescentado; nada é duplicado. Linhas com erro são listadas e não são gravadas.
- Cada importação fica registrada (quem, quando, arquivo, quantas PCEs e itens novos e atualizados).
- Cadastro manual de uma PCE também é possível.

Outras modalidades (pregão, cotação eletrônica de outros portais) usam o mesmo cadastro, com o campo modalidade e número próprios.

## 3. Painéis

### 3.1 Painel de cotação — "Mapa de Cotação"
Base de custos por **código do item do governo da Bahia**, no layout da planilha "Mapa de Cotação" enviada pelo dono em 2026-11-16
(análise em `docs/levantamento/02_mapa_de_cotacao.md`). **A mesma cotação vale para todas as empresas** (decisão 88).

`ItemGoverno` (`CompartilhadoModel`): codigo_item (formato `00.00.00.00000000-0`; único), descricao (coluna ITEM), unidade de
fornecimento, produto e embalagem nossos (vínculo opcional, usado para gerar o pedido), ativo.

`CotacaoItem` (`CompartilhadoModel`) — uma linha da planilha:
| Coluna da planilha | Campo | Regra |
| --- | --- | --- |
| COD | item_governo | obrigatório |
| VALOR | valor | preço de compra **da caixa/embalagem** cotada; Decimal(15,4); > 0 |
| IPI | ipi_percentual | opcional; vazio = 0 |
| ICMS | icms_percentual | **obrigatório** (alíquota de ICMS da compra: 20,5 dentro da Bahia; 4, 7 ou 12 de fora) |
| UF | uf_fornecedor | **obrigatória**; sugerida pela `Pessoa` fornecedora vinculada; a diferença de ICMS só entra quando não é BA (dec. 539) |
| FRETE | frete | opcional; valor em R$ por caixa/embalagem; vazio = 0 |
| CX | quantidade_por_caixa | obrigatório; > 0; quantas unidades vêm na caixa cotada (1 = preço já é da unidade) |
| CUSTO+IPI | custo_com_ipi | **calculado**, só leitura |
| CUSTO+IMP | custo_com_impostos | **calculado**, só leitura |
| CUSTO T | **custo_total** | **calculado**, só leitura; é o **custo unitário final** e o "preço da cotação" usado nas dispensas ativas |
| MARCA | marca | texto |
| MODELO | modelo | texto (aceita números e letras) |
| FORNECEDOR | fornecedor_nome | texto, com sugestão dos nomes já usados (inclui marketplaces); vínculo opcional com uma `Pessoa` fornecedora |
| DATA | data_cotacao | obrigatória; não pode ser futura |
| — | validade, observação, usuário | acrescentados pelo sistema |

**Cálculo (o mesmo da planilha), feito num único service e nunca digitado:**
```
custo_com_ipi      = valor × (1 + ipi_percentual ÷ 100)
custo_com_impostos = custo_com_ipi × (1 + (aliquota_interna − icms_percentual) × fator_icms ÷ 100)   # só de fora da Bahia
custo_com_impostos = custo_com_ipi                                                          # fornecedor da Bahia
custo_total        = (custo_com_impostos + frete) ÷ quantidade_por_caixa
```
- `aliquota_interna` (parâmetro `aliquota_icms_bahia`) = **20,5**: é a alíquota de **ICMS da Bahia**, que **pode mudar**. `fator_icms` (parâmetro `fator_desconto_icms`) = **0,8**: é o **desconto para
  pagamento do ICMS** (paga-se 80% da diferença). Os dois ficam em parâmetros gerais (`aliquota_icms_bahia` e `fator_desconto_icms`), com histórico de alteração, e não fixos no
  código. Compra com ICMS de 20,5 não tem acréscimo; de fora da Bahia com 4, 7 ou 12, acresce a diferença × 0,8; **compra dentro
  da Bahia nunca acresce** (dec. 539), mesmo com ICMS menor (ex.: indústria baiana que vende a 7% para empresa do Simples).
- Alterar esses parâmetros exige a permissão `core.alterar_parametros`, entra na auditoria e vale só para cotações novas.
- Exemplo da planilha (fornecedor de fora da Bahia): valor 19,77; IPI 9,75; ICMS 7; caixa com 1 → custo com IPI 21,6976; com impostos 24,0409; custo total 24,0409.
- Valores calculados guardados com 4 casas; a cotação grava os parâmetros usados, para o histórico não mudar se o parâmetro mudar.

Como funciona:
- **Tela em grade, como a planilha:** uma linha por item do governo, com as colunas acima; ordenação e filtro em todas as colunas;
  digitação direto na linha; os três custos recalculam ao digitar.
- **Digitação rápida pelo código do item:** digita-se o COD, o sistema mostra a descrição e a última cotação e grava a nova.
- **Histórico:** salvar uma cotação nova não apaga a anterior; a **vigente** é a mais recente dentro da validade. Histórico por item,
  com a evolução do custo e do fornecedor.
- **Validade de 15 dias, parametrizável** (decisão 96, revista em 2026-11-16): a cotação vale por N dias a partir da data em que foi
  feita; N vem do parâmetro geral `validade_cotacao_dias` (padrão **15**). A data de vencimento é gravada na cotação, então mudar o
  parâmetro vale só para as cotações novas. Depois do vencimento aparece como **vencida**:
  continua visível como referência, destacada, mas o item volta para a lista "a cotar" e a dispensa não usa o preço sem uma
  nova cotação ou uma confirmação expressa ("manter o preço"), que fica registrada.
- **Lista "a cotar":** itens das dispensas ativas sem cotação vigente, ordenados pela disputa mais próxima.
- **Os dados são lançados pelo usuário no próprio sistema** (decisão do dono em 2026-11-16): a planilha serviu para entender a
  lógica e **não haverá carga nem importação dela**. O item do governo é criado na primeira vez em que aparece numa dispensa ou
  em que alguém lança uma cotação para o seu código.
- As validações que a planilha não tinha valem na digitação: código no formato certo e sem repetição, ICMS e caixa obrigatórios,
  data válida e não futura.
- Exportação para Excel no mesmo layout.
- Ver e editar custos exige a opção "vê custo" e a permissão `licitacoes.cotar`.

### 3.2 Dispensas ativas
As dispensas ainda não encerradas, **uma linha por item, nas mesmas colunas da planilha** (seção 2), mais três colunas:

| Coluna acrescentada | Regra |
| --- | --- |
| **Preço da cotação** | **custo total (CUSTO T)** da cotação vigente do COD ITEM no painel de cotação; sem cotação = célula destacada |
| **Margem (%)** | **percentual aplicado sobre o preço da cotação** (decisão 87); padrão de **15%** (parâmetro `margem_padrao_licitacao`), editável por dispensa e por item |
| **Valor para participar** | preço da cotação × (1 + margem ÷ 100), unitário e total (× Qtde); editável |

- Exemplo: cotação de R$ 100,00 com margem de 20% → valor para participar de R$ 120,00.
- Filtros e ordenação por data da disputa, órgão, cidade, COD ITEM, situação, "com cotação / sem cotação". Agrupamento por PCE.
- Marcar em lote "vamos participar" / "não vamos participar"; escolher a empresa participante.
- **"Atualizar cotações"** recarrega os preços vigentes enquanto a proposta não foi enviada; depois de enviada, os valores ficam
  congelados na dispensa.
- Valor para participar abaixo do preço da cotação exige `licitacoes.liberar_preco`.
- Exporta a lista (com as três colunas) para Excel, no mesmo layout da planilha, e gera a proposta em PDF por dispensa, que pode ser
  **assinada com o certificado digital** da empresa ou do representante legal antes do envio (dec. 524, `11_configuracoes.md`).
- Dispensa cuja data de disputa passou sai das ativas e vai para **Resultados**.
- Preço da cotação e margem só para usuários com "vê custo" e "vê margem".

### 3.3 Resultados (painel novo)
Mostra **somente o que ganhamos** (decisão do dono em 2026-11-16): não se registram itens perdidos, vencedor nem motivo de perda.
É daqui que se **gera o pedido de venda**.

| Coluna | Regra |
| --- | --- |
| Dados da dispensa e do item | Nº do PCE, data da disputa, órgão, unidade, cidade, prazo de entrega, Nro, descrição, COD ITEM, Qtde, link |
| Empresa vencedora | qual das nossas empresas ganhou o item |
| Valor com que participamos | vindo das dispensas ativas |
| **Valor ganho** | valor unitário final do item |
| Origem do registro | Importação ou Manual |
| Pedido de venda | número do pedido gerado, com link; vazio = ainda sem pedido |

**Entrada dos resultados (decisão do dono em 2026-11-16): rotina no Claude para Windows + importação**
O App não consulta o portal. A consulta dos resultados é feita pela rotina do Claude no Windows, no navegador do usuário,
na página pública `https://www.comprasnet.ba.gov.br/inter/system/CompraEletronica/ResultadoFiltro.asp` (ex.: PCE `11.228.2026.0146`).
O App dá o apoio dos dois lados:

1. **Lista "PCEs aguardando resultado":** todas as PCEs cadastradas cuja disputa terminou **há pelo menos 1 hora** (`horas_aguardando_resultado`) e que
   ainda não têm resultado. A tela exporta essa lista (número da PCE e link), para a rotina saber o que consultar.
2. **Importação da planilha de resultados** gerada pela rotina, com **somente os itens ganhos pelas nossas empresas**:

   | Coluna | Conteúdo |
   | --- | --- |
   | Nº do PCE | identifica a dispensa (precisa existir no sistema) |
   | Nro | número do item na dispensa |
   | COD ITEM | conferência com o item cadastrado |
   | CNPJ vencedor | precisa ser de uma das empresas ativas para licitação |
   | Valor ganho | valor unitário final |
   | Data do resultado | opcional |

   Além dela, uma lista simples das **PCEs consultadas** (para o sistema saber que a PCE já teve resultado, mesmo sem ganho).
   *O layout final será ajustado quando a rotina de resultados for criada, a partir de um exemplo da página.*
3. **Regras da importação:** não registra a mesma vitória duas vezes; PCE ou item inexistente, CNPJ que não é nosso e valor inválido
   são apontados por linha e não são gravados; cada importação fica em log.
4. **Encerramento:** PCE consultada e sem item ganho é encerrada como "sem ganho". PCE sem nenhum resultado **1 dia depois da disputa
   (D+1, `dias_espera_resultado`)** também é encerrada como "sem ganho" e sai da lista de espera; pode ser reaberta se um resultado chegar depois.
5. Itens novos em Resultados geram aviso na central de notificações ("ganhamos X itens; gerar pedido").
6. **Registro manual** de um item ganho continua disponível.

**Sobre a rotina de coleta (fica fora do App)**
- É uma rotina do Claude no computador do usuário, como a que já gera a planilha diária de dispensas. Ela não faz parte do
  código do App e não roda no servidor; por isso o App não guarda senha do portal nem faz acesso automatizado a ele.
- Entrega prevista: duas planilhas por dia (dispensas novas; resultados), importadas nas telas acima.
- **Evolução possível:** o App expõe um ponto de entrada pela API (com token próprio) para a rotina enviar os dados direto,
  sem o passo manual de importar o arquivo. Só depois de a importação por planilha estar funcionando.

**Botão "Gerar pedido de venda"** nos itens ganhos de uma dispensa (um pedido por dispensa e empresa):
- **cliente e endereço de entrega** vêm do vínculo do órgão e da unidade (`VinculoOrgao`, abaixo); na primeira vez, o usuário
  escolhe os dois e o sistema **lembra o vínculo** para as próximas dispensas;
- itens = o produto e a embalagem ligados ao COD ITEM (`ItemGoverno`); item sem vínculo pede o vínculo antes de gerar;
- preço = valor ganho; quantidade convertida para a nossa embalagem; empresa = a vencedora; conta de receita = **Vendas licitações**
  (`categoria_financeira_licitacao`, dec. 342);
- dados de governo do pedido preenchidos (PCE, órgão, unidade, modalidade, prazo de entrega, cidade, link);
- **Etapa 2:** gera um **pedido de venda em Rascunho**, que segue o fluxo da etapa 1 (aprovação e faturamento gerencial, `04_vendas.md`, seção 0); categoria e canal vêm sempre dos parâmetros `fluxo_licitacao_categoria` e
  `fluxo_licitacao_canal` (dec. 498).
- o pedido nasce como rascunho no módulo de vendas e segue o fluxo normal (estoque, bloqueios, faturamento). O preço ganho
  fica **travado**, sem desconto manual (dec. 466), e não passa pelo bloqueio de margem, mas fica registrado; se o custo subir e a
  margem ficar abaixo da mínima antes da entrega, a equipe de licitações recebe aviso. A comissão desse pedido sai do **lucro da
  venda**, depois do frete e das despesas, que o usuário **lança no pedido** (aba Governo, dec. 483) para o cálculo sair certo; a
  margem do pedido e o aviso de margem usam os mesmos valores (`09_comissoes.md`, dec. 475). Ligado ao empenho, também não passa pelo bloqueio de crédito, limitado
  ao saldo do empenho (dec. 298).
- Um item não gera dois pedidos; cancelar o pedido libera o item para gerar de novo.
- Também é possível gerar o **contrato ou empenho** (seção 5) quando o órgão formaliza assim.

**Vínculo de órgão, cliente e endereço de entrega** — `VinculoOrgao` (`CompartilhadoModel`)
| Campo | Regra |
| --- | --- |
| orgao | texto do órgão, como vem na dispensa |
| unidade | texto da unidade, como vem na dispensa |
| cliente | FK Pessoa (papel Cliente) — o **órgão** é o cliente |
| endereco_entrega | FK Endereco **dentro desse cliente** — a **unidade** corresponde a um endereço de entrega do cliente |

- Dois níveis: o **órgão** aponta para o cliente; cada **unidade** do órgão aponta para um **endereço de entrega** desse cliente.
  Um mesmo cliente pode ter várias unidades, cada uma com o seu endereço. Único por (órgão, unidade).
- Na primeira vez: escolhe-se o cliente (ou cadastra-se) e, dentro dele, o endereço. Se o endereço ainda não existir, ele é criado
  ali mesmo, já com o campo **Local** preenchido com o nome da unidade e a **cidade** da dispensa; o link do Maps e o contato da
  unidade podem ser informados no mesmo momento.
- Se o órgão já tiver cliente vinculado e só a unidade for nova, o sistema já traz o cliente e pede apenas o endereço.
- O endereço escolhido tem de pertencer ao cliente; endereço de outra pessoa é rejeitado.
- O pedido gerado sai com esse **endereço de entrega** e, se houver, o contato ligado ao endereço. A rota do pedido segue o cadastro do cliente.
- Tela de manutenção dos vínculos (corrigir, trocar endereço, inativar). Alterar um vínculo vale para os próximos pedidos e não muda os já gerados.

Filtros: sem pedido / com pedido, empresa, órgão, cidade, período. Indicadores: valor ganho por período, empresa, órgão e COD ITEM;
margem realizada (valor ganho × custo da cotação); dispensas participadas × com ganho.

## 4. Depois do resultado
O que foi ganho aparece em **Resultados** (3.3), pela importação da planilha de resultados ou por registro manual, e de lá vira pedido de venda.
Dispensas sem ganho apenas saem das ativas; nada mais é registrado sobre elas.

## 5. Contratos e atas
| Model | Campos |
| --- | --- |
| ContratoPublico | empresa, órgão, tipo (Contrato, Ata de registro de preço, Empenho avulso), número, processo, dispensa de origem, objeto, vigência (início e fim), valor total, gestor/fiscal do contrato, situação (Vigente, Encerrado, Rescindido), anexos |
| ContratoItem | produto, embalagem, quantidade contratada, preço unitário, **quantidade consumida**, saldo |
| Empenho | contrato, número, data, valor empenhado, saldo |
| Aditivo | contrato, tipo (prazo, valor, quantidade, reajuste), data, novos valores |

- **Cada pedido de venda ligado ao contrato consome o saldo** do item e do empenho; pedido acima do saldo é bloqueado.
- O preço do pedido vem do contrato e não pode ser alterado sem permissão.
- Avisos na central: contrato a vencer (antecedência configurável), saldo baixo de item ou de empenho, empenho sem entrega.
- Relatórios: saldo por contrato e por órgão, entregas realizadas, valores a faturar, contratos por vencimento.

## 6. Telas
- Empresas ativas para licitação: dados, registros, documentos e visão empresas × documentos.
- **Painel de cotação**, **Dispensas ativas** e **Resultados** (seção 3); detalhe da dispensa com anexos e histórico; importação das planilhas.
- Contratos e atas, com itens, empenhos, aditivos, pedidos vinculados e saldo.
- Acesso por permissão (`licitacoes.*`) e pelas empresas liberadas para o usuário.

## 7. Testes obrigatórios
- Empresa não marcada como ativa para licitação não aparece no módulo nem pode participar de oportunidade.
- Documento com validade exige dias de antecedência; vencido aparece na central; o kit avisa documento vencido ou que vence antes da sessão.
- Código do item do governo duplicado é rejeitado; cotação nova mantém o histórico; a vigente é a mais recente dentro da validade.
- Valor para participar = preço da cotação × (1 + margem ÷ 100); margem do item prevalece sobre a da dispensa.
- Importar a planilha de dispensas duas vezes não duplica PCE nem item; COD ITEM fora do formato é apontado como erro.
- A cotação é única: aparece igual para qualquer empresa.
- Custos calculados conferem com a planilha (ex.: 19,77 / IPI 9,75 / ICMS 7 / caixa 1, fornecedor de fora da Bahia → 24,0409);
  ICMS 20,5 não acresce; fornecedor da Bahia nunca acresce (dec. 539); frete entra antes de dividir pela caixa.
- Cotação sem ICMS, com caixa zero ou com data futura é rejeitada; custos não podem ser digitados.
- Cotação vale pelo número de dias do parâmetro (padrão 15); vencida, o item volta para "a cotar" e a dispensa exige nova cotação ou confirmação.
- Mudar o parâmetro de validade não altera o vencimento das cotações já gravadas.
- Mudar o parâmetro da alíquota não altera cotações já gravadas.
- Importação de resultados: grava só itens ganhos por CNPJ das nossas empresas; não duplica; PCE ou item inexistente e CNPJ de terceiros são rejeitados por linha.
- PCE só entra na lista "aguardando resultado" 1 hora depois do término; sem resultado em D+1, é encerrada como "sem ganho" e pode ser reaberta.
- Dispensa nova nasce com margem de 15% (valor do parâmetro).
- Resultados não exibe nem guarda itens perdidos.
- Vínculo: órgão novo pede cliente e endereço; unidade nova de órgão já vinculado pede só o endereço; endereço de outro cliente é rejeitado; o pedido sai com o endereço de entrega do vínculo; mudar o vínculo não altera pedidos já gerados.
- Gerar pedido: usa o valor ganho, o cliente vinculado ao órgão e o produto do COD ITEM; item sem produto vinculado não gera; item não gera dois pedidos; cancelar o pedido libera o item.
- Item sem cotação ou com cotação vencida impede marcar a dispensa como pronta sem liberação.
- Depois de enviada a proposta, mudar a cotação no painel não altera os preços da dispensa.
- Valor para participar abaixo do preço da cotação exige permissão.
- Importação da planilha de dispensas lista os erros por linha e não grava linha inválida.
- Dispensas ativas mostram só as empresas liberadas para o usuário; custo e margem só para quem tem as opções marcadas.
- Dispensa ganha pode gerar contrato ou empenho com os itens e preços vencedores.
- Pedido ligado ao contrato consome o saldo; acima do saldo é bloqueado; cancelar o pedido devolve o saldo.
- Aditivo de quantidade aumenta o saldo; contrato vencido não aceita novo pedido.
- Isolamento entre empresas.

## 8. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
