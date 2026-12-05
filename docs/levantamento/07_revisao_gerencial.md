# Levantamento 07 — Revisão da base por Gerente de Requisitos, de Desenvolvimento e de Negócio (2026-11-17)

Foco: distribuidora B2B com logística própria e terceirizada. Situação: **respondido em 2026-11-17** (243 a 267); respostas 268 a 273 no fim.

## Corrigido direto (higiene da documentação)
- `03_financeiro.md` e tarefa 10.4 (numeração antiga do plano): pagamento a fornecedores pela API já está no escopo (decisão 204), não é mais "futuro".
- `09_comissoes.md`: dúvida já respondida em `04_vendas.md` (comissão de pedidos faturados fica com o antigo dono da carteira).

## Feito sem objeção ("salvo objeção")
Catálogo de permissões e perfis padrão; catálogo de parâmetros com valores padrão sugeridos; dúvidas em aberto consolidadas
por quem responde (dono, contador, implantação); glossário; matriz de rastreabilidade (decisão → especificação → tarefa);
diagramas de estados (pedido, viagem/romaneio, título, devolução, PCE); catálogo de rotinas agendadas com tela de monitoramento;
teste de fluxo completo por etapa; regra de acesso da viagem com várias empresas.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 243 | Divisão em etapas | Sim, com etapas definidas pelo dono (0 a 11) | `04_vendas.md` |
| 244 | Infraestrutura antes da etapa 1 | Sim, infraestrutura antes da etapa 1 | `plano_construcao.md` |
| 245 | Backup contínuo | Sim | `plano_construcao.md` |
| 246 | Monitor externo | Sim | `plano_construcao.md` |
| 247 | Escolha da API fiscal | Na etapa 2; fim da etapa 1 libera a piloto só com documento gerencial (depois movida para a etapa 4, dec. 274) | `plano_construcao.md` |
| 248 | Dependências aprovadas | Sim | `plano_construcao.md` |
| 249 | Módulos ligados por empresa | Sim | `11_configuracoes.md` |
| 250 | App do motorista sem sinal | Sim | `08_logistica.md` |
| 251 | Fotos: tamanho e retenção | Sim, 5 anos | `plano_construcao.md` |
| 252 | Dimensionamento | 10 usuários e 3 motoristas | `plano_construcao.md` |
| 253 | Equipamentos | Celular como coletor, Galaxy Tab S10, Elgin L42 Pro Full, Epson TM-T20 | `plano_construcao.md` |
| 254 | CLAUDE.md enxuto | Sim | `plano_construcao.md` |
| 255 | NF-e em lote ao faturar a carga | Sim | `04_vendas.md`, `07_fiscal.md` |
| 256 | Limite do cliente novo | Limite zero | `01_cadastro_pessoas.md`, `13_implantacao.md` |
| 257 | Prazo de devolução | Sim, 7 dias | `02_produtos.md`, `04_vendas.md` |
| 258 | Empresa piloto | Mandey (empresa 1) | `plano_construcao.md` |
| 259 | Migração de dados | Pessoas, produtos, saldos de estoque com custo e títulos em aberto | `13_implantacao.md` |
| 260 | Virada | Qualquer dia (sem documento fiscal) | `plano_construcao.md` |
| 261 | Bonificação de fornecedor | Custo zero | `05_estoque.md`, `06_compras.md` |
| 262 | Verbas de fornecedor | Não | `plano_construcao.md` |
| 263 | Comissão fora da folha | Todas as comissões são pagas fora da folha | `09_comissoes.md` |
| 264 | Retenções do frete | Inicialmente sem nenhuma retenção | `09_comissoes.md` |
| 265 | Jornada do motorista | No app do motorista | `08_logistica.md` |
| 266 | Linha de base | Não precisa | `plano_construcao.md` |
| 267 | Mapa da carga e app entrega a entrega | Sim; no app o motorista carrega a carga e segue entrega a entrega | `08_logistica.md` |

## Feito nesta rodada (itens "salvo objeção")
`docs/permissoes.md`, `docs/parametros.md`, `docs/duvidas_em_aberto.md`, `docs/glossario.md`, `docs/rastreabilidade.md`,
`docs/estados.md`, `docs/rotinas.md`, teste de fluxo por etapa no plano, regra de acesso da viagem (`08_logistica.md`).

## Respostas das perguntas 268 a 272 e ajuste das etapas
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 268 | Comissões na etapa 1 | Pode deixar como está (etapa 4) | `plano_construcao.md` |
| 269 | Leitura pela câmera | Sim, ZXing aprovada | `plano_construcao.md` |
| 270 | Etiquetas | Tamanhos definidos no desenvolvimento | `arquitetura.md` |
| 271 | XML na entrada | Deixar para a etapa 6 | `06_compras.md` |
| 272 | Balcão até a NFC-e | Venda gerencial | `04_vendas.md` |
| 273 | Ajuste das etapas | Inventário e recálculo de custo, orçamento e pedido completo na etapa 1; licitações na etapa 2; Inter, conciliações, financeiro completo e API fiscal na etapa 3 | `plano_construcao.md`, `04_vendas.md` |
| 274 | Ajuste das etapas (2) | Venda direta no balcão na etapa 5; cheques na etapa 4; escolha da API fiscal na etapa 4 | `plano_construcao.md`, `04_vendas.md`, `07_fiscal.md` |
