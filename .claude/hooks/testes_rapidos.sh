#!/usr/bin/env bash
# Ao encerrar a resposta: com arquivo Python alterado, roda os testes rápidos, sem os de navegador (dec. 545).
# Só roda com o container web no ar (a partir da tarefa 1.1). O código 2 devolve a falha ao Claude, que corrige e segue.
entrada=$(cat)
[ "$(echo "$entrada" | jq -r '.stop_hook_active')" = "true" ] && exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 0
git status --porcelain -- '*.py' 2>/dev/null | grep -q . || exit 0
docker compose ps --status running --services 2>/dev/null | grep -qx web || exit 0
if ! saida=$(timeout 600 docker compose exec -T web pytest -q -x -m "not navegador" 2>&1); then
  echo "$saida" | tail -n 40 >&2
  exit 2
fi
