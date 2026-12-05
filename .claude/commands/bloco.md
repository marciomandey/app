---
description: Monta o plano de um bloco do plano de construção e abre o pull request do plano, para o dono aprovar o bloco de uma vez (dec. 552)
argument-hint: "[bloco, ex.: Fundação]"
---
Monte o plano do bloco **$ARGUMENTS** do `docs/plano_construcao.md`. Nesta etapa não se programa nada.

1. **Antes de começar:** confira os pull requests abertos (`gh pr list`). Se o plano de outro bloco ainda estiver sem merge, pare e
   avise o dono.
2. **Leia** o `CLAUDE.md`, o `docs/arquitetura.md`, as especificações citadas nas tarefas do bloco, o `docs/modelo_dados_etapa1.md`
   (na etapa 1), as telas do protótipo (`prototipos/`) e o `docs/duvidas_em_aberto.md`.
3. **Escreva** o plano em `docs/blocos/`, no formato do `docs/blocos/README.md`:
   - no topo, as **dúvidas numeradas**: o que não está especificado, documentos que discordam e pendências do
     `docs/duvidas_em_aberto.md` que tocam o bloco. Não escolha nem suponha;
   - depois, para cada tarefa: models e campos, telas (com a tela do protótipo usada como base), services e eventos, permissões e
     parâmetros (só os que existem nos catálogos), testes obrigatórios da especificação e riscos.
4. **Ideias de melhoria** vão para o `docs/sugestoes.md`, não para o plano (escopo fechado, dec. 515).
5. **Confira a documentação:** `python3 docs/ferramentas/gerar_rastreabilidade.py` e depois `python3 docs/ferramentas/conferir_docs.py`;
   corrija o que aparecer.
6. **Entregue:** crie o branch `bloco/<etapa>-<nome-do-bloco>` a partir da `main`, faça o commit e abra o pull request
   "Plano do bloco <nome>", com as dúvidas no corpo. O merge do dono é a aprovação do bloco inteiro.

Nunca faça merge, push na `main` nem force push.
