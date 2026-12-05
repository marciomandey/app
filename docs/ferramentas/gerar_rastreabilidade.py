"""Gera docs/rastreabilidade.md (decisão → especificação → tarefa).

Fontes: as tabelas de decisões de docs/levantamento/ (linhas "| N | Assunto | Resposta | Onde ficou |"),
as referências "dec. N" e "decisão N" nas especificações e as tarefas do plano que citam "dec. N".
Uso, na raiz do projeto: python docs/ferramentas/gerar_rastreabilidade.py
"""

from __future__ import annotations

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs"

REF_DECISAO = re.compile(r"dec(?:isão|isões|\.)\s+(\d{1,3}(?![\d-])(?:\s*(?:,|e|a)\s*\d{1,3}(?![\d-]))*)")
REF_DECISAO_PLANO = re.compile(r"dec\.\s*((?:\d{1,3})(?:\s*(?:,|e|a)\s*\d{1,3})*)")
LINHA_TAREFA = re.compile(r"- \[[ x]\] \*\*([0-9]+\.[0-9]+)\*\*")
LINHA_DECISAO = re.compile(r"^\| (\d{1,3}) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$")
RECUSA = re.compile(r"^\**(não|recusad|mantid|sem |retirar|só se|apenas kit)", re.I)

# Etapas de cada especificação, usadas quando nenhuma tarefa cita a decisão.
ETAPAS_DO_MODULO = {
    "01_cadastro_pessoas.md": "1, 7", "02_produtos.md": "1", "03_financeiro.md": "1, 3", "04_vendas.md": "1, 4, 7",
    "05_estoque.md": "1", "06_compras.md": "1, 6", "07_fiscal.md": "5", "08_logistica.md": "4, 8", "09_comissoes.md": "4",
    "10_controladoria.md": "9", "11_configuracoes.md": "1", "12_licitacoes.md": "2", "CLAUDE.md": "0, 1", "arquitetura.md": "0, 1",
}

# Decisões sem linha numerada nos levantamentos, com a explicação que vai no fim do arquivo.
SEM_LINHA = {
    91: "foi respondida nas linhas \"—\" do levantamento 01 (Mapa de Cotação e vínculo órgão × cliente).",
}

CABECALHO = [
    "# Rastreabilidade: decisão → especificação → tarefa",
    "",
    "Gerada a partir das tabelas de `docs/levantamento/` e das referências `decisão N` / `dec. N` nas especificações e no plano.",
    "**Tarefa:** citada no plano; quando não há citação, aparece a etapa do módulo entre parênteses. **Fora do escopo:** decisão de não fazer.",
    "Ao implementar, confira se a decisão está atendida; ao decidir algo novo, acrescente aqui.",
    "",
    "| Nº | Assunto | Resposta | Especificação | Tarefa | Fonte |",
    "| --- | --- | --- | --- | --- | --- |",
]


def numeros(trecho: str) -> list[int]:
    """Números de decisão citados num trecho ("12, 15 e 20 a 22")."""
    saida = [int(v) for v in re.findall(r"(?<!\d)\d{1,3}(?!\d)", trecho)]
    for inicio, fim in re.findall(r"(\d+)\s+a\s+(\d+)", trecho):
        saida += list(range(int(inicio), int(fim) + 1))
    return [n for n in set(saida) if 1 <= n <= 999]


def referencias_nas_especificacoes() -> dict[int, set[str]]:
    """Decisão → arquivos de especificação (e arquitetura, parâmetros, permissões) que a citam."""
    arquivos = sorted((DOCS / "especificacoes").glob("*.md")) + [
        DOCS / "arquitetura.md", DOCS / "parametros.md", DOCS / "permissoes.md"]
    refs: dict[int, set[str]] = {}
    for arquivo in arquivos:
        for m in REF_DECISAO.finditer(arquivo.read_text(encoding="utf-8")):
            for n in numeros(m.group(1)):
                refs.setdefault(n, set()).add(arquivo.name)
    return refs


def referencias_no_plano() -> dict[int, set[str]]:
    """Decisão → tarefas do plano que a citam (a tarefa continua nas linhas recuadas)."""
    refs: dict[int, set[str]] = {}
    atual = None
    for linha in (DOCS / "plano_construcao.md").read_text(encoding="utf-8").split("\n"):
        m = LINHA_TAREFA.match(linha)
        if m:
            atual = m.group(1)
        elif not linha.startswith("  ") and linha.strip():
            atual = None
        if atual:
            for mm in REF_DECISAO_PLANO.finditer(linha):
                for n in numeros(mm.group(1)):
                    refs.setdefault(n, set()).add(atual)
    return refs


def decisoes() -> dict[int, tuple[str, str, str, str]]:
    """Decisão → (assunto, resposta, onde ficou, arquivo do levantamento)."""
    linhas: dict[int, tuple[str, str, str, str]] = {}
    for arquivo in sorted((DOCS / "levantamento").glob("[0-9][0-9]_*.md")):
        for linha in arquivo.read_text(encoding="utf-8").split("\n"):
            m = LINHA_DECISAO.match(linha)
            if m:
                linhas[int(m.group(1))] = (m.group(2).strip(), m.group(3).strip(), m.group(4).strip(), arquivo.name)
    return linhas


def main() -> None:
    """Gera o arquivo e mostra o resumo."""
    nas_specs = referencias_nas_especificacoes()
    no_plano = referencias_no_plano()
    todas = decisoes()
    saida = list(CABECALHO)
    for n in sorted(todas):
        assunto, resposta, onde, fonte = todas[n]
        specs = set(re.findall(r"`?([0-9]{2}_[a-z_]+\.md|CLAUDE\.md|arquitetura\.md)`?", onde)) | {
            x for x in nas_specs.get(n, set()) if x[:2].isdigit() or x == "arquitetura.md"}
        tarefas = sorted(no_plano.get(n, set()), key=lambda t: [int(p) for p in t.split(".")])
        if tarefas:
            tarefa = ", ".join(tarefas)
        elif RECUSA.match(resposta.replace("**", "")):
            tarefa = "fora do escopo"
        else:
            etapas = sorted({e for s in specs for e in ETAPAS_DO_MODULO.get(s, "").split(", ") if e}, key=int)
            tarefa = f"(etapa {', '.join(etapas)})" if etapas else "—"
        texto = resposta.replace("**", "")
        texto = texto if len(texto) <= 90 else texto[:87].rstrip() + "…"
        saida.append(f"| {n} | {assunto} | {texto} | {', '.join(sorted(specs)) if specs else '—'} | {tarefa} | `{fonte[:2]}` |")
    faltando = [n for n in range(1, max(todas) + 1) if n not in todas]
    notas = [f"A decisão {n} não tem linha numerada: {SEM_LINHA[n]}" for n in faltando if n in SEM_LINHA]
    if notas:
        saida += [""] + notas
    (DOCS / "rastreabilidade.md").write_text("\n".join(saida) + "\n", encoding="utf-8")
    sem_nota = [n for n in faltando if n not in SEM_LINHA]
    print(f"{len(todas)} decisões; {sum(1 for n in todas if no_plano.get(n))} com tarefa citada; sem registro e sem nota: {sem_nota}")


if __name__ == "__main__":
    main()
