# Especificação — Tarefas e processos (app `tarefas`)

**App Django:** `tarefas` · **Etapas:** 2 (aba do app do motorista na 4)

Etapa 2, logo depois da virada da piloto (dec. 324). Origem: levantamento 12 (decisões 320 a 324) e **dec. 472: só tarefas e
processos, sem conversas** (nem diretas, nem de equipe, nem de avisos). Este módulo atende as tarefas do CRM e por setor (dec. 134,
195) e a central de chamados internos (dec. 159). Chat com clientes e chat interno ficam fora do escopo (dec. 146, 367 e 472): com os
clientes, segue o botão de WhatsApp com texto pronto.

## 1. Princípios
- **Tarefas entre todos os usuários:** funcionários, representantes e motoristas (no app do motorista, etapa 4).
- **Módulo do sistema, não por empresa:** fica sempre ligado. A tarefa aparece para o solicitante, o responsável, quem a acompanha e
  os membros da equipe, em qualquer empresa ativa. O **vínculo** com um registro de uma empresa (ex.: pedido) só abre para quem tem
  acesso a ela (exceção controlada, arquitetura 2.3).
- **Comentários da tarefa, só texto** (dec. 321): o andamento e as respostas ficam nos comentários da própria tarefa; o botão de
  microfone dita o texto com o reconhecimento de voz do navegador (dec. 135), que aparece para revisar antes de gravar, e o áudio não
  fica guardado no App. Anexos: fotos (reduzidas como as do app do motorista) e arquivos até 10 MB.
- **Avisos dentro do App** (dec. 322), pela central de notificações (`11_configuracoes.md`, seção 5): tarefa nova, assumida,
  encaminhada, comentada, concluída e atrasada; contador de tarefas com novidade no menu e no título da aba do navegador, atualizado
  pelo HTMX (`segundos_atualizacao_tarefas`). E-mail e Telegram para tarefas só se forem ligados depois, na preferência de notificações (dec. 356).
- **Comentário não é apagado:** pode ser corrigido em até 15 minutos (`minutos_correcao_comentario`), com histórico.
- **Diretoria consulta tudo** com `tarefas.ver_todas` (dec. 323); abrir uma tarefa ou um processo de que não participa fica
  registrado em `LogAcaoSensivel`.

## 2. Models (`CompartilhadoModel`)
| Model | Campos | Regras |
| --- | --- | --- |
| Equipe | nome, gestores (usuários), membros (usuários), ativo | Ex.: Financeiro, Expedição, Televendas, Representantes, Motoristas. Chama-se **equipe** (o sistema não tem "grupo" de empresas) |
| TipoTarefa | nome, prazo padrão em dias úteis, ativo | Tabela cadastrada (chamado, solicitação, pendência...) |
| Tarefa | número (sequencial), título, descrição, tipo, solicitante, **destino** (Usuário, Equipe ou Cada membro da equipe), responsável (usuário) e/ou equipe, **envio** (liga as tarefas abertas para cada membro), prioridade (Baixa, Normal, Alta, Urgente), prazo, situação, vínculo opcional (tipo de registro, registro, empresa), processo e etapa, concluída_em | Situações em `docs/estados.md` |
| ComentarioTarefa | tarefa, autor (vazio = sistema), texto, anexos, criado_em, corrigido_em, origem (Digitado, Ditado, Sistema) | Não é apagado; correção dentro do prazo, com histórico. Os eventos da tarefa (assumiu, encaminhou, mudou o prazo) entram como comentário do sistema |
| Acompanhante | tarefa, usuário, último comentário visto | Solicitante, responsável, quem encaminhou e quem comentou acompanham (podem sair); base do contador de novidades |
| Encaminhamento | tarefa, de (usuário ou equipe), para (usuário ou equipe), motivo, por, em | Histórico das trocas de responsável |
| ModeloProcesso | nome, descrição, evento que inicia (opcional), ativo | Ex.: "Análise de crédito do cliente novo" |
| EtapaModelo | modelo, ordem, nome, responsável (usuário ou equipe), prazo em dias úteis, instruções, exige aprovação, etapa de volta se reprovado | |
| Processo | modelo, título, vínculo opcional, iniciado por (usuário ou evento), situação (Em andamento, Concluído, Cancelado), etapa atual | |

## 3. Regras
- **Abrir tarefa** (dec. 345) com um destino:
  - **Usuário:** a tarefa é dele.
  - **Cada membro da equipe:** o sistema abre uma tarefa para cada membro ativo, cada uma com o seu responsável, comentários e
    situação, ligadas pelo mesmo envio; o solicitante acompanha num painel quantas foram concluídas.
  - **Equipe:** a tarefa fica na fila da equipe e qualquer membro a **assume** (vira o responsável, e ela sai da fila); o gestor pode
    atribuir. Quem assumiu pode devolvê-la à fila, com motivo (encaminhar para a equipe).
- **Encaminhar** para outro usuário ou equipe, com motivo obrigatório. Os comentários e o histórico continuam na mesma tarefa; quem
  encaminhou continua acompanhando (pode sair).
- **Prazo em dias úteis** (service único de feriados); o tipo sugere o prazo. Tarefa atrasada avisa o responsável e o gestor da equipe,
  uma vez por dia.
- **Concluir:** o responsável ou o gestor, com comentário opcional; o solicitante é avisado. **Reabrir:** o solicitante, com motivo.
- **Processos (workflow):** iniciar um processo cria a tarefa da 1ª etapa; concluir uma etapa cria a próxima. Etapa com aprovação:
  "Aprovar" segue; "Reprovar", com motivo, volta para a etapa definida no modelo. Concluir a última etapa encerra o processo.
  O processo começa à mão ou por **evento de negócio** (arquitetura 2.8), uma vez por evento. Ex.: `pessoa_cadastrada` com papel
  Cliente abre "Análise de crédito do cliente novo" para o Financeiro.
- **Motoristas** (etapa 4): aba Tarefas no app do motorista, com as tarefas dele e as da equipe dele. Sem sinal, o comentário digitado
  fica na fila do aparelho e vai quando a internet volta; ditar precisa de internet.
- **Busca** nas tarefas e nos comentários pela busca de texto do PostgreSQL.

## 4. Telas
- **Minhas tarefas:** à esquerda, a lista com filtros (minhas, a assumir da minha equipe, que abri, atrasadas, com novidade) e busca;
  à direita, a tarefa aberta: situação, prazo e responsável no topo, com Assumir, Concluir, Encaminhar e Mudar prazo; abaixo, os
  comentários com anexos e os eventos ("Ana encaminhou para Bruno: motivo"); na tarefa aberta para cada membro, o andamento do envio.
  No celular, lista e tarefa em telas separadas. Enter grava o comentário; Shift+Enter quebra a linha.
- **Painel de tarefas:** por situação, responsável, equipe, tipo e prazo, com as atrasadas em destaque.
- **Modelos de processo** (etapas, responsáveis, prazos, aprovação) e **painel dos processos** (etapa atual, atrasos, linha do tempo).
- **Aba "Tarefas"** no cliente, no pedido e no título, com as tarefas vinculadas e o botão "Abrir tarefa".
- Cadastro de equipes e de tipos de tarefa.

## 5. Permissões
- Todo usuário abre tarefas e comenta nas tarefas que vê.
- `tarefas.configurar`: equipes, tipos de tarefa e modelos de processo.
- `tarefas.ver_todas` (dec. 323): consultar qualquer tarefa e processo, com registro.

## 6. Testes obrigatórios
- Encaminhar mantém comentários e histórico; o novo responsável vê tudo; quem encaminhou continua acompanhando.
- Tarefa para a equipe aparece na fila de todos os membros; ao ser assumida, ganha responsável e sai da fila.
- Tarefa para cada membro abre uma tarefa por membro ativo; concluir uma não conclui as outras; o painel do envio mostra quantas
  foram concluídas.
- Prazo em dias úteis pula o feriado; tarefa atrasada gera um único aviso por dia ao responsável e ao gestor.
- Processo: concluir uma etapa abre a próxima; reprovar volta para a etapa definida; concluir a última encerra o processo.
- Evento de negócio inicia o processo configurado uma única vez.
- Quem acompanha sem acesso à empresa do registro vinculado vê a tarefa, mas não abre o registro.
- Quem não participa nem é da equipe não vê a tarefa; com `tarefas.ver_todas` vê, e a consulta fica registrada.
- Comentário não pode ser corrigido depois do prazo; a correção guarda o texto anterior.
- Abrir a tarefa zera o contador de novidades dela para o usuário.
- Comentário digitado sem sinal no app do motorista chega uma única vez quando a internet volta.

## 7. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
