# Levantamento 06 — Revisão da base como analista de requisitos e de negócio (2026-11-17)

Foco: distribuidora B2B com entrega por frota própria, terceirizados e transportadoras. Situação: **respondido em 2026-11-17**.

## Inconsistências encontradas
- Corrigida: `08_logistica.md` ainda dizia que CNH vencida só gera aviso; vale a decisão 197 (bloqueia).
- Resolvida (212): frete do terceirizado pode ser contado duas vezes (título do frete combinado + custo da viagem no retorno).
- Resolvida (213): CT-e lançado como despesa da venda também em pedido FOB.
- Resolvida (214): situação "Reentrega" existe, mas não há fluxo.
- Resolvida (215): capacidade do veículo só avisa; o levantamento 04 pedia travar.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 212 | Frete do terceirizado | Frete fechado (título na saída) ou variável (adiantamento e fechamento no retorno) | `08_logistica.md` |
| 213 | Documentos fiscais de frete (CT-e, FOB) | Sem documentos fiscais de frete agora; sistema preparado | `06_compras.md`, `07_fiscal.md`, `08_logistica.md` |
| 214 | Reentrega | Sim | `08_logistica.md` |
| 215 | Capacidade do veículo | Sim (bloqueia, libera com permissão) | `08_logistica.md` |
| 216 | Viagem com várias empresas e MDF-e | Sim; MDF-e futuro, preparado | `07_fiscal.md`, `08_logistica.md` |
| 217 | Gestão da frota | Sim | `08_logistica.md` |
| 218 | Adiantamento de viagem | Sim | `08_logistica.md` |
| 219 | Despesas da viagem | Não; despesas livres no acerto (plano de contas, descrição, valor) | `08_logistica.md` |
| 220 | Conferência do carregamento | Sim, com permissão para dispensar | `08_logistica.md` |
| 221 | Janela de recebimento | Sim | `01_cadastro_pessoas.md`, `08_logistica.md` |
| 222 | Horário de corte por rota | Não | — |
| 223 | Aviso de saída para entrega | Sim | `08_logistica.md` |
| 224 | Fotos da entrega e atesto | Fotos da entrega e da nota assinada pelo motorista | `08_logistica.md` |
| 225 | Pagamento na entrega | Sim | `01_cadastro_pessoas.md`, `04_vendas.md`, `08_logistica.md` |
| 226 | Tabela de frete | Não (só se houver transportadora com API) | `08_logistica.md` |
| 227 | Prazo da transportadora | Sim | `01_cadastro_pessoas.md`, `08_logistica.md` |
| 228 | Avaria no transporte | Sim | `08_logistica.md` |
| 229 | Canhotos pendentes | Sim | `08_logistica.md` |
| 230 | Conferência do retorno | Sim, com opção manual e permissão | `04_vendas.md`, `08_logistica.md` |
| 231 | Coleta de devolução | Sim | `08_logistica.md` |
| 232 | Paletes e vasilhames | Não | — |
| 233 | Frete estimado na margem | Sim | `04_vendas.md` |
| 234 | Indicadores de logística | Sim | `10_controladoria.md` |
| 235 | Painel em tempo real | Sim | `08_logistica.md` |
| 236 | Tempo de ciclo do pedido | Não | — |
| 237 | Prioridade na separação | Sim | `08_logistica.md` |
| 238 | Produtividade do depósito | Sim | `08_logistica.md` |
| 239 | Reposição entre locais | Sim, entre locais/depósitos | `08_logistica.md` |
| 240 | Pedidos gerenciais na carga | Não precisa | — |
| 241 | Seguro no MDF-e | Não precisa | — |
| 242 | Frete estimado de rota sem histórico | Rota sem histórico: média geral da empresa | `04_vendas.md` |
