# Planos de bloco (dec. 552)

O Claude Code monta aqui, com o comando `/bloco`, o plano de cada bloco do `docs/plano_construcao.md` e abre um pull request só com
ele. O dono responde as dúvidas e faz o merge, que é a aprovação do bloco inteiro; daí em diante, cada tarefa vai num pull request
próprio (`/executar-bloco` para o bloco em série ou `/tarefa` para uma só).

**Bloco:** cada subtítulo da etapa no plano. Na etapa 1, Estoque e Entrada de mercadoria formam um bloco só, e a parte 1B é outro.
Etapa sem subtítulo é um bloco só ou, com mais de 8 tarefas, blocos de até 8, na ordem.

**Nome do arquivo:** `<etapa>-<bloco>.md`, sem acento (ex.: `1-fundacao.md`, `1-estoque-e-entrada.md`).

**Modelo:**

```markdown
# Plano do bloco <nome> (tarefas N.N a N.N)

## Dúvidas
1. O que não está especificado, documentos que discordam e pendências de docs/duvidas_em_aberto.md que tocam o bloco.

## Tarefa N.N — título
- Models e campos:
- Telas (tela do protótipo usada como base):
- Regras, services e eventos:
- Permissões e parâmetros (só os que existem em docs/permissoes.md e docs/parametros.md):
- Testes (os obrigatórios da especificação, os de isolamento entre empresas e os de navegador, quando houver):
- Riscos:
```

Depois do merge, o plano não muda sozinho: mudança de escopo volta para o dono, e ideia nova vai para `docs/sugestoes.md`.
