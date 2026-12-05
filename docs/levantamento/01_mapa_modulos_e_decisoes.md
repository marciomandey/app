# Levantamento 01 — Mapa de módulos (distribuidora) e decisões do dono

Data: 2026-11-15. Origem: mapa de módulos enviado pelo dono (Cadastros base, Compras e suprimentos, Estoque e logística,
Comercial e vendas, Faturamento e fiscal, Financeiro, Controladoria e BI, Configurações e segurança).
Este arquivo é o registro das decisões; **a implementação segue as especificações** em `docs/especificacoes/`.

| Nº | Tema | Decisão do dono | Onde está especificado |
| --- | --- | --- | --- |
| 1 | Perfil das empresas | Distribuidoras atacadistas, foco em venda B2B | `CLAUDE.md`, `04_vendas.md` |
| 2 | Embalagens e fator de conversão | Sim. Estoque em unidade mínima; compra em caixa entra em unidades; venda em unidade e outras embalagens; aba no produto, com valores por embalagem; embalagem padrão de contagem (X caixas + Y unidades) | `02_produtos.md`, `05_estoque.md` |
| 3 | Matriz e filiais | Sim | `11_configuracoes.md` |
| 4 | Rotas | Sim | `08_logistica.md`, `01_cadastro_pessoas.md` |
| 5 | Representantes | Sim; mesmas regras do vendedor; divisão de comissão quando o televendas vende para cliente da carteira do representante | `01_cadastro_pessoas.md`, `09_comissoes.md` |
| 6 | Dados da transportadora | Sim | `01_cadastro_pessoas.md` |
| 7 | Último custo | Sim; o custo precisa ser preciso, com o histórico de estoque no dia da venda | `02_produtos.md`, `05_estoque.md` |
| 8 | Sugestão de compra por giro | Sim | `06_compras.md` |
| 9 | Conferência cega | Sim | `06_compras.md` |
| 10 | Devolução ao fornecedor | Sim | `06_compras.md` |
| 11 | Solicitação e cotação | Sim (fluxo completo) | `06_compras.md` |
| 12 | Físico, reservado e disponível | Sim | `05_estoque.md` |
| 13 | Lote e validade | Sim, com opção de produto sem controle de lote e validade | `02_produtos.md`, `05_estoque.md` |
| 14 | Endereçamento estruturado | **Não** (localização em texto livre) | `05_estoque.md` |
| 15 | Inventário rotativo | Sim | `05_estoque.md` |
| 16 | Separação e conferência | Sim | `08_logistica.md` |
| 17 | Romaneio de carga | Sim | `08_logistica.md` |
| 18 | Roteirização | Manual agora; automática no futuro | `08_logistica.md` |
| 19 | Transferência entre empresas | Sim | `05_estoque.md`, `07_fiscal.md` |
| 20 | Histórico do cliente no pedido | Sim | `04_vendas.md` |
| 21 | Agenda de televendas / CRM | Sim | `04_vendas.md` |
| 22 | Bloqueio por margem mínima | Sim; busca no produto, depois no grupo filho, depois no grupo pai | `04_vendas.md`, `02_produtos.md` |
| 23 | Alçadas de desconto por perfil | Sim | `04_vendas.md`, `11_configuracoes.md` |
| 24 | Bonificações | Sim | `04_vendas.md` |
| 25 | Comissões | Sim; paga por recebimento; percentual no produto, depois grupo filho, depois grupo pai | `09_comissoes.md` |
| 26 | Devolução e troca de clientes | Sim; gera crédito para o cliente | `04_vendas.md`, `03_financeiro.md` |
| 27 | Força de vendas e B2B | Sim (API preparada; app e portal no futuro) | `04_vendas.md` |
| 28 | Metas de vendas | Sim | `04_vendas.md` |
| 29 | Formação de preço e reajuste em massa | Sim | `04_vendas.md` |
| 30 | MDF-e | Sim, por API | `07_fiscal.md` |
| 31 | Manifestação do destinatário | Sim; avaliar API externa | `07_fiscal.md`, `06_compras.md` |
| 32 | SPED e Sintegra | **Não gera** | `07_fiscal.md` |
| 33 | Certificado | Todas as empresas com A1 | `07_fiscal.md`, `11_configuracoes.md` |
| 34 | Régua de cobrança automática | **Não**; painel de cobrança para o time interno | `03_financeiro.md` |
| 35 | Boleto e Pix | Sim; Banco Inter, por API | `03_financeiro.md` |
| 36 | Cheques | Sim | `03_financeiro.md` |
| 37 | Caixa com abertura e fechamento | Sim | `03_financeiro.md` |
| 38 | DRE | Por competência | `10_controladoria.md` |
| 39 | Rentabilidade e curva ABC | Sim | `10_controladoria.md` |
| 40 | Painéis | Sim, separados: Vendas e Financeiro | `10_controladoria.md` |
| 41 | Parâmetros do sistema | Sim | `11_configuracoes.md` |
| 42 | Auditoria de ações sensíveis | Sim | `11_configuracoes.md` |
| 43 | Central de pendências | Sim | `11_configuracoes.md` |
| 44 | Documentos e certidões das empresas | Sim | `11_configuracoes.md` |

## Segunda rodada (respostas 45 a 62)

| Nº | Tema | Decisão do dono | Onde está especificado |
| --- | --- | --- | --- |
| 45 | Falta de produto | Duas situações: corte, em que os itens cortados geram um novo pedido com a observação "SALDO PEDIDO XX"; ou o pedido fica com uma situação exclusiva de não faturado por falta de produto | `04_vendas.md`, `08_logistica.md` |
| 46 | Divisão de comissão | Configurada num cadastro de parametrizações (muda com novos clientes) | `09_comissoes.md` |
| 47 | Quem pode vender | Representante e vendedor só vendem para clientes da sua carteira; cliente com XX dias sem venda vai para a base do televendas; o televendas vende para qualquer cliente e, havendo dono de carteira ativo, divide a comissão | `04_vendas.md`, `09_comissoes.md` |
| 48 | Base da comissão | Desconta impostos (ICMS-ST, IPI) e frete | `09_comissoes.md` |
| 49 | Fechamento da comissão | Semanal | `09_comissoes.md` |
| 50 | Margem e comissão por empresa | Margem mínima: produto → grupo filho → grupo pai. Comissão pode variar por empresa | `02_produtos.md` |
| 51 | Carteira | A mesma em todas as empresas | `01_cadastro_pessoas.md` |
| 52 | Rotas | As mesmas para todas as empresas | `08_logistica.md` |
| 53 | Crédito de devolução | Só na empresa de origem | `03_financeiro.md` |
| 54 | Entrega | Frota própria, transportadora, terceirizados e cliente retira | `08_logistica.md` |
| 55 | Motorista recebe pagamentos | Sim | `08_logistica.md` |
| 56 | Tablets e coletores | Sim | `08_logistica.md` |
| 57 | Número de série | Não | `05_estoque.md` |
| 58 | Bancos | Integrações centralizadas no Inter; há contas em outros bancos | `03_financeiro.md` |
| 59 | Cartão (maquininha) | Sim | `03_financeiro.md` |
| 60 | Reserva de estoque | Sem expiração automática: painel de controle e liberação manual | `05_estoque.md` |
| 61 | Preço na transferência entre empresas | Custo médio | `05_estoque.md` |
| 62 | Ver margem e resultado | Parametrização no nível do usuário | `docs/arquitetura.md`, `11_configuracoes.md` |

## Terceira rodada (ajustes e respostas 63 a 83)

| Nº | Tema | Decisão do dono | Onde está especificado |
| --- | --- | --- | --- |
| 45 (ajuste) | Pedidos em Aguardando estoque | Não precisa de painel exclusivo | `04_vendas.md` |
| 46 (ajuste) | Divisão de comissão | Fica no cadastro do vendedor ou representante; se não tiver, usa a configuração geral | `09_comissoes.md`, `01_cadastro_pessoas.md` |
| 50 (ajuste) | Margem mínima | Por produto, respeitando a ordem: cadastro do produto, grupo, grupo pai | `02_produtos.md` |
| 63 | Carteira vencida | Conta qualquer venda | `04_vendas.md` |
| 64 | Cliente novo | Base do televendas; se cadastrado por usuário vendedor ou representante, fica vinculado a quem cadastrou | `04_vendas.md`, `01_cadastro_pessoas.md` |
| 65 | Comissão após a carteira vencer | Pedidos já faturados continuam com o antigo dono | `09_comissoes.md` |
| 66 | Fechamento | Toda segunda, com a semana de segunda a domingo; paga na sexta seguinte | `09_comissoes.md` |
| 67 | Operadoras de cartão | Inter Granito e Cielo | `03_financeiro.md` |
| 68 | Separação | Por pedido e por carga | `08_logistica.md` |
| 69 | Contratos e atas | Criar um módulo de licitação, com as empresas ativas para licitação e nelas os documentos (CND, contratos); criar um painel de cotação | `12_licitacoes.md` |
| 70 | Acompanhamento de dispensas e licitações | Sim | `12_licitacoes.md` |
| 71 | Desconto por quantidade | Sim, no cadastro do produto / embalagens | `02_produtos.md`, `04_vendas.md` |
| 72 | Promoções por período | Sim | `04_vendas.md` |
| 73 | Pedido mínimo | Sim | `04_vendas.md` |
| 74 | Frete por rota | Valor inserido manualmente no retorno do carregamento | `08_logistica.md` |
| 75 | Preço para lote perto do vencimento | Sim | `04_vendas.md` |
| 76 | Estoque de avaria | Sim | `05_estoque.md` |
| 77 | Etiquetas | Sim | `02_produtos.md` |
| 78 | WhatsApp | Botão que abre a conversa | `04_vendas.md` |
| 79 | Comprovante de entrega no celular | Sim | `08_logistica.md` |
| 80 | Importação de pedido por planilha | Sim | `04_vendas.md` |
| 81 | Reanálise de crédito | Sim | `01_cadastro_pessoas.md` |
| 82 | Relatórios agendados por e-mail | Sim | `11_configuracoes.md` |
| 83 | Verificação em duas etapas | Não | `11_configuracoes.md`, `docs/arquitetura.md` |
| 84 | Painel de cotação | Primeira tela: painel de cotação, onde se insere a cotação dos produtos pelo código do item do governo da Bahia. Segunda tela: dispensas ativas, com as datas, o preço da cotação e a margem a aplicar para participar | `12_licitacoes.md` |
| 85 | Momento da comissão | Configurável nos parâmetros: por recebimento ou por venda | `09_comissoes.md`, `11_configuracoes.md` |
| 86 | Comissão por empresa e margem única | Confirmado | `02_produtos.md` |
| — | Próximo passo | Detalhar mais informações; antes do desenvolvimento, dividir em etapas para ter um sistema utilizável o quanto antes | `CLAUDE.md` |
| 84 (detalhe) | Painéis de licitação | Painel de cotação: planilha "Mapa de Cotação" (a enviar). Dispensas ativas: com base na planilha da automação de coleta de licitações da Bahia, com a coluna de margem (valor para participar). Novo painel Resultados, com vínculo para gerar pedido de venda | `12_licitacoes.md` |
| 87 | Margem na dispensa | Funciona como percentual (aplicado sobre a cotação) | `12_licitacoes.md` |
| 88 | Cotação por empresa | A mesma cotação para todas as empresas | `12_licitacoes.md` |
| 89 | Comissão por venda sem pagamento | Comissão estornada | `09_comissoes.md` |
| 90 | Painel Resultados | Registrar somente o ganho; criar uma automação para a busca diária no site do Comprasnet | `12_licitacoes.md` |
| — | Painel de cotação | Planilha "Mapa de Cotação" enviada e analisada | `docs/levantamento/02_mapa_de_cotacao.md`, `12_licitacoes.md` |
| — | Vínculo órgão × cliente | Além do órgão, vínculo por endereço de entrega dentro do cliente | `12_licitacoes.md` |
| — | Mapa de Cotação | A planilha foi enviada para entender a lógica; os dados serão lançados pelo usuário no próprio sistema | `12_licitacoes.md` |
| 92 | Página do resultado | Pública: `https://www.comprasnet.ba.gov.br/inter/system/CompraEletronica/ResultadoFiltro.asp`. Consultar todas as PCEs 1 hora após o término e incluir na página de resultado. Ex.: PCE 11.228.2026.0146 | `12_licitacoes.md` |
| 93 | Dispensas novas | Rotina diária para a busca das PCEs | `12_licitacoes.md` |
| 94 | 20,5 e 0,8 | 20,5 é o ICMS da Bahia (pode mudar); 0,8 é o desconto para pagamento do ICMS | `12_licitacoes.md` |
| 95 | Unidade do CUSTO T | A mesma em que o governo compra | `12_licitacoes.md` |
| 96 | Validade da cotação | 15 dias, com campo de parametrização (antes: D+1) | `12_licitacoes.md` |
| — | Acesso ao Comprasnet.BA | O App não faz acesso automatizado nem login; a coleta das PCEs e dos resultados é feita por uma rotina no Claude para Windows | `12_licitacoes.md` |
| 97 | Margem padrão das dispensas | 15% | `12_licitacoes.md`, `11_configuracoes.md` |
| 98 | Prazo de espera pelo resultado | D+1 | `12_licitacoes.md` |
