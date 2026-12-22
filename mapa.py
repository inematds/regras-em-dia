#!/usr/bin/env python3
"""mapa.py — quem lê cada arquivo de instrução do seu Claude Code, e em que ordem auditar.

Só leitura: não muda arquivo, não usa rede e não chama modelo. Prepara o /doctor prompt-audit em
ambientes com mais de um leitor (modelos, contas ou motores diferentes lendo a mesma regra).

  python3 mapa.py [PASTA]            mapa do projeto
  python3 mapa.py [PASTA] --config ~/.claude --config ~/.claude-conta2
  python3 mapa.py [PASTA] --indice CAMINHO/MEMORY.md
  python3 mapa.py [PASTA] --json

Nunca abre settings, .mcp.json, .env nem credencial.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

IGNORA = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
RAIZES = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md")
PASTAS = ("rules", "skills", "commands", "agents", "output-styles")
SCRIPTS = {".sh", ".bash", ".py", ".js", ".mjs", ".ts", ".yaml", ".yml"}
LIMITE_LINHAS, LIMITE_BYTES = 200, 25 * 1024   # o que carrega do MEMORY.md no início da sessão
ALVO_CLAUDE_MD = 200                           # tamanho recomendado para cada CLAUDE.md
MODELO = re.compile(r"\bclaude-(?:opus|sonnet|haiku|fable|mythos)-\d+(?:-\d+)?\b|\bgpt-\d[\w.-]*\b")
FRONT = re.compile(r"\A---\n(.*?)\n---", re.S)
LINK_MD = re.compile(r"\]\((?!https?:|mailto:|#|/|~)([^)\s#]+)")


def texto(p):
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def anda(raiz):
    """Arquivos sob raiz, sem entrar em link simbólico nem em pasta de dependência."""
    for pasta, subs, nomes in os.walk(raiz, followlinks=False):
        subs[:] = sorted(s for s in subs if s not in IGNORA and not (Path(pasta) / s).is_symlink())
        for n in sorted(nomes):
            yield Path(pasta) / n


def modelo_fixo(t):
    """Modelo do frontmatter de skill, comando ou agente (None = usa o da sessão)."""
    m = FRONT.match(t or "")
    if m:
        for linha in m.group(1).splitlines():
            if linha.startswith("model:"):
                v = linha.split(":", 1)[1].strip().strip("\"'")
                return v if v and v != "inherit" else None
    return None


def ficha(p, tipo, origem):
    link = p.is_symlink()
    t = texto(p)
    f = {"arquivo": str(p), "tipo": tipo, "origem": origem, "link": link,
         "destino": str(p.resolve()), "linhas": len(t.splitlines()) if t is not None else None,
         "modelo_fixo": modelo_fixo(t) if tipo != "raiz" else None, "quebrados": []}
    if t is not None:
        for alvo in LINK_MD.findall(re.sub(r"```.*?```|`[^`\n]*`", "", t, flags=re.S)):
            if not re.search(r"[<>{}*$%]", alvo) and not (p.resolve().parent / alvo).exists():
                f["quebrados"].append(alvo)
    return f


def da_config(base, origem):
    achados = []
    for nome in PASTAS:
        d = base / nome
        if not d.is_dir():
            continue
        if nome == "skills":
            itens = [s / "SKILL.md" for s in sorted(d.iterdir()) if (s / "SKILL.md").is_file()]
        else:
            itens = [p for p in anda(d) if p.suffix == ".md"]
        for p in itens:
            f = ficha(p, nome, origem)
            f["link"] = f["link"] or p.parent.is_symlink() or d.is_symlink()
            achados.append(f)
    return achados


def modelos_em_scripts(raiz):
    """Modelos escritos dentro de script: leitores que não aparecem na sessão."""
    usos = {}
    for p in anda(raiz):
        if p.suffix in SCRIPTS and not p.is_symlink() and ".env" not in p.name and p.stat().st_size < 500_000:
            for n, linha in enumerate((texto(p) or "").splitlines(), 1):
                for m in MODELO.findall(linha):
                    usos.setdefault(m, []).append(f"{p.relative_to(raiz)}:{n}")
    return usos


def mede_indice(p):
    b = p.read_bytes()
    linhas = b.splitlines(keepends=True)
    carrega = soma = 0
    for l in linhas[:LIMITE_LINHAS]:
        if soma + len(l) > LIMITE_BYTES:
            break
        soma += len(l)
        carrega += 1
    return {"arquivo": str(p), "linhas": len(linhas), "bytes": len(b), "carregam": carrega,
            "fora": len(linhas) - carrega}


def mapa(raiz, configs=(), indices=()):
    raiz = Path(raiz).resolve()
    arquivos = [ficha(p, "raiz", "projeto") for p in anda(raiz) if p.name in RAIZES]
    arquivos += da_config(raiz / ".claude", "projeto")
    for c in configs:
        c = Path(c).expanduser()
        if (c / "CLAUDE.md").is_file():
            arquivos.append(ficha(c / "CLAUDE.md", "raiz", str(c)))
        arquivos += da_config(c, str(c))
    contas = {}
    for f in arquivos:
        contas.setdefault(f["destino"], set()).add(f["origem"])
    for f in arquivos:
        f["contas"] = sorted(contas[f["destino"]])
    r = {"projeto": str(raiz), "arquivos": arquivos, "scripts": modelos_em_scripts(raiz),
         "indices": [mede_indice(Path(i).expanduser()) for i in indices],
         "claude_md": (raiz / "CLAUDE.md").is_file(), "agents_md": (raiz / "AGENTS.md").is_file()}
    r["plano"] = plano(r)
    return r


def plano(r):
    """Primeiro o que é erro para qualquer leitor; depois o que depende do modelo."""
    ja, conferir, avisos = [], [], []
    for i in r["indices"]:
        if i["fora"]:
            ja.append(f"{i['arquivo']}: {i['fora']} de {i['linhas']} linhas não carregam no início da sessão")
    vistos = set()
    for f in r["arquivos"]:
        if f["destino"] in vistos:
            continue
        vistos.add(f["destino"])
        for q in f["quebrados"]:
            ja.append(f"{f['arquivo']}: aponta para {q}, que não existe")
        if f["tipo"] == "raiz" and (f["linhas"] or 0) > ALVO_CLAUDE_MD:
            avisos.append(f"{f['arquivo']}: {f['linhas']} linhas (o recomendado é menos de {ALVO_CLAUDE_MD})")
        if f["modelo_fixo"]:
            conferir.append(f"{f['arquivo']}: lido pelo modelo {f['modelo_fixo']}, não pelo da sessão")
    for m, onde in sorted(r["scripts"].items()):
        conferir.append(f"{m}: escrito em {len(onde)} ponto(s) de script, ex.: {onde[0]}")
    comuns = {f["destino"] for f in r["arquivos"] if len(f["contas"]) > 1}
    if comuns:
        avisos.append(f"{len(comuns)} arquivo(s) valem em mais de uma pasta de conta; corrigir uma vez muda todas")
    links = sorted({f["destino"] for f in r["arquivos"] if f["link"]})
    if links:
        avisos.append(f"{len(links)} arquivo(s) chegam por link; a auditoria pode pular: rode dentro da pasta de origem")
    if r["agents_md"] and r["claude_md"]:
        conferir.append("AGENTS.md e CLAUDE.md existem juntos: outro motor (ex.: Codex) lê o AGENTS.md; os dois precisam concordar")
    return {"corrigir_ja": ja, "conferir_por_leitor": conferir, "avisos": avisos}


def imprime(r):
    print(f"Projeto: {r['projeto']}\nArquivos de instrução: {len(r['arquivos'])}")
    for titulo, chave in (("1. CORRIGIR JÁ (erro para qualquer modelo)", "corrigir_ja"),
                          ("2. CONFERIR COM CADA LEITOR (depende do modelo)", "conferir_por_leitor"),
                          ("3. AVISOS", "avisos")):
        itens = r["plano"][chave]
        print(f"\n{titulo}: {len(itens)}")
        for i in itens:
            print(f"  - {i}")
    print("\nPróximo passo: /doctor prompt-audit no Claude Code. Este mapa não acha contradição de sentido; a auditoria acha.")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta", nargs="?", default=".")
    ap.add_argument("--config", action="append", default=[], help="pasta de conta do Claude Code (repetível)")
    ap.add_argument("--indice", action="append", default=[], help="MEMORY.md para medir (repetível)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    faltam = [c for c in [a.pasta, *a.config] if not Path(c).expanduser().is_dir()]
    faltam += [i for i in a.indice if not Path(i).expanduser().is_file()]
    if faltam:
        print("não achei: " + ", ".join(faltam), file=sys.stderr)
        return 2
    r = mapa(Path(a.pasta).expanduser(), a.config, a.indice)
    print(json.dumps(r, ensure_ascii=False, indent=2)) if a.json else imprime(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
