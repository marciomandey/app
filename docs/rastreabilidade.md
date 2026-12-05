# Rastreabilidade: decisão → especificação → tarefa

Gerada a partir das tabelas de `docs/levantamento/` e das referências `decisão N` / `dec. N` nas especificações e no plano.
**Tarefa:** citada no plano; quando não há citação, aparece a etapa do módulo entre parênteses. **Fora do escopo:** decisão de não fazer.
Ao implementar, confira se a decisão está atendida; ao decidir algo novo, acrescente aqui.

| Nº | Assunto | Resposta | Especificação | Tarefa | Fonte |
| --- | --- | --- | --- | --- | --- |
| 1 | Perfil das empresas | Distribuidoras atacadistas, foco em venda B2B | 04_vendas.md, CLAUDE.md | (etapa 0, 1, 4, 7) | `01` |
| 2 | Embalagens e fator de conversão | Sim. Estoque em unidade mínima; compra em caixa entra em unidades; venda em unidade e o… | 02_produtos.md, 05_estoque.md | (etapa 1) | `01` |
| 3 | Matriz e filiais | Sim | 11_configuracoes.md | (etapa 1) | `01` |
| 4 | Rotas | Sim | 01_cadastro_pessoas.md, 08_logistica.md | (etapa 1, 4, 7, 8) | `01` |
| 5 | Representantes | Sim; mesmas regras do vendedor; divisão de comissão quando o televendas vende para clie… | 01_cadastro_pessoas.md, 09_comissoes.md | (etapa 1, 4, 7) | `01` |
| 6 | Dados da transportadora | Sim | 01_cadastro_pessoas.md | (etapa 1, 7) | `01` |
| 7 | Último custo | Sim; o custo precisa ser preciso, com o histórico de estoque no dia da venda | 02_produtos.md, 05_estoque.md | (etapa 1) | `01` |
| 8 | Sugestão de compra por giro | Sim | 06_compras.md | (etapa 1, 6) | `01` |
| 9 | Conferência cega | Sim | 06_compras.md | (etapa 1, 6) | `01` |
| 10 | Devolução ao fornecedor | Sim | 06_compras.md | (etapa 1, 6) | `01` |
| 11 | Solicitação e cotação | Sim (fluxo completo) | 06_compras.md | (etapa 1, 6) | `01` |
| 12 | Físico, reservado e disponível | Sim | 05_estoque.md | (etapa 1) | `01` |
| 13 | Lote e validade | Sim, com opção de produto sem controle de lote e validade | 02_produtos.md, 05_estoque.md | (etapa 1) | `01` |
| 14 | Endereçamento estruturado | Não (localização em texto livre) | 05_estoque.md | fora do escopo | `01` |
| 15 | Inventário rotativo | Sim | 05_estoque.md | (etapa 1) | `01` |
| 16 | Separação e conferência | Sim | 08_logistica.md | (etapa 4, 8) | `01` |
| 17 | Romaneio de carga | Sim | 08_logistica.md | (etapa 4, 8) | `01` |
| 18 | Roteirização | Manual agora; automática no futuro | 08_logistica.md | (etapa 4, 8) | `01` |
| 19 | Transferência entre empresas | Sim | 05_estoque.md, 07_fiscal.md | (etapa 1, 5) | `01` |
| 20 | Histórico do cliente no pedido | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 21 | Agenda de televendas / CRM | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 22 | Bloqueio por margem mínima | Sim; busca no produto, depois no grupo filho, depois no grupo pai | 02_produtos.md, 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 23 | Alçadas de desconto por perfil | Sim | 04_vendas.md, 11_configuracoes.md | (etapa 1, 4, 7) | `01` |
| 24 | Bonificações | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 25 | Comissões | Sim; paga por recebimento; percentual no produto, depois grupo filho, depois grupo pai | 09_comissoes.md | (etapa 4) | `01` |
| 26 | Devolução e troca de clientes | Sim; gera crédito para o cliente | 03_financeiro.md, 04_vendas.md | (etapa 1, 3, 4, 7) | `01` |
| 27 | Força de vendas e B2B | Sim (API preparada; app e portal no futuro) | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 28 | Metas de vendas | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 29 | Formação de preço e reajuste em massa | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 30 | MDF-e | Sim, por API | 07_fiscal.md | (etapa 5) | `01` |
| 31 | Manifestação do destinatário | Sim; avaliar API externa | 06_compras.md, 07_fiscal.md | (etapa 1, 5, 6) | `01` |
| 32 | SPED e Sintegra | Não gera | 07_fiscal.md | fora do escopo | `01` |
| 33 | Certificado | Todas as empresas com A1 | 07_fiscal.md, 11_configuracoes.md | (etapa 1, 5) | `01` |
| 34 | Régua de cobrança automática | Não; painel de cobrança para o time interno | 03_financeiro.md | fora do escopo | `01` |
| 35 | Boleto e Pix | Sim; Banco Inter, por API | 03_financeiro.md | (etapa 1, 3) | `01` |
| 36 | Cheques | Sim | 03_financeiro.md | (etapa 1, 3) | `01` |
| 37 | Caixa com abertura e fechamento | Sim | 03_financeiro.md | (etapa 1, 3) | `01` |
| 38 | DRE | Por competência | 10_controladoria.md | (etapa 9) | `01` |
| 39 | Rentabilidade e curva ABC | Sim | 10_controladoria.md | (etapa 9) | `01` |
| 40 | Painéis | Sim, separados: Vendas e Financeiro | 10_controladoria.md | (etapa 9) | `01` |
| 41 | Parâmetros do sistema | Sim | 11_configuracoes.md | (etapa 1) | `01` |
| 42 | Auditoria de ações sensíveis | Sim | 11_configuracoes.md | (etapa 1) | `01` |
| 43 | Central de pendências | Sim | 11_configuracoes.md | (etapa 1) | `01` |
| 44 | Documentos e certidões das empresas | Sim | 11_configuracoes.md | (etapa 1) | `01` |
| 45 | Falta de produto | Duas situações: corte, em que os itens cortados geram um novo pedido com a observação "… | 04_vendas.md, 08_logistica.md | (etapa 1, 4, 7, 8) | `01` |
| 46 | Divisão de comissão | Configurada num cadastro de parametrizações (muda com novos clientes) | 09_comissoes.md | (etapa 4) | `01` |
| 47 | Quem pode vender | Representante e vendedor só vendem para clientes da sua carteira; cliente com XX dias s… | 04_vendas.md, 09_comissoes.md | (etapa 1, 4, 7) | `01` |
| 48 | Base da comissão | Desconta impostos (ICMS-ST, IPI) e frete | 09_comissoes.md | (etapa 4) | `01` |
| 49 | Fechamento da comissão | Semanal | 09_comissoes.md | (etapa 4) | `01` |
| 50 | Margem e comissão por empresa | Margem mínima: produto → grupo filho → grupo pai. Comissão pode variar por empresa | 02_produtos.md | (etapa 1) | `01` |
| 51 | Carteira | A mesma em todas as empresas | 01_cadastro_pessoas.md | (etapa 1, 7) | `01` |
| 52 | Rotas | As mesmas para todas as empresas | 08_logistica.md | (etapa 4, 8) | `01` |
| 53 | Crédito de devolução | Só na empresa de origem | 03_financeiro.md | (etapa 1, 3) | `01` |
| 54 | Entrega | Frota própria, transportadora, terceirizados e cliente retira | 08_logistica.md | (etapa 4, 8) | `01` |
| 55 | Motorista recebe pagamentos | Sim | 08_logistica.md | (etapa 4, 8) | `01` |
| 56 | Tablets e coletores | Sim | 08_logistica.md | (etapa 4, 8) | `01` |
| 57 | Número de série | Não | 05_estoque.md | fora do escopo | `01` |
| 58 | Bancos | Integrações centralizadas no Inter; há contas em outros bancos | 03_financeiro.md | (etapa 1, 3) | `01` |
| 59 | Cartão (maquininha) | Sim | 03_financeiro.md | (etapa 1, 3) | `01` |
| 60 | Reserva de estoque | Sem expiração automática: painel de controle e liberação manual | 05_estoque.md | fora do escopo | `01` |
| 61 | Preço na transferência entre empresas | Custo médio | 05_estoque.md | (etapa 1) | `01` |
| 62 | Ver margem e resultado | Parametrização no nível do usuário | 11_configuracoes.md, arquitetura.md | (etapa 0, 1) | `01` |
| 63 | Carteira vencida | Conta qualquer venda | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 64 | Cliente novo | Base do televendas; se cadastrado por usuário vendedor ou representante, fica vinculado… | 01_cadastro_pessoas.md, 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 65 | Comissão após a carteira vencer | Pedidos já faturados continuam com o antigo dono | 09_comissoes.md | (etapa 4) | `01` |
| 66 | Fechamento | Toda segunda, com a semana de segunda a domingo; paga na sexta seguinte | 09_comissoes.md | (etapa 4) | `01` |
| 67 | Operadoras de cartão | Inter Granito e Cielo | 03_financeiro.md | (etapa 1, 3) | `01` |
| 68 | Separação | Por pedido e por carga | 08_logistica.md | (etapa 4, 8) | `01` |
| 69 | Contratos e atas | Criar um módulo de licitação, com as empresas ativas para licitação e nelas os document… | 12_licitacoes.md | (etapa 2) | `01` |
| 70 | Acompanhamento de dispensas e licitações | Sim | 12_licitacoes.md | (etapa 2) | `01` |
| 71 | Desconto por quantidade | Sim, no cadastro do produto / embalagens | 02_produtos.md, 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 72 | Promoções por período | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 73 | Pedido mínimo | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 74 | Frete por rota | Valor inserido manualmente no retorno do carregamento | 08_logistica.md | (etapa 4, 8) | `01` |
| 75 | Preço para lote perto do vencimento | Sim | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 76 | Estoque de avaria | Sim | 05_estoque.md | (etapa 1) | `01` |
| 77 | Etiquetas | Sim | 02_produtos.md | 1.49 | `01` |
| 78 | WhatsApp | Botão que abre a conversa | 04_vendas.md | (etapa 1, 4, 7) | `01` |
| 79 | Comprovante de entrega no celular | Sim | 08_logistica.md | (etapa 4, 8) | `01` |
| 80 | Importação de pedido por planilha | Sim | 04_vendas.md | 1.48 | `01` |
| 81 | Reanálise de crédito | Sim | 01_cadastro_pessoas.md | (etapa 1, 7) | `01` |
| 82 | Relatórios agendados por e-mail | Sim | 11_configuracoes.md | (etapa 1) | `01` |
| 83 | Verificação em duas etapas | Não | 11_configuracoes.md, arquitetura.md | fora do escopo | `01` |
| 84 | Painel de cotação | Primeira tela: painel de cotação, onde se insere a cotação dos produtos pelo código do… | 12_licitacoes.md | (etapa 2) | `01` |
| 85 | Momento da comissão | Configurável nos parâmetros: por recebimento ou por venda | 09_comissoes.md, 11_configuracoes.md | (etapa 1, 4) | `01` |
| 86 | Comissão por empresa e margem única | Confirmado | 02_produtos.md | (etapa 1) | `01` |
| 87 | Margem na dispensa | Funciona como percentual (aplicado sobre a cotação) | 12_licitacoes.md | (etapa 2) | `01` |
| 88 | Cotação por empresa | A mesma cotação para todas as empresas | 12_licitacoes.md | (etapa 2) | `01` |
| 89 | Comissão por venda sem pagamento | Comissão estornada | 09_comissoes.md | (etapa 4) | `01` |
| 90 | Painel Resultados | Registrar somente o ganho; criar uma automação para a busca diária no site do Comprasnet | 12_licitacoes.md | (etapa 2) | `01` |
| 92 | Página do resultado | Pública: `https://www.comprasnet.ba.gov.br/inter/system/CompraEletronica/ResultadoFiltr… | 12_licitacoes.md | (etapa 2) | `01` |
| 93 | Dispensas novas | Rotina diária para a busca das PCEs | 12_licitacoes.md | (etapa 2) | `01` |
| 94 | 20,5 e 0,8 | 20,5 é o ICMS da Bahia (pode mudar); 0,8 é o desconto para pagamento do ICMS | 12_licitacoes.md | (etapa 2) | `01` |
| 95 | Unidade do CUSTO T | A mesma em que o governo compra | 12_licitacoes.md | (etapa 2) | `01` |
| 96 | Validade da cotação | 15 dias, com campo de parametrização (antes: D+1) | 12_licitacoes.md | 2.6 | `01` |
| 97 | Margem padrão das dispensas | 15% | 11_configuracoes.md, 12_licitacoes.md | 2.7 | `01` |
| 98 | Prazo de espera pelo resultado | D+1 | 12_licitacoes.md | 2.8 | `01` |
| 99 | Endereçamento (rua, prateleira, nível) | Mantida a decisão: não ter; localização em texto livre | 05_estoque.md | fora do escopo | `03` |
| 100 | SPED Fiscal e EFD | Mantida: o App não gera | 07_fiscal.md | fora do escopo | `03` |
| 101 | Régua de cobrança automática | Mantida: painel de cobrança interno | 03_financeiro.md | fora do escopo | `03` |
| 102 | CNAB | Confirmado: só API do Inter | 03_financeiro.md | (etapa 1, 3) | `03` |
| 103 | DRE por caixa | Mantida: só competência | 10_controladoria.md | fora do escopo | `03` |
| 104 | Custo por lote/FIFO | Mantido o custo médio gravado no dia da venda | 05_estoque.md | fora do escopo | `03` |
| 105 | Ponto de pedido | Sim | 02_produtos.md, 06_compras.md | 6.4 | `03` |
| 106 | Centro de custo no pedido de compra | Sim | 06_compras.md | (etapa 1, 6) | `03` |
| 107 | Bloqueio por CNPJ do emitente | Sim; aceita outra filial do mesmo fornecedor | 06_compras.md | 6.2 | `03` |
| 108 | Composição do custo de entrada | Mesma lógica do Mapa de Cotação quando a empresa é do Simples Nacional | 06_compras.md | 1.32, 6.2 | `03` |
| 109 | CT-e de transportadoras | Sim; frete como despesa da venda | 06_compras.md, 07_fiscal.md | (etapa 1, 5, 6) | `03` |
| 110 | Validade mínima exigida pelo cliente | Não precisa | — | fora do escopo | `03` |
| 111 | Produtos correlacionados | Não precisa | — | fora do escopo | `03` |
| 112 | Tabela de preço por região ou canal | Sim | 04_vendas.md | 7.6 | `03` |
| 113 | Bonificação automática | Incluir | 04_vendas.md | 7.7 | `03` |
| 114 | Bloqueio por atraso no pedido | Parâmetro por cliente | 03_financeiro.md, 04_vendas.md | (etapa 1, 3, 4, 7) | `03` |
| 115 | Desbloqueio automático | Sim (só para bloqueio automático por atraso) | 01_cadastro_pessoas.md, 03_financeiro.md | (etapa 1, 3, 7) | `03` |
| 116 | Vendas para fora da Bahia | Só vendem para a Bahia | 07_fiscal.md | (etapa 5) | `03` |
| 117 | Cálculo de impostos pela API | Interessante para o cadastro do produto, para ver a tributação indicada para a venda | 02_produtos.md, 07_fiscal.md, arquitetura.md | 4.10, 5.2 | `03` |
| 118 | NFC-e (venda de balcão) | Sim | 04_vendas.md, 07_fiscal.md | 5.6 | `03` |
| 119 | Despesas recorrentes | Sim, com possibilidade de mudança de valores | 03_financeiro.md | 3.6 | `03` |
| 120 | Título conciliado | Sim | 03_financeiro.md | (etapa 1, 3) | `03` |
| 121 | EBITDA no DRE | Sim | 10_controladoria.md | 9.1 | `03` |
| 122 | Indicadores novos (giro, margem líquida, positivação) | Sim | 10_controladoria.md | 9.3 | `03` |
| 123 | Regime das empresas | Todas as 6 são do Simples Nacional | 06_compras.md, 07_fiscal.md | (etapa 1, 5, 6) | `03` |
| 124 | Venda de balcão | Em todas as empresas | 04_vendas.md, 07_fiscal.md | (etapa 1, 4, 5, 7) | `03` |
| 125 | Matriz e filial de clientes | Não. Grupo econômico: qualquer CNPJ, limite de cada CNPJ + limite global do grupo | 01_cadastro_pessoas.md, 03_financeiro.md | 1.18 | `04` |
| 126 | Rede de clientes | Não: o segmento já atende | 01_cadastro_pessoas.md | fora do escopo | `04` |
| 127 | Mix de produtos por cliente | Não | 01_cadastro_pessoas.md | fora do escopo | `04` |
| 128 | Formas de pagamento autorizadas | Sim, só quando a opção do cliente estiver marcada | 01_cadastro_pessoas.md, 04_vendas.md | 1.18 | `04` |
| 129 | Status comercial automático | Sim | 01_cadastro_pessoas.md | 7.1 | `04` |
| 130 | Latitude e longitude | Sim, com ajuste da localização exata pelo Google Maps | 01_cadastro_pessoas.md | 1.17 | `04` |
| 131 | Contato recebe cópia do pedido | Sim | 01_cadastro_pessoas.md | 1.17 | `04` |
| 132 | Painel 360 do cliente | Sim | 04_vendas.md | 7.2 | `04` |
| 133 | Ciclo de compra e previsão de recompra | Sim | 04_vendas.md | 7.3 | `04` |
| 134 | Tarefas, anotações e linha do tempo | Sim | 04_vendas.md, 14_tarefas.md | 7.4 | `04` |
| 135 | Voz para texto | Sim, com o recurso gratuito do navegador | 04_vendas.md, 14_tarefas.md | 7.4 | `04` |
| 136 | Cobertura da carteira no dia | Sim | 04_vendas.md | 7.5 | `04` |
| 137 | Funil de negócios | Não: o orçamento basta | 04_vendas.md | fora do escopo | `04` |
| 138 | Cubagem (m³) | Sim | 01_cadastro_pessoas.md, 02_produtos.md, 08_logistica.md | 1.22 | `04` |
| 139 | Lucro desejado no produto | Sim, no produto, grupo filho ou grupo pai (cascata) | 02_produtos.md | 1.21, 7.6 | `04` |
| 140 | Estoque em veículo (pronta-entrega) | Não há pronta-entrega | 08_logistica.md | fora do escopo | `04` |
| 141 | Carga antes ou depois de faturar | A carga é montada antes de faturar | 04_vendas.md, 08_logistica.md | (etapa 1, 4, 7, 8) | `04` |
| 142 | Pendente Financeiro e trava no romaneio | Sim, quando o cliente está bloqueado | 04_vendas.md, 08_logistica.md | 4.2 | `04` |
| 143 | Envio automático ao contador | Não: download e envio manual | 07_fiscal.md | 5.8 | `04` |
| 144 | Comissão mista | Sem mista: por venda ou por recebimento | 09_comissoes.md | fora do escopo | `04` |
| 145 | Felicitações de aniversário | Lista do dia com botão de WhatsApp | 04_vendas.md | 7.5 | `04` |
| 146 | Chat online | Retirar o chat | 14_tarefas.md | fora do escopo | `04` |
| 147 | Atraso de um CNPJ bloqueia o grupo econômico | Sim | 01_cadastro_pessoas.md, 03_financeiro.md | 1.18 | `04` |
| 148 | Dias sem compra para Inativo | Parâmetro, padrão 60 dias | 11_configuracoes.md | 7.1 | `04` |
| 149 | Ciclo de compra: 6 compras e tolerância de 20% | Sim | 04_vendas.md, 11_configuracoes.md | 7.3 | `04` |
| 150 | Pendente Financeiro: entra na carga, não separa nem fatura, carga não fecha | Confirmado | 04_vendas.md, 08_logistica.md | (etapa 1, 4, 7, 8) | `04` |
| 151 | Comissão sem modo misto | Confirmado | 09_comissoes.md | (etapa 4) | `04` |
| 152 | Lucro desejado | Percentual sobre o custo | 02_produtos.md | (etapa 1) | `04` |
| 153 | Feriados e dia útil | Sim | 11_configuracoes.md | 1.12 | `05` |
| 154 | Trava de movimentação por empresa | Sim | 11_configuracoes.md | 1.12 | `05` |
| 155 | Histórico de senhas | Sim, as 2 últimas | 11_configuracoes.md | 1.7 | `05` |
| 156 | Log de acesso | Só o log | 11_configuracoes.md | 1.7 | `05` |
| 157 | Mudança de perfil ou permissão | Só registra | 11_configuracoes.md | (etapa 1) | `05` |
| 158 | Liberação com senha do supervisor | Não: pedido fica bloqueado e vai para a fila | 11_configuracoes.md | fora do escopo | `05` |
| 159 | Central de chamados internos | Depois | 11_configuracoes.md, 14_tarefas.md | 11.5 | `05` |
| 160 | E-mail por empresa e função | Sim | 11_configuracoes.md | 1.12 | `05` |
| 161 | Abas Contador e Responsável legal | Sim | 11_configuracoes.md | 1.11 | `05` |
| 162 | Acesso do contador | Não | 11_configuracoes.md | fora do escopo | `05` |
| 163 | Segmento sugere tabela e condição | Sim | 01_cadastro_pessoas.md | 1.15 | `05` |
| 164 | Metas por segmento | Não | — | fora do escopo | `05` |
| 165 | Fabricante separado da marca | Não: um campo só (marca = fabricante) | 02_produtos.md | 1.15 | `05` |
| 166 | Score de pontualidade | Sim | 01_cadastro_pessoas.md | 7.1 | `05` |
| 167 | Motivo em limite e desbloqueio | Sim | 01_cadastro_pessoas.md | 1.18 | `05` |
| 168 | Alerta do grupo econômico | Sim, 80% | 01_cadastro_pessoas.md, 11_configuracoes.md | 1.18 | `05` |
| 169 | Cliente bloqueado comprando à vista | Sim | 01_cadastro_pessoas.md, 04_vendas.md | 1.35 | `05` |
| 170 | Documento de fornecedor vencido | Sim | 01_cadastro_pessoas.md, 06_compras.md | 1.19, 6.1 | `05` |
| 171 | Anexo confidencial | Sim | 01_cadastro_pessoas.md | 1.19 | `05` |
| 172 | Regras da forma de pagamento | Não | — | fora do escopo | `05` |
| 173 | Tabela por forma de pagamento e perfil | Sim | — | 7.6 | `05` |
| 174 | Histórico de preço | Sim | 02_produtos.md | 1.22 | `05` |
| 175 | Ouro, Prata e Bronze | Sim | 01_cadastro_pessoas.md | 7.1 | `05` |
| 176 | Potencial de compra | Sim | 01_cadastro_pessoas.md | 7.1 | `05` |
| 177 | Unidade tributável | Não | 02_produtos.md | fora do escopo | `05` |
| 178 | Kit físico | Só kit virtual | 02_produtos.md | 1.21 | `05` |
| 179 | Local que pode vender | Não | 05_estoque.md | fora do escopo | `05` |
| 180 | Aceite na transferência entre locais | Não | 05_estoque.md | fora do escopo | `05` |
| 181 | Dupla contagem no inventário | Não | 05_estoque.md | fora do escopo | `05` |
| 182 | Importar contagem do coletor | Sim | 05_estoque.md | 1.30 | `05` |
| 183 | Custo retroativo e demonstrativo de custo | Demonstrativo do custo médio; recálculo desde uma data (decisão 211) | 05_estoque.md | 1.28 | `05` |
| 184 | Teto de verba na sugestão | Não | 06_compras.md | fora do escopo | `05` |
| 185 | Operações do pedido de compra | Sim | 06_compras.md | 6.1 | `05` |
| 186 | Adiantamento a fornecedor | Sim | 06_compras.md | 6.2 | `05` |
| 187 | Últimas 3 compras do item | Sim | 04_vendas.md | 1.34 | `05` |
| 188 | Itens avulsos no orçamento | Sim | 04_vendas.md | 1.33 | `05` |
| 189 | Categoria de venda | Sim | 04_vendas.md | 1.34 | `05` |
| 190 | Marcador no pedido | Sim | 04_vendas.md | 1.34 | `05` |
| 191 | Anexos no pedido | Sim | 04_vendas.md | 1.34 | `05` |
| 192 | Margem mínima do pedido | Sim | 04_vendas.md, 11_configuracoes.md | 1.35 | `05` |
| 193 | Fatura mensal agrupada | Sim | 04_vendas.md | 3.7, 4.8 | `05` |
| 194 | Orçamentos parados | Sim, 7 dias (parâmetro) | 04_vendas.md, 11_configuracoes.md | 1.33 | `05` |
| 195 | Tarefas por setor | Sim | 04_vendas.md, 14_tarefas.md | 7.4 | `05` |
| 196 | Metas diárias de execução | Sim | 04_vendas.md, 11_configuracoes.md | 7.5 | `05` |
| 197 | CNH e exame toxicológico | Sim (CNH e exame bloqueiam) | 01_cadastro_pessoas.md, 08_logistica.md | 1.20 | `05` |
| 198 | Licenciamento do veículo | Sim | 01_cadastro_pessoas.md | 1.20 | `05` |
| 199 | GPS no comprovante | Sim | 08_logistica.md | 4.4 | `05` |
| 200 | Encontro de contas | Sim, inclusive entre pessoas diferentes (só permissão especial, sem anexo) | 03_financeiro.md, 16_contabilidade.md | 1.27 | `05` |
| 201 | Ajustes no título | Sim | 03_financeiro.md | 1.25 | `05` |
| 202 | Empréstimos e adiantamentos | Sim | 03_financeiro.md | 3.6 | `05` |
| 203 | Recibo | Sim, opcional (impressão na consulta) | 03_financeiro.md | 1.26 | `05` |
| 204 | Pagamento em lote e DDA | Sim; DDA retirado. Dados para pagamento (boleto ou Pix) no título a pagar, com validaçõ… | 03_financeiro.md | 3.4 | `05` |
| 205 | Painel de conciliação | Sim, em painel (débito, crédito, transferência, Pix) | 03_financeiro.md | 3.2 | `05` |
| 206 | Previsão de saldo negativo | Não | 03_financeiro.md | fora do escopo | `05` |
| 207 | Orçado × realizado | Sim | 03_financeiro.md | 9.4 | `05` |
| 208 | Centro de custo em árvore e rateio | Sim | 03_financeiro.md | 1.24, 9.4 | `05` |
| 209 | Desdobrar e agrupar títulos | Sim | 03_financeiro.md | 3.6 | `05` |
| 210 | Dados para pagamento no título | Sim: dados para pagamento no título a pagar (boleto ou Pix), com validações | 01_cadastro_pessoas.md, 03_financeiro.md | 1.25 | `05` |
| 211 | Recálculo de custo desde uma data | Recalcular desde a data: vendas usam o custo do dia corrigido | 05_estoque.md | 1.31 | `05` |
| 212 | Frete do terceirizado | Frete fechado (título na saída) ou variável (adiantamento e fechamento no retorno) | 08_logistica.md | 4.5 | `06` |
| 213 | Documentos fiscais de frete (CT-e, FOB) | Sem documentos fiscais de frete agora; sistema preparado | 06_compras.md, 07_fiscal.md, 08_logistica.md | 11.1 | `06` |
| 214 | Reentrega | Sim | 08_logistica.md | 4.5 | `06` |
| 215 | Capacidade do veículo | Sim (bloqueia, libera com permissão) | 08_logistica.md | 4.2 | `06` |
| 216 | Viagem com várias empresas e MDF-e | Sim; MDF-e futuro, preparado | 07_fiscal.md, 08_logistica.md | 4.2 | `06` |
| 217 | Gestão da frota | Sim | 08_logistica.md | 8.1 | `06` |
| 218 | Adiantamento de viagem | Sim | 08_logistica.md | 4.5 | `06` |
| 219 | Despesas da viagem | Não; despesas livres no acerto (plano de contas, descrição, valor) | 08_logistica.md | 4.5 | `06` |
| 220 | Conferência do carregamento | Sim, com permissão para dispensar | 08_logistica.md | 4.3 | `06` |
| 221 | Janela de recebimento | Sim | 01_cadastro_pessoas.md, 08_logistica.md | 1.20, 4.2 | `06` |
| 222 | Horário de corte por rota | Não | — | fora do escopo | `06` |
| 223 | Aviso de saída para entrega | Sim | 08_logistica.md | 4.3 | `06` |
| 224 | Fotos da entrega e atesto | Fotos da entrega e da nota assinada pelo motorista | 08_logistica.md | 4.4 | `06` |
| 225 | Pagamento na entrega | Sim | 01_cadastro_pessoas.md, 04_vendas.md, 08_logistica.md | 1.20, 1.34 | `06` |
| 226 | Tabela de frete | Não (só se houver transportadora com API) | 08_logistica.md | fora do escopo | `06` |
| 227 | Prazo da transportadora | Sim | 01_cadastro_pessoas.md, 08_logistica.md | 8.3 | `06` |
| 228 | Avaria no transporte | Sim | 08_logistica.md | 8.3 | `06` |
| 229 | Canhotos pendentes | Sim | 08_logistica.md | 4.5 | `06` |
| 230 | Conferência do retorno | Sim, com opção manual e permissão | 04_vendas.md, 08_logistica.md | 4.6 | `06` |
| 231 | Coleta de devolução | Sim | 08_logistica.md | 8.3 | `06` |
| 232 | Paletes e vasilhames | Não | — | fora do escopo | `06` |
| 233 | Frete estimado na margem | Sim | 04_vendas.md | 1.35, 4.2 | `06` |
| 234 | Indicadores de logística | Sim | 10_controladoria.md | 8.2 | `06` |
| 235 | Painel em tempo real | Sim | 08_logistica.md | 8.2 | `06` |
| 236 | Tempo de ciclo do pedido | Não | — | fora do escopo | `06` |
| 237 | Prioridade na separação | Sim | 08_logistica.md | 4.1 | `06` |
| 238 | Produtividade do depósito | Sim | 08_logistica.md | 8.4 | `06` |
| 239 | Reposição entre locais | Sim, entre locais/depósitos | 08_logistica.md | 8.4 | `06` |
| 240 | Pedidos gerenciais na carga | Não precisa | — | fora do escopo | `06` |
| 241 | Seguro no MDF-e | Não precisa | — | fora do escopo | `06` |
| 242 | Frete estimado de rota sem histórico | Rota sem histórico: média geral da empresa | 04_vendas.md | 1.35, 4.2 | `06` |
| 243 | Divisão em etapas | Sim, com etapas definidas pelo dono (0 a 11) | 04_vendas.md | (etapa 1, 4, 7) | `07` |
| 244 | Infraestrutura antes da etapa 1 | Sim, infraestrutura antes da etapa 1 | — | — | `07` |
| 245 | Backup contínuo | Sim | arquitetura.md | 0.8 | `07` |
| 246 | Monitor externo | Sim | arquitetura.md | 0.10 | `07` |
| 247 | Escolha da API fiscal | Na etapa 2; fim da etapa 1 libera a piloto só com documento gerencial (depois movida pa… | — | 4.10 | `07` |
| 248 | Dependências aprovadas | Sim | arquitetura.md | 1.1 | `07` |
| 249 | Módulos ligados por empresa | Sim | 11_configuracoes.md, arquitetura.md | 1.3 | `07` |
| 250 | App do motorista sem sinal | Sim | 08_logistica.md, arquitetura.md | 4.4 | `07` |
| 251 | Fotos: tamanho e retenção | Sim, 5 anos | arquitetura.md | 4.4 | `07` |
| 252 | Dimensionamento | 10 usuários e 3 motoristas | arquitetura.md | 0.1 | `07` |
| 253 | Equipamentos | Celular como coletor, Galaxy Tab S10, Elgin L42 Pro Full, Epson TM-T20 | arquitetura.md | 1.49, 4.1, 5.6 | `07` |
| 254 | CLAUDE.md enxuto | Sim | — | — | `07` |
| 255 | NF-e em lote ao faturar a carga | Sim | 04_vendas.md, 07_fiscal.md | 4.3, 5.3 | `07` |
| 256 | Limite do cliente novo | Limite zero | 01_cadastro_pessoas.md, 13_implantacao.md | 1.18 | `07` |
| 257 | Prazo de devolução | Sim, 7 dias | 02_produtos.md, 04_vendas.md | 1.21, 4.6 | `07` |
| 258 | Empresa piloto | Mandey (empresa 1) | — | — | `07` |
| 259 | Migração de dados | Pessoas, produtos, saldos de estoque com custo e títulos em aberto | 13_implantacao.md | 1.41 | `07` |
| 260 | Virada | Qualquer dia (sem documento fiscal) | — | 1.42 | `07` |
| 261 | Bonificação de fornecedor | Custo zero | 05_estoque.md, 06_compras.md | 1.32 | `07` |
| 262 | Verbas de fornecedor | Não | — | fora do escopo | `07` |
| 263 | Comissão fora da folha | Todas as comissões são pagas fora da folha | 09_comissoes.md | 4.7, 11.1 | `07` |
| 264 | Retenções do frete | Inicialmente sem nenhuma retenção | 09_comissoes.md | 4.7, 11.1 | `07` |
| 265 | Jornada do motorista | No app do motorista | 08_logistica.md | 4.4 | `07` |
| 266 | Linha de base | Não precisa | — | fora do escopo | `07` |
| 267 | Mapa da carga e app entrega a entrega | Sim; no app o motorista carrega a carga e segue entrega a entrega | 08_logistica.md | 4.2, 4.4 | `07` |
| 268 | Comissões na etapa 1 | Pode deixar como está (etapa 4) | — | 4.7 | `07` |
| 269 | Leitura pela câmera | Sim, ZXing aprovada | arquitetura.md | 4.1 | `07` |
| 270 | Etiquetas | Tamanhos definidos no desenvolvimento | arquitetura.md | 1.49 | `07` |
| 271 | XML na entrada | Deixar para a etapa 6 | 06_compras.md | 1.32, 6.2 | `07` |
| 272 | Balcão até a NFC-e | Venda gerencial | 04_vendas.md | 1.37 | `07` |
| 273 | Ajuste das etapas | Inventário e recálculo de custo, orçamento e pedido completo na etapa 1; licitações na… | 04_vendas.md | 1.30, 1.31 | `07` |
| 274 | Ajuste das etapas (2) | Venda direta no balcão na etapa 5; cheques na etapa 4; escolha da API fiscal na etapa 4 | 04_vendas.md, 07_fiscal.md | 4.9, 4.10, 5.6 | `07` |
| 275 | Boletos antes da etapa 3 | Deixar na etapa 3 | — | 3.1 | `08` |
| 276 | Nota emitida fora do App | Não precisa | — | fora do escopo | `08` |
| 277 | Cartão e cheque antes dos módulos | Cartão vai para o financeiro como cartão, com baixa manual; cheque não precisa | 03_financeiro.md | 1.26, 3.3 | `08` |
| 278 | Prévia de comissão no relatório | Não; comissão só na etapa 4 | 09_comissoes.md | fora do escopo | `08` |
| 279 | Tabela de preços em PDF para o cliente | Não precisa | — | fora do escopo | `08` |
| 280 | Protesto e negativação | Não precisa | — | fora do escopo | `08` |
| 281 | Atalhos de teclado | Sim | arquitetura.md | 1.9 | `08` |
| 282 | Protótipo das telas | Sim, antes das etapas 1 e 4 | — | 0.15, 4.0 | `08` |
| 283 | Homologação por blocos | Sim, com o usuário de teste `mandey` | arquitetura.md | 1.14 | `08` |
| 284 | Reportar problema e novidades | Não precisa | — | fora do escopo | `08` |
| 285 | Internet reserva | Não precisa | — | fora do escopo | `08` |
| 286 | Várias formas de pagamento no pedido | Sim, na etapa 1; cada forma vai para o financeiro, onde a baixa lança na conta corrente | 03_financeiro.md, 04_vendas.md | 1.25, 1.26, 1.34, 1.37 | `08` |
| 287 | Formas de pagamento no corte com pedido de saldo | As mesmas formas, na mesma proporção, nos dois pedidos | 03_financeiro.md, 04_vendas.md | 1.36 | `08` |
| 288 | Antecipado recebido e pedido cortado | Sim: a sobra paga o pedido de saldo | 03_financeiro.md, 04_vendas.md | 1.36 | `08` |
| 289 | Antecipado recebido e pedido cancelado | Crédito do cliente; créditos de clientes na etapa 1 | 03_financeiro.md, 04_vendas.md, 16_contabilidade.md | 1.27, 1.37, 3.6 | `08` |
| 290 | Cancelar pedido faturado com título baixado | A baixa é estornada antes; depois o pedido é ajustado | 04_vendas.md | 1.37 | `08` |
| 291 | Congelar o escopo da etapa 1 | Escopo continua aberto | — | — | `09` |
| 292 | Exportação do sistema atual | Excel | 13_implantacao.md | 1.41 | `09` |
| 293 | Estoque inicial na virada | Inventário geral com o custo do sistema atual | 05_estoque.md, 13_implantacao.md | 1.42 | `09` |
| 294 | Pedidos em aberto na virada | Não importar pedidos | 13_implantacao.md | 1.41 | `09` |
| 295 | Virada direta ou em paralelo | Virar direto | 13_implantacao.md | 1.42 | `09` |
| 296 | Quem lança os pedidos dos representantes | O vendedor interno | 04_vendas.md, 13_implantacao.md | 1.34 | `09` |
| 297 | Emissor atual importa arquivo | Não; a nota continua digitada no emissor até a etapa 5 | — | fora do escopo | `09` |
| 298 | Empenho dispensa o bloqueio de crédito | Sim | 04_vendas.md, 12_licitacoes.md | 1.35 | `09` |
| 299 | Desconto de boletos e duplicatas | Não | — | fora do escopo | `09` |
| 300 | IBS/CBS fora do DAS | Não | 07_fiscal.md, arquitetura.md | 1.11 | `09` |
| 301 | LGPD | Exportação de dados pessoais só com permissão; sem anonimização; sem aviso no app do mo… | 01_cadastro_pessoas.md, arquitetura.md | 1.16 | `09` |
| 302 | Serviço de e-mail | Google Workspace; se não atender, outro serviço indicado | arquitetura.md | (etapa 0, 1) | `09` |
| 303 | Testes de navegador (Playwright) | Sim | arquitetura.md | 1.14 | `09` |
| 304 | Guia rápido de uso | Não precisa | — | fora do escopo | `09` |
| 305 | Código do produto | Pode ser digitado (códigos de fornecedores); em branco, segue a sequência | 02_produtos.md, 13_implantacao.md | 1.21 | `09` |
| 306 | Produto nos lançamentos | Aceita código do produto, código de barras e SKU | 02_produtos.md, arquitetura.md | 1.21 | `09` |
| 307 | Início dos códigos automáticos | Parâmetros de início dos códigos de pessoa e de produto (padrão alterado pela 308) | 01_cadastro_pessoas.md, 02_produtos.md, arquitetura.md | 1.16, 1.21 | `09` |
| 308 | Padrão dos códigos | 6 dígitos (início em 100001); a importação traz os códigos no padrão; o código antigo n… | 01_cadastro_pessoas.md, 02_produtos.md, 13_implantacao.md, arquitetura.md | 1.16, 1.21 | `09` |
| 309 | Análises geradas no App (forma A) | Adiado: repensar no futuro | — | 11.8 | `10` |
| 310 | Momento da integração | Adiado: repensar no futuro | — | 11.8 | `10` |
| 311 | Leitura de documentos (forma C) | Adiado: repensar no futuro | — | 11.8 | `10` |
| 312 | Resumo do cliente na liberação de crédito | Adiado: repensar no futuro | — | 11.8 | `10` |
| 313 | Conector do App no Claude com área de análise | Adiado: repensar no futuro | — | 11.8 | `10` |
| 314 | Biblioteca oficial da Anthropic | Adiado: repensar no futuro | — | 11.8 | `10` |
| 315 | Pedido e despesa lançados pelo Claude como rascunho | Adiado: repensar no futuro | — | 11.8 | `10` |
| 316 | Grade de cor e tamanho | Não | 02_produtos.md | fora do escopo | `11` |
| 317 | Plano de contas e DRE | O dono envia um modelo | 03_financeiro.md | 1.24 | `11` |
| 318 | Campos extras configuráveis | Não | — | fora do escopo | `11` |
| 319 | Colunas e filtros salvos nas listagens | Sim | arquitetura.md | 1.43 | `11` |
| 320 | Quem participa | Todos os usuários, inclusive representantes e motoristas | 08_logistica.md, 14_tarefas.md, arquitetura.md | 2.1, 4.4 | `12` |
| 321 | Áudio | Só texto; o áudio pode ser ditado e o sistema escreve | 14_tarefas.md | 2.1 | `12` |
| 322 | Notificação fora do App | Não; avisos só dentro do App | 14_tarefas.md | 2.1 | `12` |
| 323 | Consulta pela diretoria | Pode consultar tudo, com permissão própria | 14_tarefas.md | 2.4 | `12` |
| 324 | Etapa | Depois da virada | 14_tarefas.md | 2.1, 11.5 | `12` |
| 325 | Vendas em sites e marketplaces | Todas as empresas; integração por API (detalhes nas perguntas 331 a 333) | — | 7.11 | `13` |
| 326 | Serviços | Sem NFS-e; só lançamento financeiro | 02_produtos.md, 07_fiscal.md, arquitetura.md | 5.9 | `13` |
| 327 | Fazenda, terrenos e despesas pessoais | Retirados do plano | 03_financeiro.md | 1.24 | `13` |
| 328 | Conta de vendas por empresa | Além da empresa, o pedido terá a conta do plano para analisar a operação | 04_vendas.md, 10_controladoria.md, 16_contabilidade.md | 1.34 | `13` |
| 329 | Modelo do plano de contas | O dono envia em seguida | 16_contabilidade.md | — | `13` |
| 330 | Partidas dobradas | Sim, desde a etapa 1 | 03_financeiro.md, 16_contabilidade.md | 1.39 | `13` |
| 331 | Marketplaces para outros estados | Sim; as empresas são do Simples Nacional | 07_fiscal.md, 15_marketplaces.md | 7.9 | `13` |
| 332 | Forma de integração | Por um hub | 15_marketplaces.md | 7.9 | `13` |
| 333 | Quando | Etapa posterior à nota fiscal: etapa 7 | — | 7.9 | `13` |
| 334 | Quem valida o plano de contas | O contador externo atual; o dono devolve o modelo aprovado | 16_contabilidade.md | — | `14` |
| 335 | Filial entre as empresas | Sim: a conta corrente entre matriz e filiais fica ativa | 11_configuracoes.md, 16_contabilidade.md | (etapa 1) | `14` |
| 336 | Despesas compartilhadas | Rateadas entre as empresas no próprio lançamento | 03_financeiro.md, 10_controladoria.md, 16_contabilidade.md, arquitetura.md | 10.0 | `14` |
| 337 | Retiradas dos sócios | Distribuição de lucros (patrimônio líquido) | 03_financeiro.md | (etapa 1, 3) | `14` |
| 338 | Categoria 303 Patrimonial | Ignorar a pergunta: fica ligada ao imobilizado | — | — | `14` |
| 339 | Categoria 217 Racco Remessa | Ignorar a pergunta: fica em fretes sobre vendas | — | — | `14` |
| 340 | DAE da antecipação parcial do ICMS | Lançado com a nota de entrada e rateado no custo dos produtos | 06_compras.md, 16_contabilidade.md | 1.32 | `14` |
| 341 | Depreciação | As empresas não lançam (Simples Nacional): contas inativas | 10_controladoria.md, 16_contabilidade.md | (etapa 9) | `14` |
| 342 | Vendas a órgãos públicos | Sim: categoria 4 Vendas licitações, ligada à receita do canal | 04_vendas.md, 12_licitacoes.md | (etapa 1, 2, 4, 7) | `14` |
| 343 | Extrato de cada conta do plano | Consulta em tela e relatório, com débito e crédito desde o início (dec. 330) | 16_contabilidade.md | 1.40 | `14` |
| 344 | Kardex do produto | Tela e relatório com toda a movimentação do produto | 05_estoque.md | 1.28 | `14` |
| 345 | Destino da tarefa | Usuário, cada membro da equipe (uma tarefa por membro) ou a equipe (qualquer membro ass… | 14_tarefas.md | 2.2 | `14` |
| 346 | Plano de contas padrão | O modelo aprovado vira o padrão; o usuário altera depois da liberação | 16_contabilidade.md | 1.24 | `14` |
| 347 | Conta corrente compartilhada | Empresas participantes (inclusive todas); o relatório mostra todas as empresas | 03_financeiro.md, 16_contabilidade.md, arquitetura.md | 10.0 | `14` |
| 348 | Contabilidade da conta compartilhada | Usar contas compartilhadas sem acerto nem devolução de valores entre as empresas; ratei… | 03_financeiro.md, 16_contabilidade.md, arquitetura.md | 3.2, 10.0 | `14` |
| 349 | Verificação em duas etapas (M01) | Sem 2FA (mantida a dec. 83) | arquitetura.md | fora do escopo | `15` |
| 350 | Login por IP ou horário (M02) | Não: sai junto com as máquinas autorizadas | — | fora do escopo | `15` |
| 351 | Bloqueio por tentativas (M03) | 15 minutos após 5 tentativas erradas (já previsto) | arquitetura.md | (etapa 0, 1) | `15` |
| 352 | Perfis em árvore (M04) | Módulo, tela e ação, com ações especiais e a lista de usuários do perfil | 11_configuracoes.md | (etapa 1) | `15` |
| 353 | Liberação por outro usuário (M05) | Ação sem permissão é liberada por quem tem a permissão e é marcado "aprova liberações" | 04_vendas.md, 11_configuracoes.md, CLAUDE.md | 1.11, 1.13 | `15` |
| 354 | Parâmetros (M06) | Valor geral com sobrescrita por empresa, histórico, exportar e importar | 11_configuracoes.md | 1.12 | `15` |
| 355 | Canais de notificação (M07) | Sino, e-mail e Telegram (robô com Aprovar e Recusar) | 11_configuracoes.md, arquitetura.md | 0.12, 1.44 | `15` |
| 356 | Eventos iniciais (M08) | Pedidos de liberação e pedidos | 11_configuracoes.md, 14_tarefas.md | 1.13 | `15` |
| 357 | Filtros salvos (M09) | Com datas relativas, visibilidade e envio agendado por e-mail | 11_configuracoes.md, arquitetura.md | 1.43 | `15` |
| 358 | Grupo econômico (M10) | Opcional por cliente (já previsto, dec. 125) | 01_cadastro_pessoas.md | (etapa 1, 7) | `15` |
| 359 | Grupo de faturamento (M11) | Na etapa 3, junto com a fatura agrupada (dec. 193) | 04_vendas.md | 3.7 | `15` |
| 360 | Formas de pagamento por cliente (M12) | Continuam as regras definidas (dec. 128) | 01_cadastro_pessoas.md | (etapa 1, 7) | `15` |
| 361 | Empresas que vendem ao cliente (M13) | Não: todas vendem para todos | — | fora do escopo | `15` |
| 362 | Lembrete na venda (M14) | Aparece ao abrir orçamento e pedido | 01_cadastro_pessoas.md, 04_vendas.md | 1.17, 1.34 | `15` |
| 363 | E-mail do App (M15) | Serviço da Hostinger, no lugar do Google Workspace (dec. 302) | 11_configuracoes.md, arquitetura.md | 0.12, 1.12 | `15` |
| 364 | Responsável legal e documentos (M16) | Já previstos (dec. 161 e licitações) | 11_configuracoes.md, 12_licitacoes.md | (etapa 1, 2) | `15` |
| 365 | Contador (M17) | Pessoa com papel Contador, a mesma nas 6, ligada a cada empresa | 01_cadastro_pessoas.md, 11_configuracoes.md | 1.11 | `15` |
| 366 | Módulos por instalação (M18) | Para o futuro; a base é o módulo por empresa (dec. 249) | 11_configuracoes.md | (etapa 1) | `15` |
| 367 | Chat interno (M19) | Sem chat nem conversas: só tarefas (dec. 472) | 14_tarefas.md | fora do escopo | `15` |
| 368 | Consulta geral de auditoria (M20) | Período, usuário, operação, tabela, só diferenças, antes e depois | 11_configuracoes.md, arquitetura.md | 1.45 | `15` |
| 369 | Painel do administrador (M21) | Usuários, acessos, falhas de login, parâmetros alterados, vencimentos | 11_configuracoes.md | 1.45 | `15` |
| 370 | Feriados (M22) | Nacionais importados pela API (já previsto, dec. 153) | 11_configuracoes.md | (etapa 1) | `15` |
| 371 | Ambiente visível (M23) | Faixa de Desenvolvimento e Homologação e versão no rodapé | arquitetura.md | 1.8 | `15` |
| 372 | Telas sem print do Módulo Padrão (M24) | Não serão enviadas: itens descartados | — | fora do escopo | `15` |
| 373 | SPC (M25) | Não usa | — | fora do escopo | `15` |
| 374 | Crédito do cliente em outra empresa (M26) | Vale em qualquer empresa; empréstimo concedido na que aceitou e obtido na de origem | 03_financeiro.md, 04_vendas.md, 16_contabilidade.md, CLAUDE.md, arquitetura.md | 10.0 | `15` |
| 375 | Tabela de preço como desconto (M27) | Não | — | fora do escopo | `15` |
| 376 | Campos personalizados (M28) | Não (fora do escopo) | — | fora do escopo | `15` |
| 377 | Política de senha (M29) | Mínimo de 8 caracteres; o usuário cria a senha por link; o administrador nunca vê | 11_configuracoes.md, arquitetura.md | 1.7 | `15` |
| 378 | Sessão inativa (M30) | 30 minutos (antes 60) | 11_configuracoes.md, arquitetura.md | 1.7 | `15` |
| 379 | Usuário ligado à pessoa (M31) | Já previsto | 01_cadastro_pessoas.md | (etapa 1, 7) | `15` |
| 380 | E-mail integrado (M32) | Só histórico dos enviados e respostas na caixa real; a caixa nfe@ dá lugar à busca na S… | 11_configuracoes.md | 1.12 | `15` |
| 381 | Painel de vendas (M33) | Como o atual, por canal (B2B, balcão, marketplace e site, licitação), separado ou somado | 10_controladoria.md | 9.3 | `15` |
| 382 | Margem e markup (M34) | Margem = lucro ÷ venda; markup = lucro ÷ custo; margem mínima sobre a venda | 04_vendas.md, 10_controladoria.md | (etapa 1, 4, 7, 9) | `15` |
| 383 | DRE (M35) | Formato padrão, por competência, por empresa ou consolidado (já previsto) | 10_controladoria.md, 16_contabilidade.md | (etapa 9) | `15` |
| 384 | Forma e condição de pagamento (M36) | Separadas (já previsto) | 03_financeiro.md | (etapa 1, 3) | `15` |
| 385 | Taxas de cartão (M37) | Por adquirente, bandeira, modalidade e parcelas; Pix do Inter sem taxa | 03_financeiro.md | (etapa 1, 3) | `15` |
| 386 | Locais de estoque (M38) | Vários por empresa, com transferência (já previsto) | 05_estoque.md | (etapa 1) | `15` |
| 387 | Transferência entre empresas (M39) | Existe hoje (já previsto) | 05_estoque.md | (etapa 1) | `15` |
| 388 | Tabela de preço (M40) | Preço fixo e faixa por quantidade (já previsto) | 02_produtos.md, 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 389 | Desconto máximo (M41) | Limite de vendedor e de gerente, em cascata produto → grupo filho → grupo pai | 02_produtos.md, 04_vendas.md, 11_configuracoes.md, arquitetura.md | 1.21, 1.35 | `15` |
| 390 | Formação de preço (M42) | Simulador com custo, Simples, frete, comissão e margem; replicar para outras empresas | 02_produtos.md, 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 391 | Inventário (M43) | Celular, contagem cega, recontagem e ajuste com aprovação (já previsto) | 05_estoque.md | (etapa 1) | `15` |
| 392 | Promoção (M44) | Vale para todos os canais | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 393 | Sugestão de compra (M45) | Depois da etapa 1 (etapa 6) | 06_compras.md | (etapa 1, 6) | `15` |
| 394 | Ajuste manual de custo (M46) | Só pelo recálculo de custo desde uma data (já previsto) | 05_estoque.md | (etapa 1) | `15` |
| 395 | Ações em lote (M47) | Reajuste, inativação e troca de grupo, marca ou NCM, com prévia | 02_produtos.md, 04_vendas.md | 1.21 | `15` |
| 396 | Campos do produto (M48) | Ficam NCM, CEST, GTIN por embalagem, peso, fabricante, lote e código no fornecedor; sae… | 02_produtos.md | (etapa 1) | `15` |
| 397 | Telas sem print do Operacional (M49) | Não serão enviadas | — | fora do escopo | `15` |
| 398 | Metas (M50) | Por vendedor (já previsto) | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 399 | Conta bancária por empresa (M51) | Cada empresa tem a sua conta no Inter; as compartilhadas seguem as dec. 347 e 348 | 03_financeiro.md | (etapa 1, 3) | `15` |
| 400 | Bancos e extrato (M52) | Só o Inter, pela API; sem OFX | 03_financeiro.md, CLAUDE.md, arquitetura.md | (etapa 0, 1, 3) | `15` |
| 401 | Conciliação automática (M53) | Regras de classificação do extrato; Pix identifica o cliente | 03_financeiro.md | 3.2 | `15` |
| 402 | Centro de custo (M54) | Obrigatório | 03_financeiro.md, 11_configuracoes.md | 1.25 | `15` |
| 403 | Plano de contas (M55) | O dono envia depois da análise do contador (levantamento 14) | 16_contabilidade.md | — | `15` |
| 404 | Planilhas do sistema atual (M56) | Viram baixa em lote e borderô de pagamento com aprovação | 03_financeiro.md | 3.4 | `15` |
| 405 | Pagamentos (M57) | Código de barras e Pix copia e cola; aprova quem tem a permissão | 03_financeiro.md | 3.4 | `15` |
| 406 | Juros e multa (M58) | Lançados à mão na baixa | 03_financeiro.md, 11_configuracoes.md | 1.26 | `15` |
| 407 | Faturamento periódico (M59) | Pelo grupo de faturamento, juntando matriz e filiais do cliente | 04_vendas.md | 3.7 | `15` |
| 408 | Cobrança da carteira (M60) | O vendedor vê a cobrança dos clientes da sua carteira | 03_financeiro.md | 3.5 | `15` |
| 409 | Fluxo de caixa (M61) | Previsto com títulos, recorrentes, pedidos e licitações ganhas × realizado | 03_financeiro.md | 1.38 | `15` |
| 410 | Painel financeiro (M62) | A pagar, a receber, vencidos, saldos, inadimplência e último extrato | 10_controladoria.md | 9.3 | `15` |
| 411 | Telas sem print do Financeiro (M63) | Não serão enviadas | — | fora do escopo | `15` |
| 412 | Pedido de compra (M64) | Depois da etapa 1; aprovação por permissão, envio por e-mail, último custo | 06_compras.md | 6.1 | `15` |
| 413 | Cotação (M65) | Com mais de um fornecedor (já previsto) | 06_compras.md | (etapa 1, 6) | `15` |
| 414 | Solicitação de compra (M66) | Não: o comprador faz o pedido direto | 06_compras.md | 6.3 | `15` |
| 415 | Entrada pela SEFAZ (M67) | Notas contra o CNPJ, manifestação e vínculo ao pedido (já previsto) | 06_compras.md, 07_fiscal.md, 11_configuracoes.md | (etapa 1, 5, 6) | `15` |
| 416 | Conferência física (M68) | Cega pelo celular, com o código do fornecedor (já previsto) | 06_compras.md | (etapa 1, 6) | `15` |
| 417 | Conciliação de cartões (M69) | NSU, valor e data, com alerta de taxa diferente | 03_financeiro.md | (etapa 1, 3) | `15` |
| 418 | Painel 360: cabeçalho (M70) | Curva ABC, ranking, ciclo, próxima compra e temperatura | 04_vendas.md | 7.2 | `15` |
| 419 | Ciclo por grupo de produto (M71) | Sim | 04_vendas.md | 7.2, 7.3 | `15` |
| 420 | Painel 360: vendas (M72) | Totais, ticket, peso e pedidos; margem só para quem vê margem | 04_vendas.md | 7.2 | `15` |
| 421 | Painel 360: financeiro (M73) | Atraso, a vencer, limite usado, crédito, título mais antigo e prazo médio real | 04_vendas.md | 7.2 | `15` |
| 422 | Painel 360: rankings (M74) | Por vendedor e por fabricante | 04_vendas.md | 7.2 | `15` |
| 423 | Painel 360: mix e oportunidades (M75) | Top 50 produtos e oportunidades do segmento | 04_vendas.md | 7.2 | `15` |
| 424 | Painel 360: relacionamento (M76) | Linha do tempo e ações rápidas; WhatsApp registrado à mão | 04_vendas.md | 7.2 | `15` |
| 425 | Painel 360: alertas (M77) | Queda de 30% abaixo da média gera aviso | 04_vendas.md | 7.2, 7.3 | `15` |
| 426 | Painel 360: extras (M78) | Licitações, empenhos, devoluções, preço × tabela e canal | 04_vendas.md | 7.2 | `15` |
| 427 | Liberação sem expor senha (M79) | Telegram, sino ou código de 6 dígitos; expira em 10 minutos; ninguém aprova o próprio p… | 04_vendas.md, 11_configuracoes.md, arquitetura.md | 1.35, 1.44 | `15` |
| 428 | Dados bancários de fornecedor (M80) | Aprovação de outro usuário, aviso e 24 horas de carência | 01_cadastro_pessoas.md, 03_financeiro.md | 1.17, 3.4 | `15` |
| 429 | Separação de funções nos pagamentos (M81) | Não | — | fora do escopo | `15` |
| 430 | Avisos de acesso e sessões (M82) | Não | — | fora do escopo | `15` |
| 431 | Custo e margem (M83) | Só para quem tem as opções do usuário | 11_configuracoes.md, CLAUDE.md | (etapa 0, 1) | `15` |
| 432 | Segredos guardados (M84) | Criptografados, chave fora do banco, nunca exibidos | arquitetura.md | (etapa 0, 1) | `15` |
| 433 | Proteção do servidor (M85) | VPS, com Cloudflare gratuito na frente | arquitetura.md | 10.2 | `15` |
| 434 | Homologação com dados reais (M86) | Mascaramento obrigatório; integrações e Telegram desligados | arquitetura.md | 0.9 | `15` |
| 435 | Backup (M87) | 7 diários, 4 semanais e 12 mensais, criptografado e contínuo; RTO de 4 horas | arquitetura.md | 0.8 | `15` |
| 436 | Contingência do balcão (M88) | Sem contingência; os alertas ficam (dec. 480) | arquitetura.md | fora do escopo | `15` |
| 437 | LGPD (M89) | Não, por ora (dec. 301) | — | fora do escopo | `15` |
| 438 | Integrações e Telegram (M90) | Usuário técnico por integração; Telegram por código; dispensas por planilha (dec. 479) | 11_configuracoes.md, arquitetura.md | (etapa 0, 1) | `15` |
| 439 | Tela inicial por perfil (M91) | Sim | arquitetura.md | (etapa 0, 1) | `15` |
| 440 | Busca global (M92) | Sim, com Ctrl+K | arquitetura.md | 1.43 | `15` |
| 441 | Bloqueio que explica (M93) | Motivo claro e botão "Pedir liberação" | 11_configuracoes.md, arquitetura.md | (etapa 0, 1) | `15` |
| 442 | Empresa ativa visível (M94) | Nome e cor da empresa no topo | 11_configuracoes.md, arquitetura.md | 1.8, 1.11 | `15` |
| 443 | Listas (M95) | Colunas, totais, ações na linha e visões salvas | arquitetura.md | 1.9 | `15` |
| 444 | Formulários enxutos (M96) | Essencial primeiro; cliente novo só com o CNPJ; rascunho | 01_cadastro_pessoas.md, arquitetura.md | (etapa 0, 1, 7) | `15` |
| 445 | Celular (M97) | Painel 360, pedido, aprovações, inventário e conferência | arquitetura.md | (etapa 0, 1) | `15` |
| 446 | Nomes claros e ajuda (M98) | Termos novos e ajuda em cada tela | arquitetura.md | (etapa 0, 1) | `15` |
| 447 | Enviar com um clique (M99) | E-mail ou WhatsApp com texto pronto, com registro | 03_financeiro.md, 04_vendas.md, arquitetura.md | (etapa 0, 1, 3, 4, 7) | `15` |
| 448 | Notificações sem excesso (M100) | Na hora ou resumo diário, por evento | 11_configuracoes.md | 1.13 | `15` |
| 449 | Teclado (M101) | Atalhos do sistema atual (já previstos, dec. 281) | arquitetura.md | (etapa 0, 1) | `15` |
| 450 | Pedido rápido (M102) | Código, EAN ou nome; repetir; itens atrasados; colar lista | 04_vendas.md | 1.34 | `15` |
| 451 | Valores já preenchidos (M103) | Do último pedido do cliente | 04_vendas.md | 1.34 | `15` |
| 452 | Código de barras (M104) | Em tudo; o EAN da caixa lança a embalagem | 04_vendas.md, arquitetura.md | 1.34 | `15` |
| 453 | Troca de operador no balcão (M105) | PIN curto por operador | 04_vendas.md | 5.6 | `15` |
| 454 | Segundo plano (M106) | Relatórios, notas, boletos, SEFAZ e e-mails | arquitetura.md | (etapa 0, 1) | `15` |
| 455 | Painéis pré-calculados (M107) | Painéis a cada 15 minutos; Painel 360 de madrugada e ao faturar | 04_vendas.md, 10_controladoria.md | 7.2, 9.3 | `15` |
| 456 | Desempenho (M108) | Tela em até 1 segundo; busca em até 0,3 segundo | arquitetura.md | (etapa 0, 1) | `15` |
| 457 | Ordem do preço (M109) | Tabela → faixa ou promoção → desconto → margem → liberação (dec. 474) | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 458 | Margem que bloqueia (M110) | Margem de contribuição | 04_vendas.md | 1.35 | `15` |
| 459 | Crédito disponível (M111) | Limite − títulos em aberto − pedidos aprovados, e o grupo econômico | 03_financeiro.md | (etapa 1, 3) | `15` |
| 460 | Comissão em casos especiais (M112) | Devolução estorna; bonificação não comissiona; crédito de outra empresa comissiona pela… | 03_financeiro.md, 09_comissoes.md | 10.0 | `15` |
| 461 | Fechamentos travados (M113) | Já previstos (trava de movimentação e fechamento da comissão) | 09_comissoes.md, 11_configuracoes.md | (etapa 1, 4) | `15` |
| 462 | Etapas do pedido (M114) | Sim; validade do orçamento em parâmetro (7 dias) | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 463 | Transferência × venda entre empresas (M115) | Pela raiz do CNPJ (já previsto); confirmar com o contador | 05_estoque.md | (etapa 1) | `15` |
| 464 | Devoluções (M116) | Na empresa que vendeu; dinheiro ou Pix com aprovação; 7 dias (dec. 257) | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 465 | Lote e validade (M117) | FEFO, lote vencido bloqueado e aviso em parâmetro (já previsto) | 05_estoque.md | (etapa 1) | `15` |
| 466 | Licitação depois do ganho (M118) | Preço ganho travado, saldo da ata ou empenho, alerta de margem | 12_licitacoes.md | (etapa 2) | `15` |
| 467 | Carteira e televendas (M119) | Prazos em parâmetro; substituto com comissão dividida (dec. 476) | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 468 | Simples Nacional (M120) | Receita de 12 meses, aviso do limite e alíquota efetiva; confirmar com o contador | 07_fiscal.md | 5.2 | `15` |
| 469 | Sites e marketplaces (M121) | Falta definir (etapa 7) | 15_marketplaces.md | — | `15` |
| 470 | Histórico na migração (M122) | Não importa as vendas (dec. 481) | 13_implantacao.md | fora do escopo | `15` |
| 471 | Conferência fiscal antes de emitir (M123) | Sim | 02_produtos.md, 07_fiscal.md, arquitetura.md | 5.3 | `15` |
| 472 | Conversas internas | Não: só tarefas e processos, sem conversas; app `tarefas` | 08_logistica.md, 14_tarefas.md, CLAUDE.md, arquitetura.md | 2.1, 4.4 | `15` |
| 473 | Ações que nunca são liberadas | Dados bancários da própria pessoa, trava, perfis e permissões, títulos conciliados | 11_configuracoes.md | (etapa 1) | `15` |
| 474 | Promoção, desconto e margem | Faixa e promoção não somam; desconto sobre promoção só com liberação; promoção sem bloq… | 04_vendas.md | (etapa 1, 4, 7) | `15` |
| 475 | Comissão em licitação, desconto e tabela | Licitação comissiona pelo lucro, abatendo frete e despesas; desconto só reduz a base; s… | 09_comissoes.md, 12_licitacoes.md | 4.7 | `15` |
| 476 | Substituto da carteira | Sim, com a comissão dividida como no televendas | 04_vendas.md, 09_comissoes.md | 1.34, 4.7 | `15` |
| 477 | Desconto máximo por empresa | Pode variar por empresa, como a comissão | 02_produtos.md, 04_vendas.md | 1.22 | `15` |
| 478 | NF-e de várias vendas | Não: sem NF-e no lugar de NFC-e nem juntando vendas (revista) | 04_vendas.md, 07_fiscal.md, CLAUDE.md | fora do escopo | `15` |
| 479 | Dispensas e Telegram | A rotina continua gerando a planilha; Telegram sem limite de valor | 11_configuracoes.md, 12_licitacoes.md | (etapa 1, 2) | `15` |
| 480 | Alertas do servidor | Ficam, por e-mail e Telegram; só a contingência do balcão sai | arquitetura.md | 0.10 | `15` |
| 481 | Histórico de vendas na migração | Não importa as vendas; virada direta mantida | 13_implantacao.md | fora do escopo | `15` |
| 482 | Juros e multa no boleto | Não: as empresas não cobram juros; boleto sem instrução | 03_financeiro.md, 11_configuracoes.md | fora do escopo | `15` |
| 483 | Comissão de licitação: dados | Frete e outras despesas lançados no pedido; Simples pela alíquota; percentual por empresa | 04_vendas.md, 09_comissoes.md, 12_licitacoes.md | 4.7 | `15` |
| 484 | Título em duplicidade | Sim: aviso para o mesmo fornecedor, valor e vencimento; recusa da mesma linha digitável… | 03_financeiro.md | 1.25 | `16` |
| 485 | CNPJ não ativo na Receita | Sim: venda a prazo bloqueada, com liberação; reconsulta a cada 90 dias | 01_cadastro_pessoas.md, 02_produtos.md, 04_vendas.md | 1.16, 1.35, 1.46 | `16` |
| 486 | Venda perdida por falta de estoque | Sim: registro na etapa 1 e uso na sugestão de compra | 04_vendas.md, 06_compras.md | 1.36, 6.4 | `16` |
| 487 | Dias de pagamento a fornecedores | Não: paga sempre na data combinada com o fornecedor | 03_financeiro.md | fora do escopo | `16` |
| 488 | Pedido parado | Sim: aviso de pedido aprovado sem faturar e de reserva sem saída | 04_vendas.md, 05_estoque.md | 1.36 | `16` |
| 489 | Qualidade automática do código | Sim: mypy (com django-stubs) e pytest-cov no CI | CLAUDE.md, arquitetura.md | 1.14 | `16` |
| 490 | Contrato da API | Sim: drf-spectacular na etapa 7 | arquitetura.md | 7.8 | `16` |
| 491 | Fluxo do Claude Code | Antes de cada ponto, explica e sugere melhorias; desenvolve depois da resposta, com foc… | CLAUDE.md, arquitetura.md | (etapa 0, 1) | `16` |
| 492 | Aprovação do plano de contas | Aprovado pelo contador (2026-11-22); a linha do DRE de cada conta é o modelo do DRE | 10_controladoria.md, 16_contabilidade.md | 1.24 | `14` |
| 493 | Detalhe do DRE | Vendas, custo e lucro bruto abertos por categoria e por canal de venda | 04_vendas.md, 10_controladoria.md, 16_contabilidade.md | 9.1 | `14` |
| 494 | Categoria, canal e status 2 da venda | Categoria é o micro negócio (não o grupo de produto); em cada venda escolhem-se a categ… | 04_vendas.md, 10_controladoria.md | 1.34 | `14` |
| 495 | Status 2 da venda | Só para filtrar pedidos, independente dos outros filtros; alterável mesmo com o pedido… | 04_vendas.md, 10_controladoria.md | 1.34 | `14` |
| 496 | Cadastro de categoria e canal | Categoria única para todas as empresas, com as empresas em que pode ser usada; canal co… | 04_vendas.md | 1.34 | `14` |
| 497 | Formato do detalhe do DRE | Cada categoria com os seus canais abaixo, e o lucro bruto em destaque | 10_controladoria.md | 9.1 | `14` |
| 498 | Origem do pedido | Não há campo de origem: tudo fica em categoria e canal; cada fluxo automático (licitaçã… | 04_vendas.md, 12_licitacoes.md, 15_marketplaces.md | 2.8, 5.6 | `14` |
| 499 | Prontidão fiscal do cadastro | Sim: indicador "pronto para nota" e relatório Pendências fiscais desde a etapa 1, com a… | 01_cadastro_pessoas.md, 02_produtos.md, 07_fiscal.md, 13_implantacao.md, arquitetura.md | 1.16, 1.46, 5.3 | `17` |
| 500 | XMLs das notas do emissor atual | Não: fica como está (dec. 297) | — | fora do escopo | `17` |
| 501 | App de força de vendas | Sim: funciona sem sinal e registra a visita com hora e localização; continua na etapa 11 | 04_vendas.md, arquitetura.md | 7.8, 11.2 | `17` |
| 502 | Painel de sugestão de compra | Colunas: saldo em estoque, reservado, em pedidos, comprado a chegar, saldo futuro, médi… | 06_compras.md | 6.4 | `17` |
| 503 | Inventário rotativo programado | Sim: lista semanal pela curva ABC e acurácia do estoque, na etapa 8 | 05_estoque.md, 11_configuracoes.md | 1.47, 8.5 | `17` |
| 504 | Saldo flex do vendedor | Não implementar | 04_vendas.md, CLAUDE.md | fora do escopo | `17` |
| 505 | Cashback para clientes | Não precisa | 04_vendas.md, CLAUDE.md | fora do escopo | `17` |
| 506 | Média de vendas da sugestão de compra | Só os dias com estoque | 06_compras.md | 6.4 | `17` |
| 507 | Sócios em comum | Sim: sócios guardados pela consulta do CNPJ e aviso no cadastro e na liberação de crédi… | 01_cadastro_pessoas.md, 02_produtos.md, 04_vendas.md | 1.16, 1.46 | `17` |
| 508 | Estoque das outras empresas | Sim: disponível nas outras empresas liberadas ao usuário, só consulta, na consulta de s… | 04_vendas.md, 05_estoque.md, arquitetura.md | 10.0 | `18` |
| 509 | Pix dinâmico | Sim: no caixa do balcão, no pedido (gerar sempre, para enviar ao cliente, com o QR Code… | 03_financeiro.md, 04_vendas.md, arquitetura.md | 3.1, 5.6 | `18` |
| 510 | Criador de relatórios | Sim, na etapa 9 | 10_controladoria.md | 9.6 | `18` |
| 511 | Documento gerencial e documento fiscal | Todo pedido faturado gera o documento gerencial; o fiscal é um documento a mais, gerado… | 04_vendas.md, 07_fiscal.md, CLAUDE.md | 1.37, 5.3 | `18` |
| 512 | Marcador e status 2 | Um campo só, o marcador (opcional, com cor), alterável mesmo com o pedido finalizado; o… | 04_vendas.md, 08_logistica.md, 10_controladoria.md | 1.34 | `19` |
| 513 | Ajuda de cada tela | Retirada até o fim do projeto (ícone de ajuda e link da tela vazia); ajuda e manual na… | arquitetura.md | 11.9 | `19` |
| 514 | Fila de notas a emitir | Sim, na etapa 5, com aviso depois do prazo do parâmetro | 04_vendas.md, 07_fiscal.md, 11_configuracoes.md | 5.3 | `19` |
| 515 | Escopo da etapa 1 | Fechado: só muda por erro ou necessidade da piloto; próximo passo, a etapa 0 | CLAUDE.md | (etapa 0, 1) | `19` |
| 516 | Visual do sistema | Cores e logo da Mandey, pelo manual de identidade visual; tema num arquivo só, trocável… | CLAUDE.md, arquitetura.md | 1.8 | `20` |
| 517 | Tema da tela de exemplo | Aprovado como está: menu azul com o logo branco, laranja só nos destaques, situações em… | — | 0.15 | `20` |
| 518 | Nome abaixo da marca | No sistema, a marca sai sem "Distribuidora e Logística"; os arquivos recebidos ficam gu… | — | 1.8 | `20` |
| 519 | API fiscal | Spedy é a preferida do dono; confirmação na tarefa 4.10 | 07_fiscal.md, arquitetura.md | 4.10 | `21` |
| 520 | Escolha da API fiscal | Mantida a comparação de ao menos três na tarefa 4.10, de preferência com uma API que ta… | 07_fiscal.md, arquitetura.md | 4.10 | `21` |
| 521 | Consultar tributação (dec. 117) | Mantido; nos testes da tarefa 4.10, procurar outra API que dê a indicação de tributação… | 02_produtos.md, 07_fiscal.md, arquitetura.md | 4.10 | `21` |
| 522 | Formato do menu | Menu lateral recolhível como padrão, com ícone e texto; gaveta no tablet e no celular | 11_configuracoes.md, arquitetura.md | 1.8 | `20` |
| 523 | Servidor | Hostinger KVM 4 (4 vCPU, 16 GB, 200 GB NVMe), data center no Brasil, já com os 16 GB; K… | 13_implantacao.md, arquitetura.md | 0.1 | `22` |
| 524 | Assinatura digital de PDF | Sim, na etapa 2, com a pyHanko; certificado da empresa e da pessoa (A1) e conferência d… | 01_cadastro_pessoas.md, 04_vendas.md, 11_configuracoes.md, 12_licitacoes.md, arquitetura.md | 2.10 | `23` |
| 525 | Natureza de operação | Cadastro com movimenta estoque, gera financeiro e permite documento fiscal, pelo tipo d… | 04_vendas.md, 07_fiscal.md | 5.10 | `24` |
| 526 | Copiar pedido | Sim: cópia em rascunho, também para outro cliente, com os preços vigentes ou os origina… | 04_vendas.md | 1.34 | `24` |
| 527 | Entrada pela tela de manifesto | Dar entrada a partir da nota recebida, importando o XML, na etapa 5 (tarefa 5.7) | 06_compras.md, 07_fiscal.md | 5.7, 6.2 | `25` |
| 528 | Nota manual (tipo 1) | Entrada digitada com o modelo do documento: NF-e com chave obrigatória e conferida; not… | 06_compras.md, 07_fiscal.md | 1.32 | `25` |
| 529 | Grupo tributário por NCM e natureza | Sim: abas NCM + CEST e Natureza de operação, tipo dentro da natureza, linhas "Todos" co… | 02_produtos.md, 04_vendas.md, 07_fiscal.md | 5.2 | `26` |
| 530 | Melhorias nas parametrizações fiscais | Todas: vigência, conferência pela nota de compra (com a marca no fornecedor para ignora… | 01_cadastro_pessoas.md, 04_vendas.md, 06_compras.md, 07_fiscal.md | 1.12, 5.2, 5.3, 5.5, 5.7 | `26` |
| 531 | Perfis da natureza de operação | No cadastro da natureza, os perfis que podem usá-la | 04_vendas.md, 07_fiscal.md | 5.10 | `26` |
| 532 | Margem quando a alíquota do Simples do mês muda | Aba Margem no pedido, com a margem sem e com o Simples, para quem vê margem; pedido abe… | 04_vendas.md, 07_fiscal.md | 1.34, 1.35, 1.37 | `27` |
| 533 | Limite do Simples com sócios em comum | Sem aviso da receita somada das empresas com sócio em comum nem do sublimite; o aviso d… | 07_fiscal.md | fora do escopo | `27` |
| 534 | Reforma tributária na nota do Simples | Sim: a) alíquota do mês com as partes do ICMS, da CBS e do IBS; b) código de atividade… | 01_cadastro_pessoas.md, 07_fiscal.md | 1.12, 5.2, 5.3, 5.5 | `28` |
| 535 | Venda sem nota a partir da etapa 5 | Mantido o formato decidido: toda venda é faturada com o documento gerencial, baixa o es… | 07_fiscal.md, 08_logistica.md | 5.3 | `28` |
| 536 | MDF-e | Exigido nas entregas com a frota própria: entra na etapa 5 (tarefa 5.11), gerado a part… | 07_fiscal.md, 08_logistica.md, CLAUDE.md | 4.10, 5.11, 11.1 | `28` |
| 537 | Cliente: para que compra e quem é | Sim: a) "compra para" (revenda ou uso e consumo) no cadastro fiscal e no pedido; b) órg… | 01_cadastro_pessoas.md, 04_vendas.md, 07_fiscal.md | 1.16, 1.34, 5.6 | `28` |
| 538 | O que a nota tira sozinha do pedido | Sim, todos: modalidade do frete pela forma de entrega, presença pelo canal, meios de pa… | 04_vendas.md, 07_fiscal.md | 1.34, 5.3 | `28` |
| 539 | Antecipação e custo de entrada | Sim, todos: diferença de ICMS só de fora da Bahia; alíquota interna pelo grupo; antecip… | 04_vendas.md, 06_compras.md, 07_fiscal.md, 12_licitacoes.md | 1.32, 2.6, 5.2, 5.7 | `28` |
| 540 | Notas recebidas e devoluções | Sim, todos: ciência automática, devolução do cliente reconhecida e ligada à venda, natu… | 07_fiscal.md, 08_logistica.md | 5.5, 5.7 | `28` |
| 541 | Bonificação na mesma nota da venda | Não: notas diferentes; a bonificação continua em nota própria | 07_fiscal.md | fora do escopo | `28` |
| 542 | Usabilidade do fiscal | Sim, todos: espelho da nota no pedido, painel fiscal do mês, prazo de cancelamento à vi… | 02_produtos.md, 04_vendas.md, 07_fiscal.md | 5.2, 5.3, 5.4, 5.8 | `28` |
| 543 | Ações em lote do grupo tributário | Sim: a ação em lote troca o NCM e o CEST (o grupo vem junto); exceção em lote com permi… | 02_produtos.md | 5.2 | `28` |
| 544 | Notas fiscais antes das etapas 2 a 4 | Não: o volume é pequeno; mantida a ordem, com a escolha da API na tarefa 4.10 e as nota… | — | fora do escopo | `29` |
| 545 | Proteções do desenvolvimento no mesmo servidor | a: sem cota de disco; b: sim — hooks do Claude Code (ruff a cada arquivo editado e test… | arquitetura.md | 1.1 | `29` |
| 546 | Pendências de dados na implantação | Sim: valores sugeridos dos parâmetros, categorias, canais, marcadores, contas, caixas,… | — | 1.42 | `29` |
| 547 | Adiantar a etapa 0 | Sim: guia do servidor (tarefas 0.1 a 0.6), modelo de dados da etapa 1 (tarefa 0.14) e p… | — | 0.1, 0.14, 0.15 | `29` |
| 548 | Roteiro de homologação por bloco | Sim: roteiro curto para os usuários-chave no fim de cada bloco da etapa 1 | arquitetura.md | (etapa 0, 1) | `29` |
| 549 | E-mail para o contador | Sim: um e-mail com todas as dúvidas do contador, por prazo | — | — | `29` |
| 550 | Origem documental do estoque | Painel no formato Kardex: o documento de cada movimento e os totais com documento fisca… | 05_estoque.md | 1.28, 5.3 | `29` |
| 551 | Cloudflare | Não é obrigatório agora: entra no fim do desenvolvimento (tarefa 10.2); até lá, o HTTPS… | arquitetura.md | 0.1, 10.2 | `29` |
| 552 | Aprovação por bloco | Sim: plano do bloco aprovado de uma vez, num pull request em `docs/blocos/`; commit e p… | CLAUDE.md, arquitetura.md | 0.5, 0.6, 1.1 | `30` |
| 553 | Plano do Claude | Max, com o upgrade da conta em avaliação pelo dono; o Ultra só se o dono passar a revis… | arquitetura.md | 0.4 | `30` |
| 554 | Recursos entre empresas | Só quando a segunda empresa entrar, na tarefa 10.0: conta compartilhada, rateio entre e… | 02_produtos.md, 03_financeiro.md, 04_vendas.md, 05_estoque.md, 16_contabilidade.md, CLAUDE.md, arquitetura.md | 1.24, 10.0 | `30` |
| 555 | Etapa 1 em duas partes | Sim: 1A até a virada (tarefas 1.1 a 1.42) e 1B logo depois (tarefas 1.43 a 1.50), com C… | CLAUDE.md, arquitetura.md | 1.8, 1.13 | `30` |
| 556 | Tela genérica de tabela simples | Sim: um componente de listagem e formulário para as cerca de 20 tabelas simples (tarefa… | arquitetura.md | 1.9, 1.15 | `30` |
| 557 | Protótipo como base das telas | Sim: o HTML aprovado com a equipe é o ponto de partida dos templates (tarefas 1.8 e 1.9) | CLAUDE.md, arquitetura.md | 1.8, 1.9 | `30` |
| 558 | Remote Control (acompanhar pelo celular) | Sim: no guia (tarefa 0.5), no Pro ou no Max, com os avisos no celular e só aparelhos ve… | arquitetura.md | 0.5 | `30` |
| 559 | Bloco em série | Sim: `/executar-bloco` faz as tarefas do bloco em série, cada uma num subagente (`imple… | CLAUDE.md, arquitetura.md | 0.5 | `30` |
| 560 | Revisor automático | Sim: o subagente `revisor` confere as regras do `CLAUDE.md` antes de cada pull request;… | CLAUDE.md, arquitetura.md | 0.5 | `30` |
| 561 | Relatórios por configuração | Sim, com exportação em XLSX: componente único de relatório (tarefa 1.10), base do criad… | 10_controladoria.md, arquitetura.md | 1.10, 1.38, 9.6 | `30` |
| 562 | Importação direto do B2Click | Não: a importação continua pela planilha modelo do App (dec. 292 mantida) | 13_implantacao.md | fora do escopo | `30` |
| 563 | Testes rápidos | Sim: banco de teste reaproveitado, hash de senha rápido nos testes e `pytest-xdist` apr… | arquitetura.md | 1.1 | `30` |
| 564 | Proteção da `main` no GitHub | A conta do GitHub é gratuita: valem as travas do servidor, e o CI só publica o merge de… | arquitetura.md | 1.14 | `30` |
| 565 | Encontro de contas na etapa 1 | 1A, antes da virada: tarefa 1.27, com o fluxo de caixa e o relatório de vencimentos pas… | 03_financeiro.md, 16_contabilidade.md | 1.27, 3.6 | `31` |
| 566 | Orçamento com as abas do pedido | Sim: abas Pagamento (várias formas; a condição sai do cabeçalho), Entrega e frete e Mar… | 04_vendas.md | 1.33 | `32` |
| 567 | Frete no orçamento e no pedido | Sim: tipo de entrega, rota e modalidade, cobrar frete do cliente (sim ou não) com o val… | 04_vendas.md | 1.34 | `32` |
| 568 | Endereço de entrega | Sim: escolhido entre os endereços do cliente ou incluído na hora, gravado no cadastro dele | 04_vendas.md | 1.34 | `32` |
| 569 | Margem na tela do orçamento e do pedido | Sim: margem sem impostos e com impostos (o Simples), em %, nos itens, no rodapé e na ab… | 04_vendas.md | 1.34 | `32` |
| 570 | Frete na margem | Sim, no orçamento e no pedido: o frete entra só na margem do documento inteiro, não na… | 04_vendas.md | 1.34, 1.35, 4.2 | `32` |
| 571 | Usuários que entram no servidor | Só o `admin` e o `dev`: o root entra uma única vez, pela senha, para criar o `admin`, e… | arquitetura.md | 0.1, 0.2 | `33` |
| 573 | Nome do sistema e nomes técnicos | De "ERP" para App em tudo: todos os documentos, inclusive o histórico do levantamento e… | CLAUDE.md, arquitetura.md | (etapa 0, 1) | `33` |

A decisão 91 não tem linha numerada: foi respondida nas linhas "—" do levantamento 01 (Mapa de Cotação e vínculo órgão × cliente).
