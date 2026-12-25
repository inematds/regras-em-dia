# 🧹 Rules Up to Date

[![Rules Up to Date: find outdated instructions in Claude with /doctor prompt-audit](guia/assets/banner-en.jpg)](https://inematds.github.io/regras-em-dia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

A free guide and kit for Claude Code users who have accumulated a lot of instructions. Over time, some rules become contradictory, while others were written for an older version of Claude. The built-in `/doctor prompt-audit` command finds those rules and suggests fixes. The kit shows how to use the audit results, shares what we measured across four versions of Opus, and provides a map for anyone with multiple accounts, bots, or Codex reading the same rules.

## 📖 User guide

Full guide with an overview and step-by-step instructions at **https://inematds.github.io/regras-em-dia/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=LZYvAjTOVf0 (Short, 46 s, in Portuguese: who reads your agents’ rules?)

## Three views

| View | Where | What it’s for |
|---|---|---|
| **Roadmap (learning path)** | [the guide](https://inematds.github.io/regras-em-dia/guia/en/) | understand the audit, the gains, and the versions |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.en.md) | go from the first report to corrected and tested rules |
| **Kit** | this repository | the map (`mapa.py`), the test bench, and the example |

## Getting started with a prompt to paste into Claude Code

Run `/doctor prompt-audit` in your project, wait for the report, then paste the following prompt.

```text
Explain the audit report to me in plain language. Leave the files untouched for now. Use three lists: 1) issues that affect any version of Claude: contradictory rules, paths and commands that don’t exist, and a memory index over 200 lines; 2) text written for older versions, with the version it was written for; 3) decisions only I can make. For each contradiction, show me both passages side by side and ask which rule should apply. Also tell me what the audit didn’t read. Once I approve each item individually, back up the files first, apply only the changes I approved, and show me the before and after. Ask me before removing any safety rule or confirmation requirement. The kit outputs are in Portuguese. Translate them into English for me.
```

- **Just want the audit?** The command comes with Claude Code 2.1.283 or later, so you can run it without downloading the kit.
- **Where can I download the kit?** Download the folder of files directly from **https://github.com/inematds/regras-em-dia**.

## What we measured (22/12/2026)

We ran the same task with the old rule and with the corrected rule, 3 runs apiece, on Opus 4.8, 5, 5.5, and 5.6.

| Issue | What happened |
|---|---|
| Two contradictory rules about which folder to use | Opus 4.8 stopped to ask which folder to use, Opus 5 and 5.5 used one folder, and Opus 5.6 used the other |
| “Always verify with a subagent” | More than doubled the runtime on all four versions and produced the same result |
| Path that doesn’t exist | Three of the four versions ran more searches, and all four got the answer right |
| “Sacrifice grammar” | All four produced terse text, and Opus 5.5 produced shorter text while using more tokens |
| Information on line 215 of the memory index | 0 correct answers out of 3. With a 182-line index, 3 out of 3 were correct |

Across the 96 calls in the first four tests, total runtime fell from 611 s to 350 s (−43%). These were small tasks designed to expose specific issues, so your gains may vary. See [bancada/RESULTADOS.md](bancada/RESULTADOS.md) for the full results.

A single run of the actual audit on [exemplos/loja](exemplos/loja) found all 4 seeded issues, kept the valid rule, and left the files untouched. See the [report](exemplos/relatorio-da-auditoria.md).

## How much it costs

The guide and the kit are free. You need a plan that includes access to Claude Code; check the price on the official website. The audit and the tests use up that plan's limit. With a subscription, there's no charge per call, and the kit doesn't ask for an API key.

- **🧠 AI:** Claude Code runs the audit, explains the report, applies what you approved, and repeats the test tasks. All of it uses your plan's limit.
- **⚙️ Software, no AI:** The map shows who reads each rules file. It runs on your computer with Python, only reads, and uses no AI.

## What’s in the kit

This kit helps you see who reads each of your Claude rules, ask for fixes to whatever gets in the way, and test the change before you rely on it. Here’s what you get:

**The main pieces**

- **[Map of who reads the rules](mapa.py)**: lists what to fix right away and what to check with each model, account, or bot that reads your rules. It only reads and changes nothing.
- **[Memory index meter](mapa.py)**: counts how many lines of the memory index get left out at the start of a session. It's an option in the map.
- **[Ready-made prompt for the report](README.en.md)**: asks Claude to explain the audit in three lists and change only what you approve, with a backup copy saved first.
- **[Before-and-after test bench](bancada/bancada.py)**: repeats test tasks with the old rule and the corrected rule, and records correct results, time, and cost for each version of Claude.

**What else is included**

- **[Playbook](PLAYBOOK.en.md)**: takes you from practicing on a test project to the rules for your own project, with what to check at each step.
- **[Practice shop](exemplos/loja)**: gives you a small project with 4 planted problems and one good rule, so you can practice without touching your own.
- **[Sample report (in Portuguese)](exemplos/relatorio-da-auditoria.md)**: shows the real audit run on the shop: the 4 findings, the reason for each one, and the suggested replacements.
- **[Measured results (in Portuguese)](bancada/RESULTADOS.md)**: gathers what we measured across four versions of Opus, with 3 runs on each side, including where there was no improvement.
- **[Map tests](tests/test_mapa.py)**: checks in 14 tests that the map finds what it promises, doesn't open secret files, and doesn't change anything.

---

## The process from start to finish

Who does each step? 🧠 Session (you and the AI) · ⚙️ Script · 🤖 `claude -p`.

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/regras-em-dia` | 🧠 |
| 2 | Map which tools read each file (from the directory where you downloaded the kit) | `python3 regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude` | ⚙️ |
| 3 | Back up the rules | `mkdir -p ~/copia-das-regras && cp ~/meu-projeto/CLAUDE.md ~/copia-das-regras/` (and back up any other files you’ll change) | 🧠 |
| 4 | Run the audit | `/doctor prompt-audit` in Claude Code, from inside the project | 🧠 |
| 5 | Choose which changes to apply | the prompt above | 🧠 |
| 6 | Fix the issues that affect all versions | “apply items 1, 3, and 4” | 🧠 |
| 7 | Adjust the tone only after testing with each tool that reads the rules | run a task you do regularly with each model or engine | 🧠 |
| 8 | Measure the difference if you want numbers (uses quota) | `python3 regras-em-dia/bancada/bancada.py --modelos claude-opus-5-6 --saida ~/resultado --ensaio`, then run it again without `--ensaio` | 🤖 |
| 9 | Repeat when you change Claude versions | go back to step 2 | 🧠 |

## Technical setup

**Prerequisites** are Claude Code 2.1.283 or later (2.1.354 for the audit to check saved memory) and Python 3.10+ for the map and test bench. The kit uses only the standard library. Tested on Linux with Python 3.12.

The kit’s output is in Portuguese.

### The map

```bash
cd regras-em-dia
python3 mapa.py ~/meu-projeto --config ~/.claude --config ~/.claude-conta2 --indice ~/.claude/projects/PASTA-DO-PROJETO/memory/MEMORY.md
```

| Option | What it’s for |
|---|---|
| `--config PASTA` | Claude Code account directory. Repeat to compare accounts. |
| `--indice ARQUIVO` | measures how many lines of `MEMORY.md` load (200 lines or 25 KB) |
| `--json` | output for another program |

The map runs in read-only mode. It skips settings, `.mcp.json`, `.env`, and credentials, and leaves links inside the project unfollowed. It groups its output into three lists, `corrigir já` (fix now), `conferir com cada leitor` (check with each tool that reads the rules), and `avisos` (warnings). **Use the audit to find rules whose meanings contradict each other.**

### Multiple accounts, bots, and Codex

- **Two accounts (`CLAUDE_CONFIG_DIR`)**. Claude Code reads the personal `CLAUDE.md` from the account directory. Since 2.1.347, it loads only that account’s directory. If both directories link to the same file, editing it once updates the rules for both.
- **Linked files**. The audit may skip these and flag them in the report. Run it in the source directory as well.
- **Bots with a fixed model**. The map lists each model specified in a script. A rule tuned for the model in your current session may behave differently with those models.
- **Codex** reads `AGENTS.md`. Claude Code uses it as a fallback when `CLAUDE.md` is missing (2.1.277 or later).
- **Git history**. With Git 2.45 or later, the audit uses the history to identify the newest rule. On earlier versions, it asks you which rule should apply.
- If you choose an engine and account for each step, you can use [EngineBridge](https://github.com/inematds/enginebridge).

### Files

| Path | What it’s for |
|---|---|
| `mapa.py` | shows which tools read each instruction file |
| `bancada/bancada.py` | runs the same task with the old rule and with the corrected rule |
| `bancada/RESULTADOS.md` · `bancada/resultados/` | measurements and data |
| `exemplos/loja/` | test project with 4 seeded issues |
| `exemplos/relatorio-da-auditoria.md` | actual audit report for `loja` |
| `tests/` | run the 14 tests with `python3 -m unittest discover -s tests` |

## Sources (accessed on 22/12/2026)

| Source | What it says |
|---|---|
| [Claude Code memory and rules](https://code.claude.com/docs/en/memory) | what the audit reads, how it leaves changes to the user, how it handles contradictory rules (“Claude may pick one arbitrarily”), and the memory index limit of 200 lines or 25 KB |
| [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | use a normal tone in place of “CRITICAL: You MUST” |
| [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | remove instructions to verify results. Opus 5 delegates more readily |
| [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | remove rules that tell Claude to sacrifice grammar |
| [Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | the versions cited here |
| Migration guide included with Claude Code (the `claude-api` skill) | what changes in Opus 4.8, 5.5, and Fable 5.2 |

An independent INEMA project, unaffiliated with Anthropic.

## Related guides

- [Audit Your Claude](https://inematds.github.io/audite-seu-claude/guia/) (automated scan for users moving to Fable 5.2) · [EngineBridge](https://inematds.github.io/enginebridge/guia/) (which engine and account run each step)

---

Free to use directly online at [inema.club](https://inema.club). MIT License.
