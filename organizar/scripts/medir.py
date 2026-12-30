"""Mede as notas (.md) de um projeto. Só lê, nunca altera.

Uso: python medir.py [pasta do projeto]
"""
import hashlib
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

IGNORAR = {
    "node_modules", "venv", "env", "__pycache__", "dist", "build", "target",
    "vendor", "Library", "site-packages",
}
LIMITE_CLAUDE = 3500
LIMITE_PASSOS = 3000
LIMITE_NOTA = 4000
GRANDE_MB = 20
MAXIMO = 25


def listar(raiz):
    for pasta, subpastas, nomes in os.walk(raiz):
        rel = Path(pasta).relative_to(raiz)
        subpastas[:] = [
            s for s in subpastas
            if s not in IGNORAR and not s.startswith(".")
            and not (rel.name == "docs" and s == "backup")
        ]
        for nome in nomes:
            yield Path(pasta) / nome


def limite(caminho):
    if caminho.name == "CLAUDE.md":
        return LIMITE_CLAUDE
    if caminho.name == "proximos-passos.md":
        return LIMITE_PASSOS
    return LIMITE_NOTA


def extrair_links(texto):
    texto = re.sub(r"```.*?```", "", texto, flags=re.S)
    texto = re.sub(r"`[^`\n]*`", "", texto)
    for alvo in re.findall(r"\[\[([^\]\n]+)\]\]", texto):
        alvo = re.split(r"\\?\||#", alvo)[0].strip()
        if alvo:
            yield "wiki", alvo
    padrao = r"\]\((?:<([^>\n]+)>|([^)\s]+))(?:\s+[\"'][^)\n]*)?\)"
    for com_sinal, simples in re.findall(padrao, texto):
        alvo = unquote((com_sinal or simples).split("#")[0])
        if alvo and not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", alvo):
            yield "md", alvo


def resolver(tipo, alvo, origem, raiz, por_nome):
    """Devolve o arquivo apontado pelo link, ou None se não existir."""
    if tipo == "md":
        bases = [raiz / alvo.lstrip("/")] if alvo.startswith("/") else [origem.parent / alvo]
    else:
        bases = [raiz / alvo, origem.parent / alvo]
    for base in bases:
        opcoes = [base]
        if tipo == "wiki":
            opcoes.insert(0, base.with_name(base.name + ".md"))
        for opcao in opcoes:
            if opcao.exists():
                return opcao.resolve()
    if tipo == "wiki":
        fim = alvo.replace("\\", "/").lower()
        for nome in (fim + ".md", fim):
            for caminho in por_nome.get(nome.split("/")[-1], []):
                if ("/" + caminho.as_posix().lower()).endswith("/" + nome):
                    return caminho.resolve()
    return None


def mostrar(titulo, linhas):
    print(f"\n{titulo}: {len(linhas) or 'nada'}")
    for linha in linhas[:MAXIMO]:
        print("  " + linha)
    if len(linhas) > MAXIMO:
        print(f"  ... e mais {len(linhas) - MAXIMO}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raiz = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not raiz.is_dir():
        sys.exit(f"Pasta não encontrada: {raiz}")

    arquivos = sorted(listar(raiz))
    notas = [a for a in arquivos if a.suffix.lower() == ".md"]
    por_nome = defaultdict(list)
    for a in arquivos:
        por_nome[a.name.lower()].append(a)

    def rel(caminho):
        return caminho.relative_to(raiz).as_posix()

    def historico(caminho):
        return "historico" in caminho.relative_to(raiz).parts

    tokens, grandes, quebrados = {}, [], []
    iguais = defaultdict(list)
    ligacoes = defaultdict(set)
    for nota in notas:
        dados = nota.read_bytes()
        tokens[nota] = len(dados) // 4
        if dados.strip():
            iguais[hashlib.sha256(dados).hexdigest()].append(nota)
        if historico(nota):
            continue
        if tokens[nota] > limite(nota):
            grandes.append(nota)
        for tipo, alvo in extrair_links(dados.decode("utf-8", "replace")):
            destino = resolver(tipo, alvo, nota, raiz, por_nome)
            if destino:
                ligacoes[nota.resolve()].add(destino)
            else:
                quebrados.append(f"{rel(nota)} -> {alvo}")

    print(f"Projeto: {raiz}")
    print(f"Notas: {len(notas)}, cerca de {sum(tokens.values())} tokens no total")

    principal = raiz / "CLAUDE.md"
    if principal in tokens:
        print(f"Lido em toda conversa (CLAUDE.md da raiz): cerca de {tokens[principal]} tokens")
    else:
        print("Sem CLAUDE.md na raiz")
    inicio = [raiz / "MAPA.md", raiz / "docs" / "proximos-passos.md"]
    for caminho in inicio:
        if caminho in tokens:
            print(f"Lido no começo da tarefa ({rel(caminho)}): cerca de {tokens[caminho]} tokens")
        else:
            print(f"Falta {rel(caminho)}")

    grandes.sort(key=lambda n: -tokens[n])
    mostrar("Acima do limite", [f"{rel(n)}: {tokens[n]} (limite {limite(n)})" for n in grandes])
    mostrar("Links quebrados", sorted(set(quebrados)))

    mapa = raiz / "MAPA.md"
    if mapa in tokens:
        # Mapas de subprojetos contam quando o mapa principal leva até eles.
        no_mapa, fila = set(), [mapa.resolve()]
        while fila:
            atual = fila.pop()
            for destino in ligacoes[atual]:
                if destino not in no_mapa:
                    no_mapa.add(destino)
                    if destino.name == "MAPA.md":
                        fila.append(destino)
        livres = {"CLAUDE.md", "MAPA.md", "README.md"}
        fora = [n for n in notas
                if n.name not in livres and not historico(n) and n.resolve() not in no_mapa]
        mostrar("Fora do mapa", [rel(n) for n in fora])

    mostrar("Notas repetidas", [" = ".join(map(rel, g)) for g in iguais.values() if len(g) > 1])

    pesados = [(a.stat().st_size / 1048576, a) for a in arquivos if a.is_file()]
    pesados = sorted((p for p in pesados if p[0] > GRANDE_MB), key=lambda p: -p[0])
    mostrar(f"Arquivos acima de {GRANDE_MB} MB", [f"{rel(a)}: {mb:.0f} MB" for mb, a in pesados])


if __name__ == "__main__":
    main()
