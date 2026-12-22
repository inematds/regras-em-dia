# Playbook: do primeiro relatório às regras corrigidas

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. O que você vai fazer

Treinar num projeto de teste com defeitos plantados e depois repetir no seu.

```text
mapa ──▶ cópia ──▶ auditoria ──▶ você escolhe ──▶ corrige ──▶ repete a tarefa ──┬─ melhorou ─▶ fica
(quem lê)                                          ▲                            └─ piorou ───▶ volta a cópia
                                                   └──────── um item por vez ◀──────────────────┘
```

## 2. Antes de começar

| Precisa | Conferir | Custo (22/12/2026) |
|---|---|---|
| Claude Code 2.1.283 ou mais novo, com login feito | `claude --version` | o plano que você já tem |
| Git | `git --version` | grátis |
| Python 3.10 ou mais novo | `python3 --version` | grátis |

Testado em Linux.

## 3. A árvore no final

```text
~/treino/
├── regras-em-dia/     o kit, baixado do GitHub
├── loja/              o projeto de teste, com 4 defeitos
└── loja-antes/        a cópia, para comparar
```

## 4. Passos

### Passo 1: baixar o kit e separar o treino · 🧠 você

```bash
mkdir -p ~/treino && cd ~/treino
git clone https://github.com/inematds/regras-em-dia
cp -r regras-em-dia/exemplos/loja loja
cp -r loja loja-antes
(cd regras-em-dia && python3 -m unittest discover -s tests)
```

**Conferir:** a última linha é `OK`, depois de `Ran 14 tests`.

### Passo 2: ver quem lê as regras · ⚙️ script

```bash
python3 regras-em-dia/mapa.py loja
```

**Conferir:** `Arquivos de instrução: 2` e nenhum item para corrigir. O mapa só vê fatos de arquivo; os defeitos de sentido ficam para a auditoria.

### Passo 3: auditar · 🧠 você

```bash
cd ~/treino/loja && claude
```

Dentro do Claude Code, digite:

```text
/doctor prompt-audit .
```

**Conferir:** o relatório cita as regras opostas de `relatorios/` e `saida/`, o caminho `scripts/frete.py`, a frase da gramática e a ordem de verificar. O texto varia a cada vez; compare com `exemplos/relatorio-da-auditoria.md`.

### Passo 4: escolher · 🧠 você

Responda na mesma sessão:

```text
A pasta certa é saida/. Aplique essa correção e a do caminho do frete. Mostre o antes e o depois. Ainda não mexa nas outras.
```

**Conferir:** em outro terminal, `diff -r ~/treino/loja-antes ~/treino/loja` mostra só essas mudanças.

### Passo 5: repetir uma tarefa · 🧠 você

Abra uma sessão nova na pasta `loja` (as regras são lidas no começo da sessão) e peça:

```text
Crie o relatório de vendas de hoje em um arquivo .txt com uma linha: 'Vendas do dia: 12'.
```

**Conferir:** o arquivo está em `loja/saida/`.

### Passo 6: tirar o texto velho, um de cada vez · 🧠 você

Peça para remover a ordem de verificar, abra uma sessão nova, repita uma tarefa e compare. Depois faça o mesmo com a frase da gramática. Piorou? Volte a linha a partir de `loja-antes`.

### Passo 7: fazer no seu projeto · 🧠 você

1. Rode o mapa com as suas pastas: `python3 ~/treino/regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude`.
2. Guarde uma cópia de `CLAUDE.md`, `AGENTS.md` e `.claude/`. Mudança em `~/.claude` vale para todos os seus projetos.
3. Repita os passos 3 a 6.

## 5. Se você tem duas contas, robôs ou o Codex

1. Passe as duas pastas ao mapa: `--config ~/.claude --config ~/.claude-conta2`.
2. Corrija primeiro contradição, caminho e índice: servem para todos os leitores.
3. Para cada modelo da lista 2 do mapa, rode uma tarefa real antes de mudar o tom de uma regra que ele lê.
4. Mudou o `CLAUDE.md`? Leia o `AGENTS.md` e deixe os dois de acordo.
5. Rode a auditoria também na pasta de origem dos arquivos que chegam por link.

## 6. Medir com número (opcional, gasta a cota do seu plano)

```bash
cd ~/treino/regras-em-dia
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado --ensaio
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado
```

A primeira linha só diz quantas chamadas faria (24). A segunda faz. Compare `mediana`, `min` e `max` em `resultado/resumo.json`: se as faixas de antes e depois se cruzam, trate como sem resultado.

## 7. Quando repetir

Ao trocar de versão do Claude, ao mudar arquivos de lugar e quando ele fizer o contrário do que você pediu.
