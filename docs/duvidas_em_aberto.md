# Dúvidas em aberto

Tudo o que ainda falta definir, separado por quem responde. Ao responder, registre em `docs/decisoes.md`, atualize a
especificação e retire a linha daqui. Valores de parâmetros marcados como "sugerido" estão em `docs/parametros.md`.

## Para o contador
E-mail com estas dúvidas, por prazo, preparado em 2026-11-29 (dec. 549).

| Dúvida | Onde | Até |
| --- | --- | --- |
| Venda a consumidor final de outro estado pelo Simples (marketplaces): CFOP, CSOSN, diferencial de alíquota e partilha | 07, 15 (dec. 331) | Etapa 7 (tarefa 7.9) |
| Vencimento do DAE da antecipação parcial do ICMS (empresa credenciada: dia 25 do mês seguinte?) | 06, parâmetros | Tarefa 1.32 |
| Depreciação: as empresas não lançam (dec. 341); o contador quer lançar? As contas ficam inativas | 16 | Antes da etapa 9 |
| Retenção de 10% sobre lucros acima de R$ 50 mil por mês por sócio (Lei 15.270/2025) vale para as empresas do Simples? | 03, 16 | Antes da virada |
| Bonificação recebida de fornecedor entrando com custo zero: tratamento contábil confirmado? | 05, 06 (dec. 261) | Etapa 1 (tarefa 1.32) |
| Quem valida as regras tributárias: contador interno ou externo? | 07 | Etapa 5 |
| Em quais vendas o pedido pode ficar só com o documento gerencial, sem NF-e ou NFC-e (dec. 511 e 535) | 04, 07 | Etapa 5 |
| Naturezas de operação (dec. 525): CFOP, contabilização e tratamento no Simples do simples faturamento, remessa de entrega futura, demonstração, comodato, remessa de bem, complementar e ajuste; quando uma natureza pode dispensar a nota | 07 | Etapa 5 (tarefa 5.10) |
| CFOP e tributação de bonificação, devolução e transferência entre empresas | 07 | Etapa 5 |
| Dados de processo que precisam sair na nota fiscal, além da nota de empenho e do contrato, que vão nos campos próprios (dec. 538) | 04, 07 | Etapa 5 |
| Limite de valor da NFC-e sem identificação do consumidor | 07, parâmetros | Etapa 5 |
| Prazos de cancelamento da NF-e e da NFC-e na Bahia e o caminho depois do prazo (nota de entrada de estorno ou devolução) | 07, parâmetros | Etapa 5 |
| Retenções sobre frete (autônomo ou TAC: INSS, SEST/SENAT, IR; CIOT e piso mínimo, regras de 2026) e sobre comissão — hoje sem retenção | 08, 09 (dec. 263, 264) | Antes da etapa 4 |
| MDF-e: quem emite quando o frete é terceirizado (o MDF-e é exigido nas entregas com a frota própria, dec. 536) | 07, 08 | Tarefa 4.10 |
| Há garantia contratual ou retenção de impostos nos pagamentos dos órgãos públicos? | 12 | Etapa 2 |
| Transferência × venda entre as empresas: como documentar cada caso (dec. 463) | 05, 07 | Etapa 5 |
| Vendas a órgãos do governo da Bahia: a isenção do Convênio ICMS 26/2003 (desconto no preço do imposto dispensado, indicado na nota) vale para as empresas do Simples? (levantamento 28) | 07, 12 | Etapa 2 |

## Para o dono
| Dúvida | Onde | Até |
| --- | --- | --- |
| Usuário `deploy`: continua só para o GitHub Actions publicar, sem senha, sem shell e com a chave presa ao comando de publicação (pergunta 572) | arquitetura | Tarefa 0.7 |
| Marketplaces: quais, plataforma do site próprio, integrador (ex.: Bling ou Tiny, dec. 469), uso do Full, estoque compartilhado com o B2B ou reservado (referência: compartilhamento por canal do Manto, levantamento 18), quem separa e despacha | 15 | Etapa 7 |
| Portais além do Comprasnet.BA? Interesse em buscar dispensas automaticamente no futuro? | 12 | Etapa 2 |
| Volume de NF-e e NFC-e por mês de cada empresa, para a proposta de preço da API fiscal (pequeno, dec. 544) | 07 | Tarefa 4.10 |
| Confirmar os valores "sugerido" de `docs/parametros.md` | parâmetros | Tarefa 1.42 (dec. 546) |

## Para a implantação da piloto (Mandey)
| Dúvida | Onde | Até |
| --- | --- | --- |
| Usuários, perfis e opções "vê custo, margem e resultado" de cada um | `docs/permissoes.md` | Tarefa 1.42 |
| Contas bancárias e caixas | 03 | Tarefa 1.42 (dec. 546) |
| Percentual de comissão das vendas de licitação, por empresa (dec. 483) | 09, parâmetros | Tarefa 4.7 |
| Empresas de cada categoria, categorias de cada canal e opções do marcador | 04 | Tarefa 1.42 (dec. 546) |
| Taxas e prazos de crédito por operadora (Inter Granito, Cielo), bandeira e tipo | 03 | Etapa 3 |
| Lista de documentos exigidos nas dispensas da Bahia (kit de habilitação) | 12 | Etapa 2 |

## Para resolver na tarefa de integração
| Dúvida | Onde | Até |
| --- | --- | --- |
| A API do Inter avisa pagamentos (webhook)? Devolve o beneficiário do boleto e o dono da chave Pix antes de pagar? | 03 | Tarefas 3.1 e 3.4 |
| Escolha da API fiscal, com MDF-e (dec. 536) e, de preferência, com a consulta de tributação pelo NCM (candidatas no levantamento 21, dec. 520 e 521) | 07 | Tarefa 4.10 |
| Layout final da planilha de resultados das licitações | 12 | Quando a rotina de resultados no Windows for criada |
