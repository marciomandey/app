# Levantamento 22 — Escolha do servidor (VPS) (2026-11-23)

Pedido do dono: escolher o VPS da tarefa 0.1. Requisitos (`arquitetura.md`, 6.1): Ubuntu 24.04 LTS, data center no Brasil, 4 vCPU,
16 GB de memória na virada e 200 GB de disco, para 10 usuários simultâneos e 3 motoristas, somando as empresas (dec. 252).
Situação: **respondido em 2026-11-23** (523).

## Opções comparadas (preços das páginas públicas, em 2026-11-23)
| Opção | Configuração | Preço por mês | Renovação |
| --- | --- | --- | --- |
| Hostinger KVM 4 | 4 vCPU, 16 GB, 200 GB NVMe, 16 TB de banda | R$ 59,99 (24 meses pagos à vista: R$ 1.439,76) | R$ 149,99 |
| Hostinger KVM 8 | 8 vCPU, 32 GB, 400 GB NVMe | R$ 119,99 (24 meses: R$ 2.879,76) | R$ 259,99 |
| Locaweb VPS 16 GB | 6 vCPU, 16 GB, 250 GB | R$ 125,90 (24 meses) | R$ 243,92 |
| Locaweb VPS 8 GB | 4 vCPU, 8 GB, 200 GB | R$ 63,90 (24 meses) | R$ 124,72 |
| Vultr | 6 vCPU, 16 GB, 320 GB | US$ 80 (em dólar, com IOF e câmbio) | igual |
| Contabo | — | sem servidor confirmado em São Paulo | — |

Hostinger: data center no Brasil (cidade a confirmar com o suporte), Pix e boleto, backup semanal automático sem custo, 30 dias para
reembolso. O upgrade de plano é feito no painel, em até 10 minutos, mantendo os arquivos; disco, memória e CPU sobem juntos. O
KVM 8 é o último degrau (sem upgrade depois dele) e o painel não oferece downgrade.

## KVM 8 é necessário?
Não, por ora. Estimativa de memória no pico, com os três ambientes no ar: produção cerca de 5 GB, homologação cerca de 2 GB,
desenvolvimento com Claude Code e testes cerca de 4 GB, sistema cerca de 1 a 2 GB — em torno de 12 GB dos 16 GB. 4 vCPU atendem os
10 usuários simultâneos. O disco é o que cresce primeiro (fotos dos motoristas: 15 a 20 GB por ano). Começar no KVM 4 deixa o KVM 8
como próximo passo, sem migrar.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 523 | Servidor | Hostinger KVM 4 (4 vCPU, 16 GB, 200 GB NVMe), data center no Brasil, já com os 16 GB; KVM 8 pelo painel quando o monitor indicar | `arquitetura.md`, `plano_construcao.md`, `13_implantacao.md` |

## Respostas (2026-11-23)
- **523:** vamos com a Hostinger e o KVM 4. Pergunta do dono: existe necessidade de pegar o KVM 8? Resposta acima (não, por ora).

## Perguntas feitas (523)

**523.** Fico com a Hostinger KVM 4 no Brasil e atualizo a arquitetura e a tarefa 0.1, já com os 16 GB desde o início?
