# Levantamento 12 — Tarefas, workflow e comunicação interna (2026-11-18)

Pedido do dono: gestão de tarefas e criação de workflow de processos. Tarefas abertas para usuários ou grupos, numa tela de conversa
parecida com o WhatsApp; a tarefa pode ser encaminhada para outro usuário mantendo o histórico. **Toda a comunicação interna da
empresa passa a ser feita no sistema.**
Situação: **respondido em 2026-11-18** (320 a 324); especificação em `14_tarefas.md`.

## O que já existe e muda
- **Tarefas do CRM** (dec. 134) e **tarefas por setor** (dec. 195), previstas na etapa 7: passam a ser tarefas deste módulo, com
  vínculo opcional ao cliente.
- **Central de chamados internos** (dec. 159, tarefa 11.5, "depois"): é atendida por este módulo (chamado = tarefa para uma equipe).
- **Chat online** (dec. 146, retirado): continua fora o chat com clientes; a **comunicação interna** passa a fazer parte do sistema.
  Com o cliente, segue o botão de WhatsApp com texto pronto (sem API paga).
- **Central de pendências** (avisos do sistema, tarefa 1.13): continua; os avisos passam a aparecer também na caixa de conversas.

## Proposta: módulo "Tarefas e conversas" (app `comunicacao`)
**Tela tipo WhatsApp** (computador e celular): à esquerda, a lista de conversas e tarefas, com não lidas, última mensagem, busca e
filtros (minhas, da minha equipe, que abri, atrasadas); à direita, a conversa, com mensagens, anexos e os eventos da tarefa
("Ana encaminhou para Bruno: motivo"); no topo, situação, prazo e responsável, com os botões Concluir, Encaminhar e Mudar prazo.

| Item | Como funciona |
| --- | --- |
| **Conversas** | Direta (duas pessoas), de **equipe** (grupo de usuários) e a conversa de cada tarefa. Texto, fotos (reduzidas como as do app do motorista), PDF e outros arquivos até 10 MB; busca nas mensagens |
| **Equipes** | Grupos de usuários (ex.: Financeiro, Expedição, Televendas), com gestor. Chamam-se **equipes** para não confundir com "grupo de empresas", que não existe no sistema |
| **Tarefas** | Título, descrição, tipo (tabela cadastrada: chamado, solicitação, pendência...), solicitante, responsável (usuário) ou equipe (fila: alguém "pega" a tarefa), participantes, prioridade, prazo, vínculo opcional a um registro (cliente, pedido, título, produto, fornecedor) e a conversa. Situações: Aberta, Em andamento, Aguardando, Concluída, Cancelada. Uma mensagem pode virar tarefa |
| **Encaminhar** | Para outro usuário ou equipe, com motivo; toda a conversa e o histórico ficam; quem encaminhou continua como participante |
| **Prazos** | Em dias úteis (service único de feriados); tarefa atrasada avisa o responsável e o gestor da equipe |
| **Workflow** | **Modelo de processo** com etapas em ordem: nome, responsável (usuário ou equipe), prazo em dias úteis, instruções e, se preciso, aprovação (reprovado volta para uma etapa escolhida). Iniciar um processo abre a tarefa da 1ª etapa; concluir uma etapa abre a próxima. Painel dos processos em andamento, com a linha do tempo de cada um |
| **Atualização** | A conversa aberta se atualiza a cada poucos segundos, sem biblioteca nova (HTMX) |

## Feito sem objeção ("salvo objeção")
1. **App novo `comunicacao`**, ligado para todo o sistema (não por empresa). Conversas e tarefas aparecem só para os participantes e
   os membros da equipe, em qualquer empresa ativa; o vínculo com registro de uma empresa (ex.: pedido) só abre para quem tem acesso
   a ela. É uma exceção controlada, como as consultas que alcançam várias empresas (arquitetura 2.3).
2. **Mensagem não é apagada:** pode ser corrigida em até 15 minutos, com histórico. Conversas e tarefas ficam guardadas como os
   demais registros.
3. **Processos podem começar à mão ou por evento do sistema** (arquitetura 2.8). Ex.: cliente novo cadastrado abre "Análise de
   crédito" para o Financeiro.
4. **Avisos do sistema** (central de pendências) aparecem também numa conversa "Avisos do sistema".
5. As tarefas do CRM e por setor (dec. 134, 195) e a central de chamados (dec. 159) passam a usar este módulo.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 320 | Quem participa | Todos os usuários, inclusive representantes e motoristas | `14_tarefas.md`, `08_logistica.md` |
| 321 | Áudio | Só texto; o áudio pode ser ditado e o sistema escreve | `14_tarefas.md` |
| 322 | Notificação fora do App | Não; avisos só dentro do App | `14_tarefas.md` |
| 323 | Consulta pela diretoria | Pode consultar tudo, com permissão própria | `14_tarefas.md`, `permissoes.md` |
| 324 | Etapa | Depois da virada | `plano_construcao.md` |

## Perguntas feitas
320. Quem participa: só os usuários do App (funcionários e representantes) ou também os motoristas, pelo app do motorista?
321. Mensagem de áudio como no WhatsApp, ou só ditar o texto (voz para texto, já aprovado)?
322. Notificação no celular e no computador, mesmo com o App fechado (Web Push)? Exige uma biblioteca nova (`pywebpush`). Sem ela,
     a mensagem só é vista com o App aberto, e o módulo não substitui o WhatsApp.
323. A diretoria pode consultar qualquer conversa e tarefa, com registro de quem consultou? Ou as conversas diretas são privadas?
324. Em que etapa: (a) na etapa 1, antes da virada; (b) logo depois da virada, antes das licitações; (c) junto com o CRM (etapa 7)?
     Recomendo (b): a etapa 1 já tem 40 tarefas, e o módulo soma cerca de 5.
