# Levantamento 18 — Telas do Manto App no teste de 7 dias (2026-11-22)

Pedido do dono: analisar todos os menus e funcionalidades do Manto no teste grátis, criado para a própria empresa, levando para o
nosso App só o que precisamos. Conta de teste sem dados: as telas foram vistas vazias e os formulários abertos sem gravar nada.
Usamos o conceito, não a cópia (termos de uso e vídeos: `17_analise_manto.md`).
Situação: itens 10 a 13 feitos sem objeção; **respondido em 2026-11-23** (508 a 510).

## Visão geral
- **Menu lateral** com 14 módulos e cerca de 230 telas: Dashboard, Cadastros, Vendas, CRM, Canais de Venda, Compras, Produção,
  Estoque, Logística, Financeiro, Fiscal, Conversas, Relatórios e Configurações. Os módulos pagos à parte aparecem marcados (loja B2B,
  TEF, conta digital, importação, produção, saneamento fiscal, API).
- **Tela inicial:** guia de configuração (19 passos em 5 grupos: sua empresa, sua equipe, como você vende, seus dados, sua primeira
  venda), números do mês (vendas, margem bruta, inadimplência, saldo bancário, a receber em 7 dias) e gráficos (vendas, fluxo de
  caixa projetado, 10 produtos e 10 clientes que mais compram, vendas por filial, curva ABC).

## Por módulo
| Módulo | O que tem | No nosso App |
| --- | --- | --- |
| Configuração inicial | Guia com os passos que faltam: dados fiscais da filial, regime, equipe, certificado, tributação pronta, natureza de operação, formas e condições de pagamento, depósito, importação, primeiro cliente, tabela de preço, primeiro produto, saldo inicial, vendedor, primeiro pedido e primeira NF-e | Roteiro da empresa na tela (levantamento 17, item 9) |
| Empresa e filial | Abas: dados gerais; vendas (fluxo do pedido, leitura obrigatória do código de barras na separação e na conferência); estoque (estoque negativo, pedido sem estoque bloqueado ou para aprovação, reserva ao confirmar, método de custo); fiscal (séries e números de NF-e, NFC-e e MDF-e, CSC, natureza padrão e a lista do que falta para emitir); DANFE; sócios e CNAEs; notas destinadas; balança; MDF-e; localização; logo | Igual em grande parte (configuração fiscal e parâmetros por empresa); sócios (dec. 507) |
| Usuários e perfis | Convite por e-mail; acesso web e aos apps por licença; perfil por filial; exceções por usuário; perfil em grade módulo × ação (ver, criar, editar, excluir e ações como confirmar sem estoque, ver margem, liberar inadimplente) | Perfis valem em todas as empresas (decisão do dono); grade: item 13 |
| Carteira e visibilidade | Vendedor vê só a própria carteira; venda para cliente de outra carteira, com a comissão para quem lançou ou para o dono da carteira | Igual (carteira, dono da carteira e divisão da comissão) |
| Parâmetros de preço | Por filial: impostos de saída, despesas, margens mínima, alvo e máxima, custo do capital, venda abaixo do custo (permitir ou não), bloqueio por custo desatualizado | Margem mínima em cascata e formação de preço (tarefa 7.6) |
| Alocação de lote | FEFO, FIFO ou o último que entrou; na confirmação, no faturamento ou na separação; um lote ou vários | FEFO na reserva |
| Cliente | Consulta do CNPJ com indicador de IE deduzido; contatos que recebem notas, boletos e cobrança; transportadora e modalidade de frete padrão; endereços de entrega; localização; financeiro (tabela, limite, grupo econômico, inadimplência só alerta ou bloqueia, dias para considerar inadimplente, compra por requisição); condições e formas; conta corrente; histórico; sócios e CNAEs; arquivos | Igual; requisição de retirada não proposta |
| Produto | Lista "o que falta para vender" (NCM, origem, perfil fiscal, preço) — o incompleto não aparece na venda; logística (pesos, medidas, múltiplo de venda); estoque (lote, série, mínimo, ponto de reposição, máximo, localização, venda por peso); fornecedores com código e prazo; variações; atributos; unidades com fator de estoque e de preço e "sem GTIN"; título e preço por marketplace | Igual (embalagens com preço por empresa; pronto para nota, dec. 499); variações e atributos fora |
| Ajuste em lote, central de preços e limpeza | Edição em grade de preço, preço mínimo, comissão, NCM e situação, com revisão antes de gravar; produtos sem preço com custo e preço em massa; duplicados unificados (soma saldos e move referências, com volta) | Ações em lote (dec. 395); produtos parecidos sem unificar (levantamento 17, item 8) |
| Tabela de preço | Vigência, tabela base com ajuste global em %, filial de origem do custo, ativa e padrão por filial, margem, comissão e desconto padrão | Tabela de preço e regras (tarefa 7.6) |
| Formas e condições | Ativa e padrão por filial; a forma diz o destino do recebível (título aberto, título já baixado ou direto no caixa); condição com entrada, acréscimo, multa, juros, desconto até, valor mínimo da parcela e vencimento em fim de semana | Forma por empresa (levantamento 17, item 6); dia não útil: item 10 |
| Canais, regiões, zonas e marcações | Canal no pedido e nos relatórios; região com comissão, tabela e condição; taxa de entrega por bairro ou CEP; marcações para filtrar pedidos | Canal (dec. 494 a 496); marcação = status 2 (dec. 495); taxa por bairro é tabela de frete (fora do escopo) |
| Pedido de venda | Condição antes dos itens (define preço, crédito e parcelas); lançamento rápido pelo teclado; regra fiscal por item; parcelas e divisão em formas; transporte com frete cobrado e frete de custo; desconto normal ou flex; observações e mensagens fiscais; dados do cliente congelados; rodapé fixo com os totais | Igual (dec. 286, 450 a 452); rodapé fixo: item 12 |
| Faturamento | Fila: a faturar, faturados, NF-e rejeitada e emitida | Painel de expedição e faturar a carga (dec. 255) |
| Requisições de retirada | Cada retirada assinada; no fim do período, as abertas viram um pedido | Não proposto (regra fiscal) |
| Pós-venda e promoções | Devolução a partir do pedido faturado; campanhas (desconto, bonificação, brinde, frete grátis); fidelidade (cashback); saldo flex | Igual nas devoluções e campanhas; cashback e saldo flex fora (dec. 504, 505) |
| Comissões e metas | Regras com escopo, prioridade e vigência; apuração por competência ou por recebimento, bônus por positivação, fechamento que vira conta a pagar; metas com recortes e painel | Igual na essência (`09_comissoes.md`; metas e metas diárias) |
| CRM | Painel da carteira (ativos, frios, dormentes, cobertura geográfica, alertas de check-in fora do local); atividades em lista, agenda e quadro; funil; rotas; auditoria de visitas; mapa; mapa de calor do faturamento por cidade e bairro | Igual na essência (etapa 7; check-in, dec. 501) |
| Canais de venda | Marketplaces direto (Mercado Livre, Amazon, Tray, Nuvemshop, Magalu) ou por hub; loja B2B; PDV com tabela por filial, **Pix dinâmico** que conclui a venda sozinho e venda para retirar depois com estoque de outra filial | Hub na etapa 7; Pix dinâmico: pergunta 509 |
| Compras | Análise de reposição com acompanhamento das compras geradas; pedido; recebimento; NF-e de entrada pelos documentos destinados ou por XML; devoluções | Igual (`06_compras.md`, dec. 502 e 506) |
| Estoque | Saldos, kardex, movimentações, montagem, inventário, lotes, série, quarentena, recall; entre filiais: transferências em duas etapas, **estoque em rede** (o disponível de cada produto em cada filial), conta corrente entre filiais e compartilhamento de estoque por canal | Transferência entre empresas (tarefa 5.5); estoque das outras empresas: pergunta 508; compartilhamento por canal: referência para a dúvida dos marketplaces |
| Logística | WMS (alocação, movimentações, inventário cíclico por endereço, ondas, picking, expedição, conferência, romaneios); TMS (rotas, ocorrências, tabela de frete, acerto, MDF-e); app de entregas com raio do comprovante, GPS ao vivo e aviso ao cliente por WhatsApp pago | Igual sem endereçamento e tabela de frete; aviso por WhatsApp manual (dec. 223) |
| Financeiro e contábil | Contas a receber e a pagar (com importação, linha digitável e Pix copia e cola); fluxo de caixa; conta corrente de clientes; bancos; conciliação por extrato importado; antecipações; régua; boletos e CNAB; conta digital; plano de contas, centros de custo e DRE por competência ou por caixa, por filial e centro de custo | Igual na essência; CNAB, OFX, régua e antecipação fora |
| Fiscal | Assistente fiscal; gestão de XML com envio ao contador; NFS-e; naturezas de operação (estoque, financeiro, custo, CFOPs, bonificação, perfil sugerido, conta contábil, fluxo do pedido); perfis e regras; mensagens; saneamento iMendes; reforma tributária com apuração de IBS e CBS; SPED | Grupo tributário por tipo de operação (`07_fiscal.md`), pronto para nota (dec. 499); SPED e NFS-e fora |
| Relatórios | Cerca de 60 prontos por área, com filtros, subtotais e exportação; **Meus relatórios**: escolher a fonte (pedidos, itens, títulos, clientes, estoque, compras, notas, produtos, kardex), montar arrastando os campos, ver, salvar, compartilhar, favoritar e partir de modelos | Listagens com colunas e filtros salvos e exportação (dec. 319); criador de relatórios: pergunta 510 |
| Conversas | WhatsApp oficial com departamentos, campanhas e painel | Fora (dec. 472) |
| Produção, comércio exterior, assistência técnica | Ordens, estruturas, roteiros; processos de importação; ordens de serviço e RMA | Não se aplicam |

## Usabilidade (o que o dono gostou)
- Menu lateral com favoritos e busca de telas (Ctrl+K); formulários em abas com atalho (Alt+1 a Alt+5 no pedido); rodapé fixo com os
  totais; listas com filtro, colunas e visões salvas; tela inicial com números e gráficos. Já previstos: dec. 319, 439, 440, 443.
- **Lista do que falta**, em português simples, onde um cadastro incompleto vai travar depois (produto, filial, guia inicial): já
  previsto (dec. 499; levantamento 17, item 9).
- **Tela vazia que orienta:** cada lista sem registros diz para que a tela serve e traz o próximo passo (incluir, importar) e o link
  do manual: item 11.
- **Avisos de configuração faltando** dentro da própria tela (ex.: natureza padrão não configurada no pedido): coberto pelo bloqueio
  que explica (dec. 441) e pelo roteiro da empresa.

## Feito sem objeção
10. **Vencimento em dia não útil:** o título que vence em sábado, domingo ou feriado pode ser pago no primeiro dia útil seguinte sem
    atraso; bloqueio por atraso, juros e estorno de comissão contam a partir dele (`03_financeiro.md`, `arquitetura.md` 2.9).
11. **Tela vazia que orienta** (`arquitetura.md` 3.1).
12. **Atalhos e rodapé:** Alt+1 a Alt+9 levam às abas do formulário; a busca global (Ctrl+K) também acha as telas do menu; orçamento e
    pedido com os totais num rodapé fixo (`arquitetura.md` 3.1, `04_vendas.md`).
13. **Perfil em grade** módulo × ação, com marcar a seção ou tudo e a lista dos usuários do perfil (`11_configuracoes.md`).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 508 | Estoque das outras empresas | Sim: disponível nas outras empresas liberadas ao usuário, só consulta, na consulta de saldo e no item do pedido | `05_estoque.md`, `04_vendas.md`, `arquitetura.md` |
| 509 | Pix dinâmico | Sim: no caixa do balcão, no pedido (gerar sempre, para enviar ao cliente, com o QR Code impresso no pedido) e na cobrança do financeiro (um ou mais títulos) | `03_financeiro.md`, `04_vendas.md`, `parametros.md` |
| 510 | Criador de relatórios | Sim, na etapa 9 | `10_controladoria.md`, `permissoes.md` |
| 511 | Documento gerencial e documento fiscal | Todo pedido faturado gera o documento gerencial; o fiscal é um documento a mais, gerado junto (tipo Fiscal) ou depois | `04_vendas.md`, `07_fiscal.md`, `CLAUDE.md` |

## Respostas (2026-11-23)
- **508** OK, pode seguir. **510** OK.
- **509:** incluir no pedido a opção de sempre gerar o Pix para enviar ao cliente, com o QR Code impresso junto com o pedido; o mesmo
  na cobrança feita pelo financeiro.
- **Pedido do dono (511):** todo pedido de venda é faturado com o documento gerencial; depois, a função de gerar o documento fiscal
  cria a nota para os que precisam. Todos os pedidos têm o gerencial e alguns, o fiscal a mais.

## Perguntas feitas (508 a 510)

**508.** **Estoque das outras empresas:** o Manto mostra, numa grade, o disponível de cada produto em cada filial. Proposta: na
consulta de saldo e no item do pedido, ver também o disponível nas outras empresas a que o usuário tem acesso (só consulta, como o
Painel 360 já faz), para o vendedor oferecer o que falta numa e sobra na outra. A venda continua na empresa ativa; a transferência
segue a regra de hoje. Recomendo, na etapa 1.

**509.** **Pix dinâmico no balcão e no pedido à vista:** o caixa mostra o QR Code do Pix gerado pela API do Inter com o valor da venda,
e a venda é baixada sozinha quando o banco confirma; o mesmo QR vai para o cliente no pedido com pagamento antecipado (dec. 169).
Evita comprovante falso e conferência manual. Recomendo, na etapa 5 (balcão), usando a integração da etapa 3.

**510.** **Criador de relatórios:** além das listagens com colunas e filtros salvos, uma tela para montar relatórios: escolher a
fonte (pedidos, itens vendidos, títulos, clientes, estoque, compras), as colunas, os filtros e os agrupamentos com subtotais, salvar
e compartilhar com outros usuários, respeitando empresa, permissões e "vê custo". Recomendo, na etapa 9 (controladoria).
