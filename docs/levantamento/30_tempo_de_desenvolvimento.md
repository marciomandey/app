# Levantamento 30 — Menos tempo de desenvolvimento (2026-11-29)

Perguntas do dono: "qual melhoria sugere para o tempo de desenvolvimento ser menor?" (propostas 552 a 557) e, depois de aceitá-las,
"existe mais algum formato para otimizar?" (propostas 558 a 564).
Situação: **respondido em 2026-11-29** (552 a 564); o upgrade da conta para o Max continua em avaliação (553).

## Avaliação
O que mais pesa no prazo não é o Claude Code escrever o código: é a **espera** (o plano de cada tarefa aguardando aprovação, o commit
aguardando autorização, o limite do plano parando o trabalho) e a **revisão** do dono. As propostas 552 a 557 cortam a espera e o
volume de trabalho antes da virada; as 558 a 564 atacam a espera fora do horário, o tempo de revisão e a virada.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 552 | Aprovação por bloco | Sim: plano do bloco aprovado de uma vez, num pull request em `docs/blocos/`; commit e pull request de cada tarefa sem pedir, com o merge sempre do dono; sugestões em `docs/sugestoes.md`, lidas uma vez por semana; comandos `/bloco`, `/tarefa` e `/conferir` | `CLAUDE.md`, `arquitetura.md`, `plano_construcao.md`, `guia_servidor_etapa0.md` |
| 553 | Plano do Claude | Max, com o upgrade da conta em avaliação pelo dono; o Ultra só se o dono passar a revisar duas tarefas em paralelo | `arquitetura.md`, `guia_servidor_etapa0.md` |
| 554 | Recursos entre empresas | Só quando a segunda empresa entrar, na tarefa 10.0: conta compartilhada, rateio entre empresas, crédito do cliente usado em outra empresa, disponível nas outras empresas e replicar para outras empresas; o núcleo multiempresa (isolamento) continua na etapa 1 | `CLAUDE.md`, `arquitetura.md`, `02_produtos.md`, `03_financeiro.md`, `04_vendas.md`, `05_estoque.md`, `16_contabilidade.md`, `plano_construcao.md` |
| 555 | Etapa 1 em duas partes | Sim: 1A até a virada (tarefas 1.1 a 1.42) e 1B logo depois (tarefas 1.43 a 1.50), com Ctrl+K, favoritos e recentes, colunas e filtros salvos, Telegram, consulta de auditoria e painel do administrador, Qualidade dos cadastros, inventário rotativo, pedido por planilha, etiquetas e os relatórios além dos básicos; contabilidade e recálculo de custo ficam na 1A | `plano_construcao.md`, `arquitetura.md`, `CLAUDE.md` |
| 556 | Tela genérica de tabela simples | Sim: um componente de listagem e formulário para as cerca de 20 tabelas simples (tarefas 1.9 e 1.15) | `arquitetura.md`, `plano_construcao.md` |
| 557 | Protótipo como base das telas | Sim: o HTML aprovado com a equipe é o ponto de partida dos templates (tarefas 1.8 e 1.9) | `arquitetura.md`, `plano_construcao.md`, `CLAUDE.md` |
| 558 | Remote Control (acompanhar pelo celular) | Sim: no guia (tarefa 0.5), no Pro ou no Max, com os avisos no celular e só aparelhos verificados | `guia_servidor_etapa0.md`, `plano_construcao.md`, `arquitetura.md` |
| 559 | Bloco em série | Sim: `/executar-bloco` faz as tarefas do bloco em série, cada uma num subagente (`implementador`), até 3 pull requests abertos, e para na primeira dúvida ou falha | `CLAUDE.md`, `arquitetura.md`, `plano_construcao.md` |
| 560 | Revisor automático | Sim: o subagente `revisor` confere as regras do `CLAUDE.md` antes de cada pull request; o que não for corrigido vai no pull request | `CLAUDE.md`, `arquitetura.md`, `plano_construcao.md` |
| 561 | Relatórios por configuração | Sim, com exportação em XLSX: componente único de relatório (tarefa 1.10), base do criador de relatórios da etapa 9 | `arquitetura.md`, `plano_construcao.md`, `10_controladoria.md` |
| 562 | Importação direto do B2Click | Não: a importação continua pela planilha modelo do App (dec. 292 mantida) | `13_implantacao.md` |
| 563 | Testes rápidos | Sim: banco de teste reaproveitado, hash de senha rápido nos testes e `pytest-xdist` aprovado | `arquitetura.md`, `plano_construcao.md` |
| 564 | Proteção da `main` no GitHub | A conta do GitHub é gratuita: valem as travas do servidor, e o CI só publica o merge de pull request | `arquitetura.md`, `plano_construcao.md`, `guia_servidor_etapa0.md` |

## Respostas (2026-11-29)
- **552 a 557:** "Sugestões aceita".

## Respostas (2026-11-29, segunda parte)
- **558:** "Vamos avaliar o upgrade da conta para o Max".
- **559:** "Vamos fazer assim". **560:** OK. **563:** aprovado.
- **561:** OK; alguns relatórios vão precisar de exportação em XLSX.
- **562:** preferimos a planilha modelo.
- **564:** a conta do GitHub é gratuita.

## Respostas (2026-11-29, terceira parte)
- **558:** inserir o Remote Control.
- **Modelos de planilha da importação** (oferta de gerá-los já): ficam para mais à frente, na tarefa 1.41.

## Estimativa
Com o Max e as decisões 552 a 557: a **parte 1A** (virada da Mandey) em cerca de **2 meses**, a **1B** em mais 2 a 3 semanas, e o
total até a etapa 10 em **6 a 7 meses** (antes, 7 a 9). Estimativa grosseira: depende sobretudo do ritmo da revisão.

## Feito sem objeção
Detalhes necessários para pôr em prática as decisões aceitas:
- **Blocos:** cada subtítulo da etapa (na etapa 1, Estoque e Entrada formam um bloco só, e a 1B é outro); etapa sem subtítulo é um
  bloco só ou, com mais de 8 tarefas, blocos de até 8 (`docs/blocos/README.md`).
- **Fluxo dos pull requests:** enquanto a tarefa anterior não tem merge, a seguinte nasce do branch dela e aponta para ele, com no
  máximo 3 pull requests abertos; o repositório só aceita **merge commit** e apaga o branch depois do merge, e o GitHub passa sozinho o
  pull request seguinte para a `main`.
- **Cópia de revisão** (`scripts/revisar.sh <branch>`, tarefa 1.1): o dono testa o pull request numa segunda pasta, com banco próprio
  e porta 8001, enquanto o Claude Code segue na tarefa seguinte (uma pasta só mostraria o código da tarefa em andamento).
- **Travas, já que o commit e o pull request saem sem pedir:** regras de bloqueio no `.claude/settings.json`, que valem em qualquer
  modo (sudo, push na `main`, force push, `--no-verify`, `gh pr merge`, `gh api`, `gh repo` e mudança em `.githooks/`); o hook
  `.githooks/pre-push`, que recusa push na `main`; e o token do `gh` só com leitura do código e escrita de pull requests.
- **Pacote pronto:** `.claude/` (hooks, regras e comandos) e `.githooks/` vêm junto com a documentação; os hooks só rodam com os
  containers no ar, a partir da tarefa 1.1.
- **Guia do servidor:** `gh` instalado pelo `admin`; login do Claude Code no plano Max; o primeiro commit leva também `prototipos/`,
  `.claude/` e `.githooks/` (antes, o protótipo ficava fora); configuração do repositório e token do `gh`.
- **Correção no `CLAUDE.md`:** o `ruff format` da lista de comandos rodava fora do container.
- **Protótipo:** o semáforo do pedido não mostra mais o estoque da outra empresa (tarefa 10.0); o `LEIA-ME.md` diz que ele é a base
  das telas e que colunas e filtros salvos são da tarefa 1.43.

## Feito sem objeção (segunda parte)
- **Subagentes** em `.claude/agents/`: o `implementador` faz uma tarefa até o commit, numa conversa limpa, e o `revisor` só lê e
  aponta; o `/tarefa` também passa pelo revisor antes do pull request (559, 560).
- **Componente de relatório na tarefa 1.10**, que é pequena, para a numeração do plano não mudar; todo relatório exporta em XLSX,
  com números, datas e totais como valores do Excel, e em PDF (561).
- **Testes:** o dia a dia reaproveita o banco de teste, e o `/conferir` o recria (`--create-db`) antes do pull request (563).
- **Conta gratuita do GitHub (564):** o CI só publica na homologação o merge de um pull request; push direto na `main` não é
  publicado e avisa o dono. O token do `gh` abre pull requests, mas não consegue fazer merge: para o merge, a API do GitHub exige
  escrita no código, que o token não tem.
- **Plano do Claude:** o guia e o plano passam a dizer "Max recomendado", já que o upgrade está em avaliação (553).

## Pergunta refeita (558, respondida)
**558.** O **Remote Control não depende do Max**: funciona também no Pro, com os limites do plano. Incluo no guia desde já, como
passo opcional (o Claude Code do `tmux` ligado ao app Claude do celular, com os avisos de que precisa de você e de que terminou)?
Recomendado. No Pro, o trabalho em série (559) para no limite mais cedo; as estimativas deste levantamento contam com o Max.

## Perguntas (558 a 564)

**558.** **Acompanhar e responder pelo celular (Remote Control do Claude Code).** O Claude Code do servidor, no `tmux`, fica ligado ao
app Claude do seu celular: chega um aviso quando ele precisa de resposta ou termina uma tarefa, e você responde ou manda a próxima de
onde estiver. A conexão é só de saída (nenhuma porta nova no servidor), está no plano Max, e dá para exigir aparelho confiável
("Require trusted devices") nas configurações da conta. Recomendado.

**559.** **Bloco em série, com conversa limpa por tarefa.** Com o plano do bloco aprovado, um comando faz cada tarefa num subagente
(conversa nova a cada tarefa, o que mantém a qualidade e gasta menos do limite) e emenda a seguinte, até 3 pull requests abertos,
também à noite; para na primeira dúvida ou falha e avisa no celular (558). Recomendado.

**560.** **Revisão mais rápida do pull request.** Antes de abrir o pull request, um revisor automático (outro subagente, que não viu o
código ser escrito) confere as regras do `CLAUDE.md` que mais escapam: isolamento entre empresas, dinheiro em `Decimal` e
arredondamento pelo helper, `select_for_update`, regra de negócio fora do `services.py`, permissão na view e o teste de cobertura de
telas. O que ele apontar e não for corrigido vai no corpo do pull request. Você testa a tela e lê no código só o que foi apontado.
Recomendado.

**561.** **Relatórios por configuração.** Um componente único de relatório (consulta, colunas, filtros, totais, exportação para Excel
e PDF e os pesados no Celery), em que cada relatório é uma configuração, em vez de uma tela feita à mão para cada um. Serve aos
relatórios da 1A e da 1B, aos das próximas etapas e vira a base do criador de relatórios da etapa 9 (dec. 510). Recomendado.

**562.** **Importação direto da exportação do B2Click.** Hoje o dono converte as planilhas do sistema atual para o modelo do App
(dec. 292). Proposta: a importação lê direto a exportação do B2Click e converte sozinha, com o mesmo modo conferência. Para isso, basta
mandar agora o **cabeçalho** de cada exportação (só os nomes das colunas de clientes, produtos e títulos em aberto, sem dados), e o
desenvolvimento usa arquivos fictícios no mesmo formato. Em paralelo, a equipe já começa a limpeza no B2Click (clientes duplicados,
CNPJ e IE, NCM e códigos de barras), que é o que costuma atrasar uma virada. As outras 5 empresas também usam o B2Click?
Recomendado.

**563.** **Testes rápidos.** Para o ciclo do Claude Code não ficar lento quando passar de mil testes: banco de teste reaproveitado entre
as rodadas (`--reuse-db`, do próprio pytest-django), hash de senha rápido só nos testes e testes em paralelo com o `pytest-xdist`
(dependência nova, que precisa da sua aprovação). Recomendado.

**564.** **Proteger a `main` no próprio GitHub.** Como o Claude Code agora envia sem pedir, a trava que vale de verdade é a do GitHub:
merge só por pull request, sem force push e com o CI verde. Em repositório privado, isso exige o GitHub Pro (cerca de US$ 4 por mês)
ou o Team; no plano gratuito, ficam só as travas do servidor (regras do Claude Code e o hook de push), que funcionam mas podem ser
contornadas. Qual é o plano da sua conta do GitHub? Recomendado.

## Fontes
- [Remote Control](https://code.claude.com/docs/en/remote-control.md) e [Claude Code no celular](https://code.claude.com/docs/en/mobile.md)
- [Permissões do Claude Code](https://code.claude.com/docs/en/permissions.md) e [modos de permissão](https://code.claude.com/docs/en/permission-modes.md)
- [Comandos personalizados](https://code.claude.com/docs/en/slash-commands) e [subagentes](https://code.claude.com/docs/en/sub-agents.md)
- [Modo automático como padrão no Pro, Max e Team](https://claude.com/blog/auto-mode-default-in-claude-code)
- [Branches protegidos no GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
  e [preços](https://github.com/pricing)
- [Pull request redirecionado quando o branch de base é apagado](https://github.blog/changelog/2020-05-19-pull-request-retargeting)
- [Permissões para abrir e fazer merge de pull request pela API](https://docs.github.com/en/rest/pulls/pulls)
