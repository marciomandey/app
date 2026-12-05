---
description: Roda todas as conferências antes do pull request (ruff, mypy, testes, cobertura, consultas e documentação)
---
Rode, nesta ordem, e mostre um resumo curto (passou ou falhou, com o erro):

1. `docker compose exec web ruff check .` e `docker compose exec web ruff format --check .`
2. `docker compose exec web mypy apps`
3. `docker compose exec web pytest --cov --create-db` (recria o banco de teste, que no dia a dia é reaproveitado; mínimo de 90% nos
   `services.py`, conferido pelo `pyproject.toml`)
4. Testes de navegador: `docker compose exec web pytest -m navegador`
5. Número de consultas das listagens alteradas, dentro das metas de `docs/requisitos_nao_funcionais.md`
6. Se a documentação mudou: `python3 docs/ferramentas/gerar_rastreabilidade.py` e depois `python3 docs/ferramentas/conferir_docs.py`

Corrija o que falhar e rode de novo. Não diga que está pronto com algo falhando.
