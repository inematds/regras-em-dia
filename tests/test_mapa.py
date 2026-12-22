import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import mapa  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = Path(t.name).resolve()
        self.p = self.d / "proj"
        self.p.mkdir()

    def grava(self, rel, s, base=None):
        f = (base or self.p) / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(s, encoding="utf-8")
        return f


class Indice(Base):
    def test_200_linhas_carregam_inteiro(self):
        m = mapa.mede_indice(self.grava("M.md", "x\n" * 200))
        self.assertEqual((m["carregam"], m["fora"]), (200, 0))

    def test_215_linhas_perdem_15(self):
        f = self.grava("M.md", "x\n" * 215)
        self.assertEqual(mapa.mede_indice(f)["fora"], 15)
        self.assertIn("15 de 215", mapa.mapa(self.p, indices=[f])["plano"]["corrigir_ja"][0])

    def test_limite_de_bytes_vem_antes(self):
        m = mapa.mede_indice(self.grava("M.md", ("a" * 1023 + "\n") * 30))
        self.assertEqual((m["carregam"], m["fora"]), (25, 5))


class Plano(Base):
    def test_projeto_limpo_nao_inventa_achado(self):
        self.grava("CLAUDE.md", "# Projeto\nVeja [guia](guia.md).\n")
        self.grava("guia.md", "ok")
        self.assertEqual(mapa.mapa(self.p)["plano"], {"corrigir_ja": [], "conferir_por_leitor": [], "avisos": []})

    def test_link_quebrado(self):
        self.grava("CLAUDE.md", "Leia [regras](docs/velho.md) e [site](https://x.y).\n")
        ja = mapa.mapa(self.p)["plano"]["corrigir_ja"]
        self.assertEqual(len(ja), 1)
        self.assertIn("docs/velho.md", ja[0])

    def test_exemplo_em_codigo_nao_e_link(self):
        self.grava("CLAUDE.md", "```\n[a](nao.md)\n```\nUse `[b](nem.md)`.\n")
        self.assertEqual(mapa.mapa(self.p)["plano"]["corrigir_ja"], [])

    def test_agente_com_modelo_fixo(self):
        self.grava(".claude/agents/rev.md", "---\nname: rev\nmodel: sonnet\n---\nRevise.\n")
        self.grava(".claude/agents/igual.md", "---\nname: igual\nmodel: inherit\n---\nOi.\n")
        c = mapa.mapa(self.p)["plano"]["conferir_por_leitor"]
        self.assertEqual(len(c), 1)
        self.assertIn("sonnet", c[0])

    def test_modelo_em_script_com_linha(self):
        self.grava("roda.sh", "#!/bin/sh\nclaude -p oi --model claude-opus-5-5\n")
        self.assertEqual(mapa.mapa(self.p)["scripts"], {"claude-opus-5-5": ["roda.sh:2"]})

    def test_agents_e_claude_juntos(self):
        self.grava("CLAUDE.md", "a\n")
        self.grava("AGENTS.md", "b\n")
        self.assertTrue(any("AGENTS.md" in x for x in mapa.mapa(self.p)["plano"]["conferir_por_leitor"]))

    def test_claude_md_longo(self):
        self.grava("CLAUDE.md", "x\n" * 201)
        self.assertTrue(any("201 linhas" in x for x in mapa.mapa(self.p)["plano"]["avisos"]))


class Contas(Base):
    def test_duas_contas_com_a_mesma_regra(self):
        a, b = self.d / "conta1", self.d / "conta2"
        self.grava("CLAUDE.md", "regra\n", a)
        self.grava("skills/s/SKILL.md", "---\nname: s\n---\n", a)
        b.mkdir()
        (b / "CLAUDE.md").symlink_to(a / "CLAUDE.md")
        (b / "skills").symlink_to(a / "skills")
        r = mapa.mapa(self.p, [a, b])
        self.assertTrue(all(len(f["contas"]) == 2 for f in r["arquivos"]))
        self.assertTrue(any("2 arquivo(s) chegam por link" in x for x in r["plano"]["avisos"]))
        self.assertEqual(sum("mais de uma pasta" in x for x in r["plano"]["avisos"]), 1)


class Seguranca(Base):
    def test_nao_le_segredo_nem_segue_link_do_projeto(self):
        self.grava(".claude/settings.json", '{"model":"claude-opus-9-9"}')
        self.grava(".env", "M=claude-opus-9-9\n")
        fora = self.grava("fora/x.sh", "claude-opus-8-8\n", self.d)
        (self.p / "atalho").symlink_to(fora.parent)
        self.assertEqual(mapa.mapa(self.p)["scripts"], {})

    def test_nao_escreve_nada(self):
        self.grava("CLAUDE.md", "a\n")
        antes = sorted((str(x), x.stat().st_mtime_ns) for x in self.p.rglob("*"))
        mapa.mapa(self.p)
        self.assertEqual(antes, sorted((str(x), x.stat().st_mtime_ns) for x in self.p.rglob("*")))


class Linha(Base):
    def roda(self, *a):
        o, e = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e):
            c = mapa.main(list(a))
        return c, o.getvalue(), e.getvalue()

    def test_json_e_pasta_errada(self):
        self.grava("CLAUDE.md", "a\n")
        c, o, _ = self.roda(str(self.p), "--json")
        self.assertEqual((c, len(json.loads(o)["arquivos"])), (0, 1))
        c, _, e = self.roda(str(self.p / "nada"))
        self.assertEqual(c, 2)
        self.assertIn("não achei", e)


if __name__ == "__main__":
    unittest.main()
