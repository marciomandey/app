"""Confere a documentação: tarefas, decisões, permissões, parâmetros e identificadores.

Rode na raiz do projeto, depois de mudar qualquer documento e depois de gerar a rastreabilidade:
    python docs/ferramentas/gerar_rastreabilidade.py
    python docs/ferramentas/conferir_docs.py
Levantamentos e decisoes.md são histórico: ficam fora das conferências de tarefas e parâmetros.
Sai com código 1 quando encontra problema (para usar no CI).
"""

from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs"

MODULOS = ("core cadastros financeiro vendas logistica estoque compras fiscal licitacoes controladoria contabilidade "
           "tarefas").split()
# Campos de model com nome parecido com parâmetro (não são parâmetros).
CAMPOS_PARECIDOS = {"empresa_padrao", "dias_para_bloqueio", "dias_aviso", "percentual_carteira_na_divisao",
                    "prazo_entrega", "fator_icms"}
SUFIXOS_PARAMETRO = ("_dias", "_percentual", "_minutos", "_horas", "_meses", "_anos", "_segundos", "_inicial", "_padrao", "_mm")
PREFIXOS_PARAMETRO = ("dias_", "minutos_", "horas_", "segundos_", "percentual_", "fator_", "tolerancia_", "limite_", "meses_",
                      "validade_", "prazo_", "margem_", "horario_")


def ler(arquivo: Path) -> str:
    """Texto do arquivo."""
    return arquivo.read_text(encoding="utf-8")


def documentos(com_historico: bool) -> list[Path]:
    """CLAUDE.md e docs/*.md (sem a rastreabilidade; sem levantamentos e decisões, se pedido)."""
    arquivos = [RAIZ / "CLAUDE.md"] + sorted(DOCS.rglob("*.md"))
    arquivos = [a for a in arquivos if a.name != "rastreabilidade.md"]
    if not com_historico:
        arquivos = [a for a in arquivos if "levantamento" not in a.parts and a.name != "decisoes.md"]
    return arquivos


def conferir_tarefas(problemas: list[str]) -> set[str]:
    """Tarefas do plano sem duplicidade nem buraco na numeração; devolve o conjunto de tarefas."""
    plano = ler(DOCS / "plano_construcao.md")
    tarefas = re.findall(r"^- \[[ x]\] \*\*(\d{1,2}\.\d{1,2})\*\*", plano, re.M)
    for tarefa, vezes in collections.Counter(tarefas).items():
        if vezes > 1:
            problemas.append(f"tarefa duplicada no plano: {tarefa}")
    por_etapa: dict[int, list[int]] = collections.defaultdict(list)
    for tarefa in tarefas:
        etapa, numero = tarefa.split(".")
        por_etapa[int(etapa)].append(int(numero))
    for etapa, numeros in sorted(por_etapa.items()):
        buraco = sorted(set(range(min(numeros), max(numeros) + 1)) - set(numeros))
        if buraco:
            problemas.append(f"buraco na etapa {etapa}: {buraco}")
    print(f"tarefas: {len(tarefas)} em {len(por_etapa)} etapas")
    return set(tarefas)


def conferir_citacoes_de_tarefas(tarefas: set[str], problemas: list[str]) -> None:
    """Toda "tarefa N.N" citada existe no plano."""
    citacao = re.compile(r"[Tt]arefas?\s+((?:\d{1,2}\.\d{1,2})(?:\s*(?:,|e|a|até)\s*\d{1,2}\.\d{1,2})*)")
    for arquivo in documentos(com_historico=False):
        for m in citacao.finditer(ler(arquivo)):
            for tarefa in re.findall(r"\d{1,2}\.\d{1,2}", m.group(1)):
                if tarefa not in tarefas:
                    problemas.append(f"tarefa {tarefa} não existe no plano ({arquivo.relative_to(RAIZ)})")


def conferir_decisoes(problemas: list[str]) -> None:
    """Toda "dec. N" citada está entre 1 e a última decisão da rastreabilidade."""
    ultima = max(int(n) for n in re.findall(r"^\| (\d{1,3}) \|", ler(DOCS / "rastreabilidade.md"), re.M))
    citacao = re.compile(r"dec(?:isão|isões|\.)\s+(\d{1,3}(?![\d-])(?:\s*(?:,|e|a)\s*\d{1,3}(?![\d-]))*)")
    for arquivo in documentos(com_historico=True):
        for m in citacao.finditer(ler(arquivo)):
            for n in re.findall(r"(?<!\d)\d{1,3}(?!\d)", m.group(1)):
                if not 1 <= int(n) <= ultima:
                    problemas.append(f"decisão {n} fora da faixa 1 a {ultima} ({arquivo.relative_to(RAIZ)})")
    print(f"decisões: 1 a {ultima}")


def conferir_permissoes(problemas: list[str]) -> None:
    """Permissões citadas existem no catálogo, e toda permissão do catálogo é citada em algum documento."""
    catalogo = set(re.findall(r"^\| `([a-z_]+\.[a-z_]+)`", ler(DOCS / "permissoes.md"), re.M))
    usadas: dict[str, set[str]] = collections.defaultdict(set)
    for arquivo in documentos(com_historico=True):
        if arquivo.name == "permissoes.md":
            continue
        for nome in re.findall(r"`([a-z_]+\.[a-z_*]+)`", ler(arquivo)):
            if nome.split(".")[0] in MODULOS and not nome.endswith((".py", ".md", ".html")):
                usadas[nome].add(str(arquivo.relative_to(RAIZ)))
    for nome in sorted(usadas):
        if nome not in catalogo and "*" not in nome:
            problemas.append(f"permissão fora do catálogo: {nome} ({', '.join(sorted(usadas[nome]))})")
    for nome in sorted(catalogo - set(usadas)):
        problemas.append(f"permissão do catálogo não citada em nenhum documento: {nome}")
    print(f"permissões: {len(catalogo)}")


def conferir_parametros(problemas: list[str]) -> None:
    """Nomes com cara de parâmetro (sufixo ou prefixo típico) existem em docs/parametros.md."""
    catalogo: set[str] = set()
    for linha in ler(DOCS / "parametros.md").splitlines():
        if linha.startswith("| `"):
            catalogo |= set(re.findall(r"`([a-z_0-9]+)`", linha.split("|")[1]))
    for arquivo in documentos(com_historico=False):
        if arquivo.name == "parametros.md":
            continue
        for nome in sorted(set(re.findall(r"`([a-z]+(?:_[a-z0-9]+)+)`", ler(arquivo)))):
            parece = nome.endswith(SUFIXOS_PARAMETRO) or nome.startswith(PREFIXOS_PARAMETRO)
            if parece and nome not in catalogo and nome not in CAMPOS_PARECIDOS:
                problemas.append(f"parâmetro fora do catálogo: {nome} ({arquivo.relative_to(RAIZ)})")
    print(f"parâmetros: {len(catalogo)}")


def conferir_identificadores(problemas: list[str]) -> None:
    """Identificadores entre crases (model, campo) sem acento."""
    for arquivo in documentos(com_historico=False):
        for nome in sorted(set(re.findall(r"`([A-Za-z_]*[áéíóúâêôãõç][A-Za-z_áéíóúâêôãõç]*)`", ler(arquivo)))):
            if "_" in nome or nome[:1].isupper():
                problemas.append(f"identificador com acento: {nome} ({arquivo.relative_to(RAIZ)})")


def conferir_tabelas(problemas: list[str]) -> None:
    """Linha de tabela inteira numa linha só (quebrada, ela some da tabela na hora de mostrar)."""
    for arquivo in documentos(com_historico=True):
        for numero, linha in enumerate(ler(arquivo).split("\n"), start=1):
            if linha.startswith("|") and not linha.rstrip().endswith("|"):
                problemas.append(f"linha de tabela quebrada: {arquivo.relative_to(RAIZ)}, linha {numero}")


def main() -> int:
    """Roda todas as conferências e mostra os problemas."""
    problemas: list[str] = []
    tarefas = conferir_tarefas(problemas)
    conferir_citacoes_de_tarefas(tarefas, problemas)
    conferir_decisoes(problemas)
    conferir_permissoes(problemas)
    conferir_parametros(problemas)
    conferir_identificadores(problemas)
    conferir_tabelas(problemas)
    for problema in problemas:
        print(f"- {problema}")
    print("tudo certo" if not problemas else f"{len(problemas)} problema(s)")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
