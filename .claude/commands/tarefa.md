---
description: Faz uma tarefa do plano de construção, do teste ao pull request, dentro do bloco aprovado (dec. 552)
argument-hint: "[tarefa, ex.: 1.17]"
---
Faça a tarefa **$ARGUMENTS** do `docs/plano_construcao.md`.

1. **Antes de começar**
   - O plano do bloco desta tarefa está na `main`, em `docs/blocos/`? Se não estiver, pare e avise o dono.
   - Com 3 ou mais pull requests de tarefa abertos (branches `tarefa/`, veja com `gh pr list`), pare e avise: o dono precisa revisar
     antes de você seguir.
   - Branch `tarefa/$ARGUMENTS-<nome-curto>`, criado da `main` ou, se a tarefa anterior ainda não tiver merge, do branch dela.
2. **Leia** a especificação, o plano do bloco e a tela do protótipo. Escreva primeiro os testes obrigatórios da especificação e
   depois o código, com foco na velocidade de resposta (`docs/arquitetura.md`, 2.10).
3. **Dúvidas:** se a resposta mudar regra de negócio, regra fiscal, a estrutura multiempresa, permissões ou dependências, ou se dois
   documentos discordarem, pare e pergunte. Ideia de melhoria: anote no `docs/sugestoes.md` e siga.
4. **Confira:** rode o `/conferir` e corrija até passar tudo.
5. **Revisão:** marque a tarefa no plano (`[x]` e a data), faça o commit em português e chame o subagente `revisor` com o branch e
   a base (dec. 560). Corrija os apontamentos, rode o `/conferir` de novo e faça um commit novo; o que ficar sem correção vai para o
   pull request.
6. **Entregue:** faça o push do branch e abra o pull request, com base na `main` ou no branch da tarefa anterior, contendo:
   - o que mudou;
   - como testar na cópia de revisão, em até 5 passos (endereço da tela e usuário do `seed_demo`);
   - testes criados e cobertura;
   - número de consultas das listagens;
   - apontamentos do revisor que ficaram, com o motivo;
   - o que ficou de fora ou para outra tarefa.
7. Informe o número do pull request e a próxima tarefa do bloco. Para fazer o bloco inteiro em série, use o `/executar-bloco`.

Nunca faça merge, push na `main` nem force push.
