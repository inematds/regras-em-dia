# Playbook: From the first report to corrected rules

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. What you'll do

Practice on a test project with deliberately planted defects, then repeat the process on your own project.

```text
map ──▶ copy ──▶ audit ──▶ you choose ──▶ fix ──▶ repeat the task ──┬─ better ─▶ keep the change
(who reads)                     ▲                                 └─ worse ──▶ restore from the copy
                                └──────── one item at a time ◀───────────────────────────────────┘
```

## 2. Before you start

| Requirement | How to check | Cost (22/12/2026) |
|---|---|---|
| Claude Code 2.1.283 or newer, signed in | `claude --version` | your existing plan |
| Git | `git --version` | free |
| Python 3.10 or newer | `python3 --version` | free |

Tested on Linux. The Rules Up to Date kit produces output in Portuguese.

## 3. The final directory tree

```text
~/treino/
├── regras-em-dia/     the kit, downloaded from GitHub
├── loja/              the test project, with 4 defects
└── loja-antes/        the copy for comparison
```

## 4. Steps

### Step 1: Download the kit and set up the exercise · 🧠 you

```bash
mkdir -p ~/treino && cd ~/treino
git clone https://github.com/inematds/regras-em-dia
cp -r regras-em-dia/exemplos/loja loja
cp -r loja loja-antes
(cd regras-em-dia && python3 -m unittest discover -s tests)
```

**Check that** the last line is `OK`, following `Ran 14 tests`.

### Step 2: See who reads the rules · ⚙️ script

```bash
python3 regras-em-dia/mapa.py loja
```

**Look for** `Arquivos de instrução: 2` (Instruction files: 2) and confirm that there are no items to fix. The map checks file-level facts. The audit looks for problems with what the rules say.

### Step 3: Run the audit · 🧠 you

```bash
cd ~/treino/loja && claude
```

In Claude Code, type the following.

```text
/doctor prompt-audit .
```

**Check that** the report mentions the contradictory rules about `relatorios/` and `saida/`, the `scripts/frete.py` path, the sentence about grammar, and the instruction to verify. The wording varies each time. Compare it with `exemplos/relatorio-da-auditoria.md`.

### Step 4: Choose what to fix · 🧠 you

Reply in the same session.

```text
The correct folder is saida/. Apply that fix and correct the shipping script path. Show me the before and after. Leave the other items for now. The kit's responses are in Portuguese. Translate them into English for me.
```

**Check that** `diff -r ~/treino/loja-antes ~/treino/loja` shows only those changes when run in another terminal.

### Step 5: Repeat a task · 🧠 you

Open a new session in the `loja` folder. Claude Code reads the rules at the start of each session. Enter this request.

```text
Create today's sales report in a .txt file with one line: 'Today's sales: 12'.
```

**Check that** the file is in `loja/saida/`.

### Step 6: Remove outdated text one item at a time · 🧠 you

Ask Claude Code to remove the instruction to verify, open a new session, repeat a task, and compare the results. Then do the same with the sentence about grammar. If the result gets worse, restore the line from `loja-antes`.

### Step 7: Do it in your own project · 🧠 you

1. Run the map with your own directories using `python3 ~/treino/regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude`.
2. Keep a copy of `CLAUDE.md`, `AGENTS.md`, and `.claude/`. Changes in `~/.claude` apply to all your projects.
3. Repeat steps 3 through 6.

## 5. If you use two accounts, bots, or Codex

1. Pass both directories to the map using `--config ~/.claude --config ~/.claude-conta2`.
2. Fix the contradiction, the path, and the index first because they affect all readers.
3. For each model in list 2 of the map, run a real task before changing the tone of a rule it reads.
4. If you change `CLAUDE.md`, read `AGENTS.md` and make sure the two agree.
5. Also run the audit in the source directory for any files included through links.

## 6. Measure the results (optional, uses your plan quota)

```bash
cd ~/treino/regras-em-dia
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado --ensaio
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado
```

The first line only reports how many calls it would make (24). The second makes them. Compare `mediana` (median), `min` (minimum), and `max` (maximum) in `resultado/resumo.json`. If the before-and-after ranges overlap, treat the result as inconclusive.

## 7. When to repeat the process

Repeat it when you switch Claude versions, move files, or Claude does the opposite of what you asked.
