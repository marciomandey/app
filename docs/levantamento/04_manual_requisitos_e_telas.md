# Levantamento 04 — Manual de requisitos, escopo e mapeamento de telas (App B2B para distribuidoras)

Documento enviado pelo dono em 2026-11-16. Módulos: clientes, comercial e CRM, produtos e tributação, logística e cargas,
financeiro e apoio. Telas: cadastro de cliente PJ, Painel 360, cadastro de produto, emissão de pedido, manutenção de pedidos e romaneios.
A maior parte já estava na base; abaixo, só o que era novo ou mexia em decisões.

## Incluídos sem objeção
| Item | Onde ficou |
| --- | --- |
| Semáforo de estoque no item do pedido; frete CIF/FOB; endereço de cobrança | `04_vendas.md` |
| Filtros por cidade, bairro, transportadora e "sem carga" na expedição | `08_logistica.md` |
| Situação cadastral na Receita, gravada na consulta do CNPJ | `01_cadastro_pessoas.md` |
| Motivo obrigatório do orçamento perdido e relatório | `04_vendas.md` |
| Estoque máximo como teto da sugestão de compra | `02_produtos.md`, `06_compras.md` |

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 125 | Matriz e filial de clientes | Não. **Grupo econômico**: qualquer CNPJ, limite de cada CNPJ + limite global do grupo | `01_cadastro_pessoas.md`, `03_financeiro.md` |
| 126 | Rede de clientes | Não: o segmento já atende | — |
| 127 | Mix de produtos por cliente | Não | — |
| 128 | Formas de pagamento autorizadas | Sim, só quando a opção do cliente estiver marcada | `01_cadastro_pessoas.md`, `04_vendas.md` |
| 129 | Status comercial automático | Sim | `01_cadastro_pessoas.md` |
| 130 | Latitude e longitude | Sim, com ajuste da localização exata pelo Google Maps | `01_cadastro_pessoas.md` |
| 131 | Contato recebe cópia do pedido | Sim | `01_cadastro_pessoas.md` |
| 132 | Painel 360 do cliente | Sim | `04_vendas.md` |
| 133 | Ciclo de compra e previsão de recompra | Sim | `04_vendas.md` |
| 134 | Tarefas, anotações e linha do tempo | Sim | `04_vendas.md` |
| 135 | Voz para texto | Sim, com o recurso gratuito do navegador | `04_vendas.md` |
| 136 | Cobertura da carteira no dia | Sim | `04_vendas.md` |
| 137 | Funil de negócios | Não: o orçamento basta | `04_vendas.md` |
| 138 | Cubagem (m³) | Sim | `02_produtos.md`, `08_logistica.md` |
| 139 | Lucro desejado no produto | Sim, no produto, grupo filho ou grupo pai (cascata) | `02_produtos.md` |
| 140 | Estoque em veículo (pronta-entrega) | Não há pronta-entrega | — |
| 141 | Carga antes ou depois de faturar | A carga é montada antes de faturar | `08_logistica.md`, `04_vendas.md` |
| 142 | Pendente Financeiro e trava no romaneio | Sim, quando o cliente está bloqueado | `08_logistica.md`, `04_vendas.md` |
| 143 | Envio automático ao contador | Não: download e envio manual | `07_fiscal.md` |
| 144 | Comissão mista | Sem mista: por venda ou por recebimento | `09_comissoes.md` |
| 145 | Felicitações de aniversário | Lista do dia com botão de WhatsApp | `04_vendas.md` |
| 146 | Chat online | Retirar o chat | — |
| 147 | Atraso de um CNPJ bloqueia o grupo econômico | Sim | `01_cadastro_pessoas.md`, `03_financeiro.md` |
| 148 | Dias sem compra para Inativo | Parâmetro, padrão 60 dias | `11_configuracoes.md` |
| 149 | Ciclo de compra: 6 compras e tolerância de 20% | Sim | `04_vendas.md`, `11_configuracoes.md` |
| 150 | Pendente Financeiro: entra na carga, não separa nem fatura, carga não fecha | Confirmado | `08_logistica.md`, `04_vendas.md` |
| 151 | Comissão sem modo misto | Confirmado | `09_comissoes.md` |
| 152 | Lucro desejado | Percentual sobre o custo | `02_produtos.md` |
