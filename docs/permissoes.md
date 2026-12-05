# Permissões e perfis padrão

## 1. Como funciona
- **Permissões de cadastro e consulta:** as permissões padrão do Django por model (ver, incluir, alterar e, nos cadastros, inativar).
  Cada tela exige pelo menos "ver" do módulo; o menu mostra só o que o usuário pode ver e os **módulos ligados** na empresa ativa.
- **Permissões especiais:** ações de negócio, criadas como permissões próprias (`Meta.permissions`) no app indicado. Lista abaixo.
- **Perfis:** grupos de permissões. O usuário pode ter vários perfis; as permissões se **somam** e valem em todas as empresas
  liberadas para ele. Os perfis padrão abaixo são criados na instalação e o administrador pode ajustá-los.
- **Alçadas** ficam no perfil (nível de desconto — Vendedor ou Gerente, dec. 389 —, valor máximo de aprovação de compra, valor máximo de liberação de crédito);
  vale a maior entre os perfis do usuário.
- **Não são permissões:** "vê custo", "vê margem" e "vê resultado" ficam no cadastro de cada usuário (`ve_custo`, `ve_margem`, `ve_resultado`).
  Também fica no cadastro do usuário a marcação **"aprova liberações de outro usuário"** (`aprova_liberacoes`, dec. 353): libera quem a
  tem e tem a permissão da ação.
- Toda permissão especial usada gera registro em `LogAcaoSensivel` quando a ação é sensível.

## 2. Permissões especiais

| Código | Libera | Especificação | Etapa |
| --- | --- | --- | --- |
| `core.gerenciar_usuarios` | Usuários, perfis e empresas liberadas | 11 | 1 |
| `core.alterar_parametros` | Alterar parâmetros por empresa e gerais | 11 | 1 |
| `core.informar_aliquota_simples` | Informar a alíquota do Simples do mês e as partes dela | 07 | 1 |
| `core.gerir_trava_movimentacao` | Incluir ou recuar a trava de movimentação | 11 | 1 |
| `core.gerir_modulos` | Ligar e desligar módulos por empresa | 11 | 1 |
| `core.ver_auditoria` | Relatório de ações sensíveis e log de acesso | 11 | 1 |
| `core.ver_rotinas` | Tela de rotinas agendadas e reexecução manual | `docs/rotinas.md` | 1 |
| `core.assinar_com_certificado_empresa` | Assinar documentos com o certificado digital da empresa (e-CNPJ) | 11 | 2 |
| `cadastros.inativar_pessoa` | Inativar pessoa | 01 | 1 |
| `cadastros.alterar_limite_credito` | Alterar limite do cliente e do grupo econômico (com motivo) | 01 | 1 |
| `cadastros.bloquear_cliente` | Bloquear e desbloquear cliente manualmente (com motivo) | 01 | 1 |
| `cadastros.exportar_pessoas` | Exportar listagens de pessoas, contatos e motoristas (dec. 301) | 01, arquitetura 3.3 | 1 |
| `cadastros.aprovar_dados_bancarios` | Aprovar inclusão ou alteração de conta bancária e chave Pix de fornecedor (dec. 428) | 01 | 1 |
| `cadastros.ver_anexo_confidencial` | Ver, baixar e alterar anexos confidenciais | 01 | 1 |
| `cadastros.alterar_preco` | Alterar preços de venda e tabelas de preço | 02, 04 | 1 |
| `cadastros.importar_tabela_ncm` | Importar a tabela NCM oficial (dec. 499) | 02 | 1 |
| `estoque.ajustar_estoque` | Ajuste manual de estoque (com motivo) | 05 | 1 |
| `estoque.trocar_lote` | Trocar o lote sugerido por FEFO | 05, 08 | 1 |
| `estoque.liberar_reserva` | Liberar reserva manualmente | 05 | 1 |
| `estoque.recalcular_custo` | Recálculo de custo desde uma data | 05 | 1 |
| `financeiro.baixar_titulo` | Baixar títulos | 03 | 1 |
| `financeiro.estornar_baixa` | Estornar baixa | 03 | 1 |
| `financeiro.cancelar_titulo` | Cancelar título (com motivo) | 03 | 1 |
| `financeiro.ajustar_titulo` | Acréscimo, desconto e ajuste no título | 03 | 1 |
| `financeiro.ajustar_conta` | Ajuste manual em conta corrente ou caixa | 03 | 1 |
| `financeiro.ajustar_credito` | Lançar ou ajustar crédito de cliente à mão (com motivo) | 03 | 1 |
| `financeiro.devolver_credito` | Devolver crédito do cliente em dinheiro (gera título a pagar) | 03 | 1 |
| `financeiro.conferir_caixa` | Conferir e fechar caixa com diferença | 03 | 1 |
| `financeiro.ver_fluxo_consolidado` | Fluxo de caixa consolidado das empresas liberadas | 03 | 1 |
| `financeiro.desfazer_conciliacao` | Desfazer conciliação (com motivo) | 03 | 3 |
| `financeiro.aprovar_pagamento` | Enviar lote de pagamentos ao Inter | 03 | 3 |
| `financeiro.encontro_entre_pessoas` | Encontro de contas entre pessoas diferentes | 03 | 1 |
| `financeiro.liberar_pagamento_divergente` | Enviar pagamento com favorecido diferente do fornecedor | 03 | 3 |
| `vendas.liberar_credito` | Liberar bloqueio de cliente e de crédito | 04 | 1 |
| `vendas.cancelar_pedido_faturado` | Cancelar pedido faturado (com estornos) | 04 | 1 |
| `vendas.liberar_margem` | Liberar margem do item e do pedido | 04 | 1 |
| `vendas.liberar_desconto` | Liberar desconto acima do limite do gerente (dec. 389) | 04 | 1 |
| `vendas.liberar_pedido_minimo` | Liberar pedido abaixo do mínimo | 04 | 1 |
| `vendas.bonificar` | Bonificar itens e liberar bonificação acima do limite | 04 | 1 |
| `vendas.decidir_corte` | Decidir corte com saldo ou aguardar estoque | 04 | 1 |
| `vendas.lancar_para_outro_vendedor` | Lançar pedido em nome de outro vendedor ou representante (dec. 296) | 04 | 1 |
| `vendas.gerir_carteiras` | Atribuir e transferir carteiras; ver todas as agendas e coberturas | 04 | 1 |
| `vendas.excluir_item_aprovado` | Excluir item de pedido aprovado | 04 | 1 |
| `vendas.aprovar_devolucao` | Aprovar devolução e troca | 04 | 4 |
| `vendas.devolucao_fora_regra` | Devolução depois do prazo ou de produto que não aceita devolução | 04 | 4 |
| `vendas.fechar_comissoes` | Conferir, ajustar e fechar comissões | 09 | 4 |
| `vendas.ver_comissoes_todos` | Ver o extrato de comissões de todos | 09 | 4 |
| `logistica.liberar_excesso_carga` | Liberar carga acima da capacidade do veículo | 08 | 4 |
| `logistica.dispensar_conferencia_carregamento` | Dispensar a conferência do carregamento | 08 | 4 |
| `logistica.dispensar_conferencia_retorno` | Conferir o retorno manualmente ou dispensar | 08 | 4 |
| `logistica.alterar_carga_faturada` | Incluir ou retirar pedido de carga já faturada | 08 | 4 |
| `logistica.app_motorista` | Acesso ao app do motorista (só as viagens dele) | 08 | 4 |
| `fiscal.emitir_nota` | Emitir, reenviar e inutilizar notas | 07 | 5 |
| `fiscal.cancelar_nota` | Cancelar nota e emitir carta de correção | 07 | 5 |
| `fiscal.ajustar_tributacao_documento` | Ajustar a tributação sugerida num documento | 07 | 5 |
| `fiscal.gerir_naturezas` | Cadastrar e alterar naturezas de operação | 07 | 5 |
| `fiscal.registrar_de_acordo_matriz` | Registrar o "de acordo" do contador na matriz fiscal | 07 | 5 |
| `fiscal.gerir_grupos` | Cadastrar e alterar grupos tributários (NCMs e regras) e a exceção tributária do produto | 07 | 5 |
| `compras.aprovar_pedido` | Aprovar pedido de compra acima do limite | 06 | 6 |
| `compras.resolver_divergencia` | Resolver divergência no recebimento; liberar fornecedor bloqueado | 06 | 6 |
| `licitacoes.cotar` | Lançar e alterar cotações | 12 | 2 |
| `licitacoes.importar_planilhas` | Importar as planilhas de dispensas e de resultados | 12 | 2 |
| `licitacoes.liberar_preco` | Liberar valor para participar abaixo da margem padrão | 12 | 2 |
| `tarefas.configurar` | Equipes, tipos de tarefa e modelos de processo | 14 | 2 |
| `tarefas.ver_todas` | Consultar qualquer tarefa e processo, com registro (dec. 323) | 14 | 2 |
| `contabilidade.configurar` | Plano de contas, de-para, contas de sistema e regras de contabilização | 16 | 1 |
| `contabilidade.lancar_manual` | Lançamento contábil manual e estorno (com motivo) | 16 | 1 |
| `controladoria.painel_vendas` | Painel de Vendas | 10 | 9 |
| `controladoria.painel_financeiro` | Painel Financeiro | 10 | 9 |
| `controladoria.criar_relatorio` | Criar e compartilhar relatórios no criador de relatórios (dec. 510) | 10 | 9 |

## 3. Perfis padrão

| Perfil | Para quem | Módulos (ver, incluir, alterar) | Permissões especiais |
| --- | --- | --- | --- |
| **Administrador** | Dono e TI | Todos | Todas |
| **Diretoria** | Sócios e gerente geral | Todos (consulta) | Liberações de vendas (inclusive `vendas.liberar_desconto`), crédito e margem; `financeiro.aprovar_pagamento`, `ver_fluxo_consolidado`; `cadastros.alterar_limite_credito`, `bloquear_cliente`, `exportar_pessoas`, `aprovar_dados_bancarios`; `compras.aprovar_pedido`; `licitacoes.liberar_preco`; `core.ver_auditoria`; `tarefas.ver_todas`; painéis |
| **Supervisor de vendas** | Gestor comercial | Vendas, clientes, consulta de estoque e preços | `vendas.liberar_margem`, `liberar_pedido_minimo`, `bonificar`, `decidir_corte`, `gerir_carteiras`, `lancar_para_outro_vendedor`, `aprovar_devolucao`, `ver_comissoes_todos`; `cadastros.alterar_preco`; `controladoria.painel_vendas` |
| **Vendedor / Representante** | Externos | Clientes da própria carteira, orçamentos e pedidos próprios, consulta de estoque e preço | — |
| **Televendas** | Operadores e vendedores internos | Clientes, agenda, orçamentos e pedidos | `vendas.lancar_para_outro_vendedor` |
| **Financeiro** | Contas a pagar e a receber | Financeiro completo, consulta de vendas e compras | `financeiro.*` (exceto `aprovar_pagamento`), `contabilidade.lancar_manual`, `vendas.liberar_credito`, `cadastros.bloquear_cliente`, `vendas.fechar_comissoes`, `controladoria.painel_financeiro` |
| **Cobrança** | Time interno de cobrança | Títulos a receber, painel de cobrança, clientes (consulta) | `financeiro.baixar_titulo` |
| **Caixa / Balcão** | Atendimento no balcão | Venda gerencial e de balcão, caixa | `financeiro.baixar_titulo` |
| **Compras** | Compradores | Compras, fornecedores, entrada de mercadoria, consulta de estoque | — |
| **Depósito** | Estoquistas, separadores e conferentes | Estoque, entrada de mercadoria, separação, conferência, inventário | — |
| **Logística** | Expedição | Cargas, viagens, acerto, transportadoras, frota | `logistica.liberar_excesso_carga`, `dispensar_conferencia_carregamento`, `dispensar_conferencia_retorno`, `alterar_carga_faturada`; `estoque.trocar_lote` |
| **Motorista** | Motoristas | Só o app do motorista | `logistica.app_motorista` |
| **Licitações** | Equipe de licitações | Licitações, clientes (órgãos), consulta de produtos | `licitacoes.cotar`, `importar_planilhas`, `core.assinar_com_certificado_empresa` |
| **Fiscal** | Faturamento (etapa 5) | Fiscal, consulta de vendas e compras | `fiscal.*` |
| **Contador** | Contador da empresa, nas empresas liberadas (dec. 542) | Fiscal, contabilidade e relatórios (consulta) e o pacote do mês | `core.informar_aliquota_simples`, `fiscal.registrar_de_acordo_matriz` |

Sugestão para as opções do usuário: "vê custo" e "vê margem" para Diretoria, Supervisor, Financeiro e Compras;
"vê resultado" só para Diretoria e Administrador. A decisão é feita usuário a usuário.
