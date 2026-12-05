---
description: Faz as tarefas de um bloco aprovado em série, cada uma num subagente, com o revisor antes de cada pull request (dec. 559 e 560)
argument-hint: "[bloco, ex.: Fundação]"
---
Faça em série as tarefas do bloco **$ARGUMENTS** do `docs/plano_construcao.md`, na ordem. Esta conversa só coordena: o trabalho de
cada tarefa fica com os subagentes, para cada uma começar com a conversa limpa.

1. **Antes de começar:** o plano do bloco está na `main`, em `docs/blocos/`? Se não estiver, pare e avise o dono.
2. **Para cada tarefa do bloco ainda sem `[x]` e sem pull request aberto:**
   1. Com 3 ou mais pull requests de tarefa abertos (branches `tarefa/`, veja com `gh pr list`), pare: o dono precisa revisar antes.
   2. Chame o subagente `implementador` com o número da tarefa e o branch de base: a `main` ou, se a tarefa anterior ainda não
      tiver merge, o branch dela. Se a resposta começar com `PAROU:`, pare e mostre ao dono o que falta.
   3. Chame o subagente `revisor` com o branch e a base. Havendo apontamentos, chame o `implementador` de novo, com eles, para
      corrigir no mesmo branch; o que ficar sem correção vai para o pull request.
   4. Faça o push do branch e abra o pull request, com base na `main` ou no branch da tarefa anterior, com o resumo do
      `implementador` e os apontamentos do `revisor` que ficaram.
3. **Ao parar** (dúvida, falha, 3 pull requests abertos, fim do bloco ou limite do plano do Claude), mostre um resumo curto: pull
   requests abertos, tarefa em que parou e o motivo. Com o Remote Control ligado, avise também no celular.

Nunca faça merge, push na `main` nem force push.
