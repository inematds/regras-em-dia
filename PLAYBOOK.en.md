# Playbook: From the first report to corrected rules

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. What you’ll do

Practice on a test project with deliberate defects, then repeat the process on your own project.

```text
map ───────▶ backup ──▶ audit ──▶ you choose ──▶ fix ──▶ repeat the task ──┬─ improved ─▶ keep it
(who reads)                                      ▲                         └─ got worse ─▶ restore from backup
                                                 └──────── one item at a time ◀─────────────────────────────┘
```

## 2. Before you start

| Requirement | How to check | Cost (22/12/2026) |
|---|---|---|
| Claude Code 2.1.283 or newer, signed in | `claude --version` | your current plan |
| Git | `git --version` | free |
| Python 3.10 or newer | `python3 --version` | free |

Tested on Linux. The kit’s output is in Portuguese.

## 3. The final directory tree

```text
~/treino/
├── regras-em-dia/     the Rules Up to Date kit, downloaded from GitHub
├── loja/              the test project, with 4 defects
└── loja-antes/        the backup for comparison
```

## 4. Steps

### Step 1: Download the kit and set up the practice project · 🧠 you

```bash
mkdir -p ~/treino && cd ~/treino
git clone https://github.com/inematds/regras-em-dia
cp -r regras-em-dia/exemplos/loja loja
cp -r loja loja-antes
(cd regras-em-dia && python3 -m unittest discover -s tests)
```

**Check** that the last line is `OK`, after `Ran 14 tests`.

### Step 2: See who reads the rules · ⚙️ script

```bash
python3 regras-em-dia/mapa.py loja
```

**Check** for `Arquivos de instrução: 2` (Instruction files: 2) and confirm there are no items to fix. The map checks file-level facts. The audit checks what the rules say.

### Step 3: Run the audit · 🧠 you

```bash
cd ~/treino/loja && claude
```

In Claude Code, enter:

```text
/doctor prompt-audit .
```

**Check** that the report mentions the contradictory rules about `relatorios/` and `saida/`, the `scripts/frete.py` path, the sentence about grammar, and the instruction to run a check. The wording varies each time. Compare it with `exemplos/relatorio-da-auditoria.md`.

### Step 4: Choose what to fix · 🧠 you

Reply in the same session:

```text
The correct folder is saida/. Apply that fix and correct the shipping script path. Show me the before and after. Leave the other items for later. The kit’s responses are in Portuguese, so translate them into English for me.
```

**Check** in another terminal that `diff -r ~/treino/loja-antes ~/treino/loja` shows only those changes.

### Step 5: Repeat a task · 🧠 you

Open a new session in the `loja` folder. The rules are read at the start of each session. Ask:

```text
Create today’s sales report in a .txt file with one line: 'Today’s sales: 12'.
```

**Check** that the file is in `loja/saida/`.

### Step 6: Remove outdated instructions one at a time · 🧠 you

Ask Claude to remove the instruction to run a check, then open a new session, repeat a task, and compare the results. Do the same with the sentence about grammar. If the results get worse, restore the line from `loja-antes`.

### Step 7: Do the same in your own project · 🧠 you

1. Run the map on your own folders with `python3 ~/treino/regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude`.
2. Back up `CLAUDE.md`, `AGENTS.md`, and `.claude/`. Changes to `~/.claude` affect all your projects.
3. Repeat steps 3 through 6.

## 5. If you have two accounts, bots, or Codex

1. Pass both folders to the map with `--config ~/.claude --config ~/.claude-conta2`.
2. Fix the contradiction, path, and index first. Those fixes apply to every reader.
3. For each model in list 2 of the map, run a real task before changing the tone of a rule it reads.
4. Changed `CLAUDE.md`? Read `AGENTS.md` and make sure the two agree.
5. Run the audit in the source folder for any files you access through links.

## 6. Measure the results (optional, uses your plan’s quota)

```bash
cd ~/treino/regras-em-dia
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado --ensaio
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado
```

The first command reports how many calls it would make (24). The second makes those calls. Compare `mediana` (median), `min` (minimum), and `max` (maximum) in `resultado/resumo.json`. If the before and after ranges overlap, treat the result as inconclusive.

## 7. When to repeat

Repeat the process when you switch Claude versions, move files, or see Claude do the opposite of what you asked.
