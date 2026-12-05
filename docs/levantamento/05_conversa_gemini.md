# Levantamento 05 — Conversa com o Gemini (planejamento de App)

Conversa enviada pelo dono em 2026-11-17 (150 trocas, telas de dois sistemas: um sistema de **posto de combustível**
usado como modelo e o SuasVendas). As imagens não vieram no arquivo; a análise usa o texto das respostas.
O que já está na base não é repetido aqui. Situação: **respondido em 2026-11-17** (153 a 209).

## Já está na base (nada a fazer)
Consulta de CNPJ e CEP; usuário com várias empresas, vários perfis somados e empresa padrão; bloqueio após 5 tentativas;
grupo econômico com trava dupla; anexos com validade e aviso; segmento; grupos pai e filho com margem e comissão em cascata;
embalagens com fator; FEFO; consulta de tributação; contagem cega; ponto de pedido e sugestão de compra; pedido de compra com
aprovação por valor; manifestação do destinatário; conferência cega; plano de contas em árvore (só analíticas recebem
lançamento); transferência entre contas; conciliação Inter/OFX; recebíveis de cartão; DRE com detalhe por lançamento;
painel de cobrança com histórico e próximo contato; orçamento como etapa do pedido; volumetria; tipos de entrega;
bloqueios com fila de aprovação; divisão de comissão televendas × representante; canal de venda; Painel 360; ciclo de recompra;
cobertura da carteira; montagem de carga com peso e m³; Pendente Financeiro; comprovante de entrega no celular; IBS/CBS.

## Mantidas as decisões anteriores (o Gemini sugeria o contrário)
Sem endereçamento WMS; arquivos em disco local (sem S3); sem SPED; sem régua automática; sem CNAB; sem perfil por empresa;
sem herança de perfis; matriz e filial → grupo econômico; sem rede de clientes; sem mix por cliente; sem comissão mista;
sem envio automático ao contador; sem chat online; sem validade mínima por cliente; sem produtos correlacionados;
custo médio (sem FIFO por lote); **sem alteração retroativa de custo**; roteirização automática só no futuro.

## Descartado por ser de posto de combustível
Bomba, bico, RFID, ANP, SCANC, SUFRAMA, PDV touch, vale-brinde e fidelidade, Ticket Car, carta-frete, placa do cliente
no pedido, tabela de preço por horário.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 153 | Feriados e dia útil | Sim | `11_configuracoes.md` |
| 154 | Trava de movimentação por empresa | Sim | `11_configuracoes.md` |
| 155 | Histórico de senhas | Sim, as 2 últimas | `11_configuracoes.md` |
| 156 | Log de acesso | Só o log | `11_configuracoes.md` |
| 157 | Mudança de perfil ou permissão | Só registra | `11_configuracoes.md` |
| 158 | Liberação com senha do supervisor | Não: pedido fica bloqueado e vai para a fila | `11_configuracoes.md` |
| 159 | Central de chamados internos | Depois | `11_configuracoes.md`, `14_tarefas.md` |
| 160 | E-mail por empresa e função | Sim | `11_configuracoes.md` |
| 161 | Abas Contador e Responsável legal | Sim | `11_configuracoes.md` |
| 162 | Acesso do contador | Não | `11_configuracoes.md` |
| 163 | Segmento sugere tabela e condição | Sim | `01_cadastro_pessoas.md` |
| 164 | Metas por segmento | Não | — |
| 165 | Fabricante separado da marca | Não: um campo só (marca = fabricante) | `02_produtos.md` |
| 166 | Score de pontualidade | Sim | `01_cadastro_pessoas.md` |
| 167 | Motivo em limite e desbloqueio | Sim | `01_cadastro_pessoas.md` |
| 168 | Alerta do grupo econômico | Sim, 80% | `01_cadastro_pessoas.md`, `11_configuracoes.md` |
| 169 | Cliente bloqueado comprando à vista | Sim | `01_cadastro_pessoas.md`, `04_vendas.md` |
| 170 | Documento de fornecedor vencido | Sim | `01_cadastro_pessoas.md`, `06_compras.md` |
| 171 | Anexo confidencial | Sim | `01_cadastro_pessoas.md` |
| 172 | Regras da forma de pagamento | Não | — |
| 173 | Tabela por forma de pagamento e perfil | Sim | — |
| 174 | Histórico de preço | Sim | `02_produtos.md` |
| 175 | Ouro, Prata e Bronze | Sim | `01_cadastro_pessoas.md` |
| 176 | Potencial de compra | Sim | `01_cadastro_pessoas.md` |
| 177 | Unidade tributável | Não | `02_produtos.md` |
| 178 | Kit físico | Só kit virtual | `02_produtos.md` |
| 179 | Local que pode vender | Não | `05_estoque.md` |
| 180 | Aceite na transferência entre locais | Não | `05_estoque.md` |
| 181 | Dupla contagem no inventário | Não | `05_estoque.md` |
| 182 | Importar contagem do coletor | Sim | `05_estoque.md` |
| 183 | Custo retroativo e demonstrativo de custo | Demonstrativo do custo médio; recálculo desde uma data (decisão 211) | `05_estoque.md` |
| 184 | Teto de verba na sugestão | Não | `06_compras.md` |
| 185 | Operações do pedido de compra | Sim | `06_compras.md` |
| 186 | Adiantamento a fornecedor | Sim | `06_compras.md` |
| 187 | Últimas 3 compras do item | Sim | `04_vendas.md` |
| 188 | Itens avulsos no orçamento | Sim | `04_vendas.md` |
| 189 | Categoria de venda | Sim | `04_vendas.md` |
| 190 | Marcador no pedido | Sim | `04_vendas.md` |
| 191 | Anexos no pedido | Sim | `04_vendas.md` |
| 192 | Margem mínima do pedido | Sim | `04_vendas.md`, `11_configuracoes.md` |
| 193 | Fatura mensal agrupada | Sim | `04_vendas.md` |
| 194 | Orçamentos parados | Sim, 7 dias (parâmetro) | `04_vendas.md`, `11_configuracoes.md` |
| 195 | Tarefas por setor | Sim | `04_vendas.md`, `14_tarefas.md` |
| 196 | Metas diárias de execução | Sim | `04_vendas.md`, `11_configuracoes.md` |
| 197 | CNH e exame toxicológico | Sim (CNH e exame bloqueiam) | `01_cadastro_pessoas.md`, `08_logistica.md` |
| 198 | Licenciamento do veículo | Sim | `01_cadastro_pessoas.md` |
| 199 | GPS no comprovante | Sim | `08_logistica.md` |
| 200 | Encontro de contas | Sim, inclusive entre pessoas diferentes (só permissão especial, sem anexo) | `03_financeiro.md` |
| 201 | Ajustes no título | Sim | `03_financeiro.md` |
| 202 | Empréstimos e adiantamentos | Sim | `03_financeiro.md` |
| 203 | Recibo | Sim, opcional (impressão na consulta) | `03_financeiro.md` |
| 204 | Pagamento em lote e DDA | Sim; DDA retirado. Dados para pagamento (boleto ou Pix) no título a pagar, com validações (decisão 210) | `03_financeiro.md` |
| 205 | Painel de conciliação | Sim, em painel (débito, crédito, transferência, Pix) | `03_financeiro.md` |
| 206 | Previsão de saldo negativo | Não | `03_financeiro.md` |
| 207 | Orçado × realizado | Sim | `03_financeiro.md` |
| 208 | Centro de custo em árvore e rateio | Sim | `03_financeiro.md` |
| 209 | Desdobrar e agrupar títulos | Sim | `03_financeiro.md` |
| 210 | Dados para pagamento no título | Sim: dados para pagamento no título a pagar (boleto ou Pix), com validações | `01_cadastro_pessoas.md`, `03_financeiro.md` |
| 211 | Recálculo de custo desde uma data | Recalcular desde a data: vendas usam o custo do dia corrigido | `05_estoque.md` |
