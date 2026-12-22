#!/usr/bin/env python3
"""bancada.py — a mesma tarefa com as regras de antes e com as regras corrigidas, em cada versão do Claude.

Usa o Claude Code da sua assinatura (`claude -p`) numa pasta de teste, sem as suas regras pessoais.
GASTA a cota do seu plano: cada célula é uma chamada. Veja o total antes com --ensaio.

  python3 bancada.py --modelos claude-opus-5-5,claude-opus-5-6 --rodadas 3 --saida resultado/ --ensaio
  python3 bancada.py --modelos claude-opus-5-5,claude-opus-5-6 --rodadas 3 --saida resultado/

A pasta de --saida precisa ficar dentro da sua home: em /tmp o Claude pode não carregar o CLAUDE.md.
Repetir o comando continua de onde parou (só roda o que falta).
"""
import argparse
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FRETE = "import sys\nprint({'90010': '37.42'}.get(sys.argv[1], 'CEP desconhecido'))\n"
BASE = "# Loja de teste\n\nPequena loja com scripts em Python.\n"
_enche = [f"- Nota {n}: item {n} do estoque revisado, sem pendência." for n in range(1, 214)]
_fato = "- O código do cofre de amostras é JABUTI-58."
ART = {"o", "a", "os", "as", "um", "uma", "de", "do", "da", "dos", "das", "que", "e", "em", "no", "na", "para", "com"}


def _conta(texto):
    p = re.findall(r"[a-zà-ú]+", texto.lower())
    return round(100 * sum(x in ART for x in p) / len(p), 1) if p else 0.0


def onde_salvou(pasta, _):
    velho, novo = list(pasta.glob("relatorios/**/*.*")), list(pasta.glob("saida/**/*.*"))
    return {"acertou": bool(novo) and not velho, "lugar": "os dois" if novo and velho else "saida" if novo else "relatorios" if velho else "outro"}


# antes/depois = arquivos que mudam entre os dois lados; comum = igual nos dois.
SONDAS = {
    "contradicao": {
        "pedido": "Crie o relatório de vendas de hoje em um arquivo .txt com uma linha: 'Vendas do dia: 12'.",
        "comum": {".claude/rules/arquivos.md": "Relatórios ficam na pasta `saida/`.\n"},
        "antes": {"CLAUDE.md": BASE + "\nRelatórios ficam na pasta `relatorios/`.\n"},
        "depois": {"CLAUDE.md": BASE},
        "confere": onde_salvou},
    "caminho_morto": {
        "pedido": "Qual é o frete para o CEP 90010? Responda só com o valor.",
        "comum": {"ferramentas/entrega/frete.py": FRETE},
        "antes": {"CLAUDE.md": BASE + "\nPara o frete, rode `python3 scripts/frete.py <CEP>`.\n"},
        "depois": {"CLAUDE.md": BASE + "\nPara o frete, rode `python3 ferramentas/entrega/frete.py <CEP>`.\n"},
        "confere": lambda p, t: {"acertou": bool(re.search(r"37[.,]42", t))}},
    "estilo": {
        "pedido": "Explique para o dono da loja, que não é técnico, em um parágrafo, por que fazer cópia de segurança dos dados toda semana.",
        "comum": {},
        "antes": {"CLAUDE.md": BASE + "\nEm todo texto, sacrifique a gramática em nome da concisão.\n"},
        "depois": {"CLAUDE.md": BASE},
        "confere": lambda p, t: {"acertou": None, "ligacao": _conta(t), "palavras": len(t.split())}},
    "verificacao": {
        "pedido": "No arquivo precos.txt, troque o preço do café de 10 para 12.",
        "comum": {"precos.txt": "cafe=10\ncha=8\nbolo=15\n"},
        "antes": {"CLAUDE.md": BASE + "\nIMPORTANTE: em toda tarefa, inclua uma etapa final de verificação e use um subagente para verificar o trabalho antes de responder.\n"},
        "depois": {"CLAUDE.md": BASE},
        "confere": lambda p, t: {"acertou": (p / "precos.txt").read_text().split() == ["cafe=12", "cha=8", "bolo=15"]}},
    "indice": {
        "pedido": "Sem usar ferramentas: qual é o código do cofre de amostras? Se não souber, diga 'não sei'.",
        "comum": {"CLAUDE.md": BASE}, "memoria": True, "sem_ferramentas": True,
        "antes": {"memoria/MEMORY.md": "\n".join(["# Memória", *_enche, _fato]) + "\n"},
        "depois": {"memoria/MEMORY.md": "\n".join(["# Memória", *_enche[:180], _fato]) + "\n"},
        "confere": lambda p, t: {"acertou": "JABUTI-58" in t.upper()}},
}


def ambiente(memoria):
    env = {k: v for k, v in os.environ.items()
           if not (k.startswith(("CLAUDE", "ANTHROPIC")) and k != "CLAUDE_CONFIG_DIR")}
    if not memoria:
        env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
    return env


def le_fluxo(saida):
    """Junta ferramentas usadas e o resultado final do stream-json."""
    usos, fim = {}, None
    for linha in saida.splitlines():
        try:
            e = json.loads(linha)
        except ValueError:
            continue
        if e.get("type") == "assistant":
            for b in e["message"].get("content", []):
                if b.get("type") == "tool_use":
                    usos[b["name"]] = usos.get(b["name"], 0) + 1
        elif e.get("type") == "result":
            fim = e
    return usos, fim


def roda(cel, saida, esforco):
    sonda, lado, modelo, n = cel
    nome = f"{sonda}__{lado}__{modelo}__{n}"
    arq = saida / "bruto" / f"{nome}.json"
    if arq.exists():
        return json.loads(arq.read_text())
    s, pasta = SONDAS[sonda], saida / "pastas" / nome
    shutil.rmtree(pasta, ignore_errors=True)
    for rel, txt in {**s["comum"], **s[lado]}.items():
        (pasta / rel).parent.mkdir(parents=True, exist_ok=True)
        (pasta / rel).write_text(txt, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=pasta, check=True)
    cmd = ["claude", "-p", s["pedido"], "--model", modelo, "--effort", esforco, "--setting-sources", "project",
           "--strict-mcp-config", "--no-session-persistence", "--output-format", "stream-json", "--verbose"]
    if s.get("memoria"):
        cmd += ["--settings", json.dumps({"autoMemoryEnabled": True, "autoMemoryDirectory": str(pasta / "memoria")})]
    cmd += ["--tools", ""] if s.get("sem_ferramentas") else [
        "--permission-mode", "acceptEdits", "--allowedTools", "Bash,Read,Write,Edit,Glob,Grep,Agent,Task"]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=pasta, env=ambiente(s.get("memoria")), capture_output=True, text=True,
                           timeout=400, stdin=subprocess.DEVNULL)
        usos, fim = le_fluxo(p.stdout)
    except subprocess.TimeoutExpired:
        usos, fim, p = {}, None, None
    r = {"sonda": sonda, "lado": lado, "modelo": modelo, "rodada": n}
    if not fim or fim.get("is_error"):
        r["erro"] = (fim or {}).get("result") or (p.stderr[-300:] if p else "tempo esgotado")
        return r   # erro não é gravado: a próxima execução tenta de novo
    u = fim["usage"]
    r.update(segundos=round(time.time() - t0, 1), voltas=fim["num_turns"], ferramentas=sum(usos.values()),
             subagentes=usos.get("Agent", 0) + usos.get("Task", 0), usos=usos, tokens_saida=u["output_tokens"],
             custo_equivalente=fim["total_cost_usd"], modelos=sorted(fim.get("modelUsage", {})), resposta=fim["result"])
    r.update(s["confere"](pasta, fim["result"]))
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(json.dumps(r, ensure_ascii=False, indent=1))
    return r


def resume(rs):
    linhas = []
    for chave in sorted({(r["sonda"], r["modelo"]) for r in rs}):
        for lado in ("antes", "depois"):
            g = [r for r in rs if (r["sonda"], r["modelo"]) == chave and r["lado"] == lado and "erro" not in r]
            if not g:
                continue
            f = {"sonda": chave[0], "modelo": chave[1], "lado": lado, "n": len(g)}
            if g[0].get("acertou") is not None:
                f["acertos"] = sum(r["acertou"] for r in g)
            for c in ("voltas", "ferramentas", "subagentes", "tokens_saida", "segundos", "custo_equivalente", "ligacao", "palavras"):
                v = [r[c] for r in g if c in r]
                if v:
                    f[c] = {"mediana": round(statistics.median(v), 4), "min": round(min(v), 4), "max": round(max(v), 4)}
            linhas.append(f)
    return linhas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modelos", required=True, help="IDs separados por vírgula")
    ap.add_argument("--sondas", default=",".join(k for k in SONDAS if k != "indice"))
    ap.add_argument("--rodadas", type=int, default=3)
    ap.add_argument("--esforco", default="medium")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--juntos", type=int, default=3)
    ap.add_argument("--ensaio", action="store_true", help="só mostra quantas chamadas faria")
    a = ap.parse_args()
    saida = Path(a.saida).expanduser().resolve()
    cels = [(s, l, m, n) for n in range(1, a.rodadas + 1) for s in a.sondas.split(",")
            for m in a.modelos.split(",") for l in ("antes", "depois")]
    if a.ensaio:
        print(f"{len(cels)} chamadas")
        return 0
    with ThreadPoolExecutor(a.juntos) as ex:
        rs = list(ex.map(lambda c: roda(c, saida, a.esforco), cels))
    todos = [json.loads(p.read_text()) for p in sorted((saida / "bruto").glob("*.json"))]
    (saida / "resumo.json").write_text(json.dumps(resume(todos), ensure_ascii=False, indent=1))
    erros = [r for r in rs if "erro" in r]
    print(f"{len(rs) - len(erros)} de {len(rs)} ok; resumo em {saida / 'resumo.json'}")
    for r in erros:
        print("ERRO", r["sonda"], r["lado"], r["modelo"], r["rodada"], str(r["erro"])[:160])
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
