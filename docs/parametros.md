# Parâmetros do sistema

Regras numéricas nunca ficam fixas no código: o sistema lê o parâmetro pela função única de `core/services.py`.
**Escopo:** *Geral* vale para todas as empresas (`ParametroGeral`); *Empresa* tem um valor geral e pode ser sobrescrito em cada empresa (`ParametroEmpresa`; sem valor na empresa, vale o geral, dec. 354).
**Padrão:** valor criado na instalação. "(decisão N)" foi definido pelo dono; "sugerido" é proposta a confirmar na implantação.
Alterar parâmetro exige `core.alterar_parametros` e grava `LogAcaoSensivel`.

## Cadastros
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `codigo_pessoa_inicial` | Geral | 100001 (decisões 307 e 308) | Primeiro código automático de pessoa (cliente, fornecedor e demais papéis): todos com 6 dígitos (01) |
| `codigo_produto_inicial` | Geral | 100001 (decisões 307 e 308) | Primeiro código automático de produto: todos com 6 dígitos (02) |
| `similaridade_produtos_parecidos` | Geral | 0,6 (sugerido) | Semelhança mínima da descrição (`pg_trgm`) no relatório de produtos parecidos e na conferência das demais empresas (02, 13) |
| `dias_reconsulta_cnpj` / `meses_compra_reconsulta_cnpj` | Geral | 90 / 12 (dec. 485) | Reconsulta da situação do CNPJ dos clientes que compraram no período (01) |

Os dois só valem para cima: com um valor menor que o último código já gerado, a sequência continua de onde está e nunca repete código.
Depois da importação, a sequência continua do maior código importado (`13_implantacao.md`).

## Vendas e comercial
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `pedido_minimo_geral` | Empresa | 0 = sem mínimo (sugerido) | Bloqueio de pedido mínimo (04) |
| `validade_orcamento_dias` | Empresa | 7 (sugerido) | Orçamento vence sozinho (04) |
| `orcamento_parado_dias` | Geral | 7 (decisão 194) | Aviso de orçamento sem retorno (04) |
| `dias_pedido_aprovado_sem_faturar` | Empresa | 3 (sugerido) | Aviso de pedido aprovado e não faturado (04, dec. 488) |
| `fluxo_licitacao_categoria` / `fluxo_licitacao_canal` | Empresa | definir na implantação (ex.: Governo) | Categoria e canal fixos do pedido gerado de licitação (04, 12, dec. 498) |
| `fluxo_balcao_categoria` / `fluxo_balcao_canal` | Empresa | definir na implantação (ex.: Pessoa Física B2C e Presencial) | Categoria e canal fixos da venda direta no balcão (04, dec. 498) |
| `dias_reserva_sem_saida` | Empresa | 7 (sugerido) | Aviso de reserva sem saída (05, dec. 488) |
| `limite_bonificacao_percentual` | Empresa | 0 = toda bonificação precisa de aprovação (sugerido) | Bloqueio de bonificação (04) |
| `margem_minima_pedido_percentual` | Geral | vazio = sem bloqueio (sugerido) | Bloqueio de margem do pedido (decisão 192) |
| `frete_estimado_janela_dias` | Empresa | 90 (decisão 233) | Custo médio de entrega por kg da rota; sem histórico, média da empresa (decisão 242) |
| `exige_conferencia_antes_faturar` | Empresa | sim | Separação e conferência (08) |
| `dias_lote_perto_vencimento` | Empresa | 30 (sugerido) | Promoção de lote perto do vencimento (04) |
| `desconto_lote_perto_vencimento` | Empresa | 10% (sugerido) | Idem |
| `prazo_devolucao_dias` | Geral | 7 (decisão 257) | Devolução só até o prazo (04) |
| `dias_sem_venda_carteira_vencer` | Geral | 90 (sugerido) | Carteira vence e o cliente vai para o televendas (04) |
| `dias_aviso_carteira_vencer` | Geral | 10 (sugerido) | Aviso ao dono da carteira (04) |
| `dias_sem_compra_agenda_televendas` | Geral | 30 (sugerido) | Cliente entra na lista do dia (04) |
| `fator_ciclo_quente` / `fator_ciclo_morno` | Geral | 1 / 2 (dec. 418) | Temperatura de compra do Painel 360: até 1 ciclo sem comprar, quente; até 2, morno; acima, frio (04) |
| `percentual_queda_compras_aviso` | Geral | 30 (dec. 425) | Queda de compras que gera aviso ao dono da carteira (04) |
| `dias_sem_compra_para_inativo` | Geral | 60 (decisão 148) | Status comercial Inativo (01) |
| `ciclo_compras_consideradas` | Geral | 6 (decisão 149) | Ciclo médio de compra (04) |
| `ciclo_tolerancia_percentual` | Geral | 20% (decisão 149) | Aviso de cliente atrasado no ciclo (04) |
| `horario_aviso_metas_diarias` | Geral | 16:00 (sugerido) | Aviso de meta diária abaixo (04) |
| `alerta_grupo_economico_percentual` | Geral | 80% (decisão 168) | Aviso de uso do limite do grupo (01) |
| `meses_reanalise_credito` | Geral | 6 (sugerido) | Aviso de consulta Serasa antiga (01) |
| `curva_abc_cortes` | Geral | 80 / 15 / 5 | Curva ABC e Ouro, Prata, Bronze (10, 01) |
| `divisao_comissao_carteira_percentual` | Geral | 50% para o dono da carteira (sugerido) | Divisão televendas × carteira (09) |

## Comissões
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `comissao_gerada_por` | Empresa | recebimento | Por recebimento ou por venda (09) |
| `dias_atraso_estorno_comissao` | Empresa | 30 (sugerido) | No modo por venda, estorna a comissão de título vencido (09) |
| `percentual_comissao_licitacao` | Empresa | definir na implantação | Comissão sobre o lucro da venda de licitação (09, dec. 475 e 483) |
| `dia_fechamento_comissao` / `dia_pagamento_comissao` | Geral | segunda / sexta | Fechamento semanal (09) |

## Estoque e compras
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `permite_estoque_negativo` | Empresa | não | Venda e saída sem saldo (05) |
| `tolerancia_inventario_percentual` | Empresa | 2% (sugerido) | Recontagem no inventário (05) |
| `dias_aviso_validade_lote` | Empresa | 30 (sugerido) | Aviso de lote perto do vencimento (05) |
| `validade_minima_recebimento_dias` | Empresa | 0 = sem bloqueio (sugerido) | Recebimento (06) |
| `valor_aprovacao_pedido_compra` | Empresa | R$ 10.000,00 (sugerido) | Pedido de compra acima exige aprovação (06) |
| `tolerancia_preco_recebimento_percentual` | Empresa | 1% (sugerido) | Divergência de preço (06) |
| `tolerancia_quantidade_recebimento_percentual` | Empresa | 0% (sugerido) | Divergência de quantidade (06) |
| `sugestao_periodo_analise_dias` | Empresa | 90 (sugerido) | Venda média diária (06) |
| `sugestao_dias_cobertura` | Empresa | 30 (sugerido) | Sugestão de compra (06) |
| `dias_contagem_curva_a` | Empresa | 30 | Rotativo programado: classe A contada a cada N dias (05, dec. 503) |
| `dias_contagem_curva_b` | Empresa | 90 | Idem, classe B (05, dec. 503) |
| `dias_contagem_curva_c` | Empresa | 180 | Idem, classe C e produtos sem classe (05, dec. 503) |
| `limite_itens_contagem_semana` | Empresa | 100 (sugerido) | Máximo de itens na lista semanal do rotativo (05, dec. 503) |
| `vencimento_dae_antecipacao` | Empresa | dia 25 do mês seguinte (confirmar com o contador) | Título do DAE da antecipação parcial do ICMS (06, dec. 340) |
| `pessoa_sefaz` | Geral | definir na implantação | Pessoa dos títulos do DAE: Secretaria da Fazenda da Bahia (06) |

## Financeiro
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `horas_validade_pix` | Empresa | 72 (sugerido) | Validade do Pix dinâmico do pedido e da cobrança (03, 04, dec. 509) |
| `minutos_validade_pix_caixa` | Empresa | 15 (sugerido) | Validade do Pix dinâmico no caixa do balcão (04, dec. 509) |
| `segundos_consulta_pix_caixa` | Geral | 5 (sugerido) | Intervalo da consulta ao banco enquanto o QR do caixa está na tela (04, dec. 509) |
| `centro_custo_padrao` | Empresa | definir na implantação | Centro de custo dos lançamentos automáticos quando a categoria não tem (03, dec. 402) |
| `horas_carencia_dados_bancarios` | Geral | 24 (dec. 428) | Pagamento para conta ou chave Pix nova de fornecedor só depois da carência (01, 03) |
| `categoria_financeira_venda`, `categoria_compra_mercadoria`, `categoria_frete_cobrado` | Empresa | modelo: 1 (Mandey), 200, 61 (decisão 317) | Títulos da venda faturada, da entrada de mercadoria e frete cobrado (03) |
| `categoria_financeira_licitacao` | Empresa | modelo: 4 (dec. 342) | Conta de receita do pedido gerado de licitação (04, 12) |
| `categoria_juros_recebidos`, `categoria_juros_pagos` | Empresa | modelo: 52, 262 | Juros e multa na baixa (03) |
| `categoria_desconto_concedido`, `categoria_desconto_obtido` | Empresa | modelo: 263, 53 | Desconto na baixa (03) |
| `categoria_sobra_caixa`, `categoria_falta_caixa` | Empresa | modelo: 62, 220 | Diferença no fechamento do caixa (03) |
| `categoria_taxa_cartao` | Empresa | modelo: 213 | Taxa dos recebíveis de cartão (03, etapa 3) |
| `categoria_implantacao_receber`, `categoria_implantacao_pagar` | Empresa | modelo: 901, 902 | Títulos importados na implantação (13) |
| `categoria_emprestimo_obtido`, `categoria_emprestimo_concedido` | Empresa | modelo: 601, 701 | Principal dos empréstimos (03, etapa 3) |
| `categoria_comissoes` | Empresa | conta a criar no modelo | Títulos de comissão (09, etapa 4) |
| `ajuste_vencimento_dia_nao_util` | Empresa | próximo dia útil (decisão 153) | Vencimento em fim de semana ou feriado (03) |
| `horizonte_recorrentes_meses` | Empresa | 12 (sugerido) | Títulos previstos das despesas recorrentes (03) |
| `orcamento_alerta_percentual` | Empresa | 90% (sugerido) | Aviso do orçado × realizado antes de estourar (03) |

## Contabilidade (`16_contabilidade.md`)
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `conta_contabil_clientes`, `conta_contabil_contas_receber` | Empresa | 1.1.2.01.01 e 1.1.2.02.01 (`docs/dados/plano_de_contas.csv`) | Contrapartida dos títulos a receber de venda e manuais |
| `conta_contabil_fornecedores`, `conta_contabil_contas_pagar` | Empresa | 2.1.2.01.01 e 2.1.2.02.01 | Contrapartida dos títulos a pagar de compra e manuais (sem contrapartida na categoria) |
| `conta_contabil_adiantamento_clientes`, `conta_contabil_creditos_clientes` | Empresa | 2.1.2.03.01 e 2.1.2.03.02 | Antecipados e créditos do cliente |
| `conta_contabil_estoque`, `conta_contabil_cmv`, `conta_contabil_bonificacoes` | Empresa | 1.1.3.01.01, 3.2.1.01.01 e 3.3.1.04.01 | Estoque, custo das vendas e itens bonificados |
| `conta_contabil_perdas_estoque`, `conta_contabil_sobras_estoque` | Empresa | 3.2.1.01.03 e 3.2.1.01.04 | Ajustes e inventário |
| `conta_contabil_saldo_implantacao` | Empresa | 2.3.9.01.01 | Lançamentos de abertura (13) |
| `conta_contabil_icms_antecipacao` | Empresa | 2.1.4.01.02 | Diferença de ICMS das compras de outros estados, somada ao custo de entrada (06) |

As contas de sistema das etapas seguintes (cartões, cheques, comissões, vendas e transferências entre empresas, IBS e CBS, marketplaces, encerramento) estão
na coluna `conta_sistema` de `docs/dados/plano_de_contas.csv` e entram aqui com as suas tarefas.

## Fiscal
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `percentual_aviso_limite_simples` | Empresa | 80 (sugerido) | Aviso da receita de 12 meses perto do limite do Simples (07) |
| `limite_nfce_sem_identificacao` | Empresa | confirmar com o contador | Venda de balcão sem CPF/CNPJ (07) |
| `largura_cupom_mm` | Empresa | 80 | Cupom na Epson TM-T20 (07) |
| `dias_aviso_certificado_a1` | Empresa | 30 (sugerido) | Aviso de vencimento do certificado (11) |
| `dias_mdfe_aberto_pendencia` | Empresa | 2 (sugerido; MDF-e é futuro) | Pendência de MDF-e sem encerrar (07) |
| `horas_aviso_nota_a_emitir` | Empresa | 24 (sugerido) | Aviso de pedido na fila Notas a emitir (07, dec. 514) |
| `dias_aviso_nota_sem_entrada` | Empresa | 5 (sugerido) | Aviso de nota recebida sem entrada (07, dec. 540) |
| `horas_cancelamento_nfe` | Geral | 24 (confirmar com o contador) | Prazo de cancelamento da NF-e mostrado na tela (07, dec. 542) |
| `minutos_cancelamento_nfce` | Geral | confirmar com o contador | Prazo de cancelamento da NFC-e mostrado na tela (07, dec. 542) |

## Licitações
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `margem_padrao_licitacao` | Geral | 15% (decisão 97) | Valor para participar = cotação × (1 + margem) (12) |
| `validade_cotacao_dias` | Geral | 15 (decisão 96) | Cotação vence (12) |
| `aliquota_icms_bahia` | Geral | 20,5 | Custo do Mapa de Cotação e custo de entrada do Simples (12, 06) |
| `fator_desconto_icms` | Geral | 0,8 | Idem |
| `horas_aguardando_resultado` | Geral | 1 | PCE entra em "aguardando resultado" após o término (12) |
| `dias_espera_resultado` | Geral | 1, D+1 (decisão 98) | PCE sem resultado é encerrada como "sem ganho" (12) |

## Logística
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `rateio_custo_viagem` | Empresa | por peso (sugerido; ou por valor) | Custo da viagem entre as entregas e entre as empresas (08) |
| `dias_aviso_licenciamento` | Geral | 30 (sugerido) | Aviso de licenciamento do veículo (01) |
| `dias_cobranca_comprovante_transportadora` | Empresa | 5 (sugerido) | Despacho sem comprovante além do prazo (08) |

## Tarefas
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `segundos_atualizacao_tarefas` | Geral | 20 (sugerido) | Atualização da lista de tarefas e do contador de novidades (14) |
| `minutos_correcao_comentario` | Geral | 15 (sugerido) | Prazo para corrigir um comentário da tarefa (14) |

## Sistema e segurança
| Parâmetro | Escopo | Padrão | Uso |
| --- | --- | --- | --- |
| `tentativas_login_bloqueio` / `minutos_bloqueio_login` | Geral | 5 / 15 (sugerido) | Bloqueio por tentativas (arquitetura 2.5) |
| `minutos_sessao_inativa` | Geral | 30 (dec. 378) | Sessão expira sem uso (motorista: 12 horas) |
| `tamanho_minimo_senha` | Geral | 8 (dec. 377) | Senha do usuário (arquitetura 2.5) |
| `minutos_validade_liberacao` | Geral | 10 (dec. 427) | Liberação por outro usuário e código de uso único (11) |
| `minutos_atualizacao_paineis` | Geral | 15 (dec. 455) | Pré-cálculo dos painéis de vendas e financeiro (10) |
| `historico_senhas` | Geral | 2 (decisão 155) | Nova senha não repete as últimas |
| `dias_log_acesso` | Geral | 90 (decisão 156) | Log de acesso do usuário |
| `retencao_fotos_anos` | Geral | 5 (decisão 251) | Fotos do app do motorista |
| `dias_aviso_documentos` | Geral | 10 | Padrão de antecedência dos anexos com validade (01) |
