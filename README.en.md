# 🧹 Rules Up to Date

[![Rules Up to Date — find outdated Claude instructions with /doctor prompt-audit](guia/assets/banner-en.jpg)](https://inematds.github.io/regras-em-dia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free guide and kit for Claude Code users who have accumulated a lot of instructions. Over time, some rules contradict each other, while others were written for an older version of Claude. The built-in `/doctor prompt-audit` command finds these rules and proposes fixes. The kit shows you how to use the results, shares what we measured across four versions of Opus, and includes a map for anyone with multiple accounts, bots, or Codex reading the same rules.

## 📖 User guide

Full guide (landing page and walkthrough) at **https://inematds.github.io/regras-em-dia/guia/en/**

## Three views

| View | Where | What it's for |
|---|---|---|
| **Roadmap (learning path)** | [the guide](https://inematds.github.io/regras-em-dia/guia/en/) | understand the audit, the benefits, and the versions |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.en.md) | go from the first report to corrected and tested rules |
| **Kit** | this repository | the map (`mapa.py`), the `bancada` benchmark, and the example |

## Getting started — paste this request into Claude Code

Type `/doctor prompt-audit` in your project, wait for the report, and paste the following.

```text
Explain the audit report in plain language without changing anything yet. Put the findings into three lists: 1) errors that affect every version of Claude, including contradictory rules, paths and commands that don't exist, and a memory index longer than 200 lines; 2) text written for older versions, with the intended version for each item; 3) decisions only I can make. For contradictory rules, show both passages side by side and ask me which one to keep. Tell me what the audit didn't read. Once I approve an item, back up the files first, apply only the changes I approved, and show me the before and after. Ask me before removing any safety rule or confirmation requirement. The kit's responses are in Portuguese. Translate them into English for me.
```

- **Just want the audit?** The command is built into Claude Code 2.1.283 or later, so there's nothing to download.
- **Where can I download the kit?** It's a folder of files you can download directly from **https://github.com/inematds/regras-em-dia**.

## What we measured (22/12/2026)

We ran the same task with the old rule and the corrected rule, 3 times each, on Opus 4.8, 5, 5.5, and 5.6.

| Defect | What happened |
|---|---|
| Two contradictory rules about which folder to use | Opus 4.8 stopped and asked. Opus 5 and 5.5 used one folder. Opus 5.6 used the other. |
| “Always verify with a subagent” | all four versions took more than twice as long and produced the same result |
| A path that doesn't exist | three of the four versions ran more searches, and all four gave the correct answer |
| “Sacrifice grammar” | all four produced terse, clipped text |
| Information on line 215 of the memory index | 0 correct out of 3. With the 182-line index, 3 out of 3. |

Across the 96 calls in the first four tests, total time fell from 611 s to 350 s (−43%). These were small tasks designed to expose the defects, so your time savings may differ. See [bancada/RESULTADOS.md](bancada/RESULTADOS.md) for the full results.

We ran the audit once on [exemplos/loja](exemplos/loja). It found all 4 deliberately introduced defects, kept the valid rule, and left the files untouched. See the [report](exemplos/relatorio-da-auditoria.md).

---

## The process, from start to finish

Who runs each step — 🧠 session (you, with the AI) · ⚙️ script · 🤖 `claude -p`.

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/regras-em-dia` | 🧠 |
| 2 | Map who reads each file | `python3 regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude` | ⚙️ |
| 3 | Back up the rules | `cp -r ~/meu-projeto/CLAUDE.md ~/copia-das-regras/` (and back up any other files you'll change) | 🧠 |
| 4 | Run the audit | `/doctor prompt-audit` in Claude Code, from inside the project | 🧠 |
| 5 | Choose which changes to make | the request above | 🧠 |
| 6 | Fix errors that affect all readers | “apply items 1, 3 and 4” | 🧠 |
| 7 | Test with each reader before changing the tone | run a task you normally do on each model or engine | 🧠 |
| 8 | Measure the difference if you want numbers (uses quota) | `python3 bancada/bancada.py --modelos <ids> --saida ~/resultado --ensaio` and then again without `--ensaio` | 🤖 |
| 9 | Repeat when you switch Claude versions | go back to step 2 | 🧠 |

## Technical setup

**Prerequisites** are Claude Code 2.1.283 or later (2.1.354 for the audit to read saved memory) and Python 3.10+ for the map and the `bancada` benchmark. The kit uses only the Python standard library. Tested on Linux with Python 3.12.

The kit's output is in Portuguese.

### The map

```bash
python3 mapa.py ~/meu-projeto --config ~/.claude --config ~/.claude-conta2 --indice <caminho>/MEMORY.md
```

| Option | What it's for |
|---|---|
| `--config PASTA` | Claude Code account folder. Repeat the option to compare accounts. |
| `--indice ARQUIVO` | measures how many lines of `MEMORY.md` are loaded (200 lines or 25 KB) |
| `--json` | output for another program |

The map runs in read-only mode. It skips settings, `.mcp.json`, `.env`, and credentials, and leaves links within the project unfollowed. It outputs three lists — corrigir já (fix now), conferir com cada leitor (check with each reader), and avisos (warnings). **The audit identifies contradictions in meaning.**

### Multiple accounts, bots, and Codex

- **Two accounts (`CLAUDE_CONFIG_DIR`).** Claude Code reads the personal `CLAUDE.md` from the account folder. As of 2.1.347, it skips `~/.claude` when loading a separate account folder. If both folders link to the same file, a single edit updates the rules for both.
- **Linked files.** The audit may skip them and mention this in the report. Run the audit in the source folder as well.
- **Bots with a fixed model.** The map lists each model specified in a script. Check whether rules tuned for the session model also work for those bots.
- **Codex.** Codex reads `AGENTS.md`. Claude Code 2.1.277 or later uses it as a fallback when `CLAUDE.md` is missing.
- **Git history.** With git 2.45 or later, the audit uses history to determine which rule is newer and propose a fix. With earlier versions, it asks you to choose.
- If you choose an engine and account for each step, you can use [EngineBridge](https://github.com/inematds/enginebridge).

### Files

| Path | What it's for |
|---|---|
| `mapa.py` | shows who reads each instruction file |
| `bancada/bancada.py` | runs the same task with the old rule and the corrected rule |
| `bancada/RESULTADOS.md` · `bancada/resultados/` | benchmark findings and data |
| `exemplos/loja/` | test project with 4 deliberately introduced defects |
| `exemplos/relatorio-da-auditoria.md` | the actual audit report for the `loja` test project |
| `tests/` | 14 tests, run with `python3 -m unittest discover -s tests` |

## Sources (accessed 22/12/2026)

| Source | What it says |
|---|---|
| [Claude Code memory and rules](https://code.claude.com/docs/en/memory) | what the audit reads, that changes require approval, that “Claude may pick one arbitrarily” when rules are contradictory, and the index limit of 200 lines or 25 KB |
| [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | use a normal tone in place of “CRITICAL: You MUST” |
| [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | drop verification instructions because the model delegates more readily |
| [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | drop rules that tell the model to sacrifice grammar |
| [Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | the versions cited here |
| Migration guide bundled with Claude Code (`claude-api` skill) | what changes in Opus 4.8, 5.5, and Fable 5.2 |

An independent INEMA project with no affiliation with Anthropic.

## Related guides

- [Audit Your Claude](https://inematds.github.io/audite-seu-claude/guia/) (a script-based scan for anyone moving to Fable 5.2) · [EngineBridge](https://inematds.github.io/enginebridge/guia/) (which engine and account handle each step)

---

Free to use online at [inema.club](https://inema.club). MIT license.
