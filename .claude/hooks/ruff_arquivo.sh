#!/usr/bin/env bash
# Depois de cada edição: formata e corrige com o ruff o arquivo Python editado (dec. 545).
# Só roda com o container web no ar (a partir da tarefa 1.1).
arquivo=$(jq -r '.tool_input.file_path // empty')
[[ "$arquivo" == *.py ]] || exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 0
docker compose ps --status running --services 2>/dev/null | grep -qx web || exit 0
relativo="${arquivo#"$CLAUDE_PROJECT_DIR"/}"
docker compose exec -T web ruff format "$relativo" > /dev/null 2>&1
if ! saida=$(docker compose exec -T web ruff check --fix "$relativo" 2>&1); then
  echo "$saida" >&2
  exit 2
fi
