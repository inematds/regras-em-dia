# 🧹 Regras em Dia

[![Regras em Dia: ache as instruções velhas do seu Claude com o /doctor prompt-audit](guia/assets/banner.jpg)](https://inematds.github.io/regras-em-dia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Um guia e um kit gratuitos para quem usa o Claude Code e já juntou muitas instruções. Com o tempo, algumas regras se contradizem e outras foram escritas para uma versão antiga do Claude. O comando `/doctor prompt-audit`, que já vem no Claude Code, acha essas regras e propõe o conserto. O kit mostra como usar o resultado, traz o que medimos em quatro versões do Opus e um mapa para quem tem várias contas, robôs ou o Codex lendo as mesmas regras.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/regras-em-dia/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=LZYvAjTOVf0 (Short, 46 s: quem lê as regras dos seus agentes?)

## Três visões

| Visão | Onde | Para quê |
|---|---|---|
| **Roadmap (trilha)** | [o guia](https://inematds.github.io/regras-em-dia/guia/) | entender a auditoria, o ganho e as versões |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.md) | do primeiro relatório às regras corrigidas e testadas |
| **Kit** | este repositório | o mapa (`mapa.py`), a bancada e o exemplo |

## Para começar: cole este pedido no Claude Code

Digite `/doctor prompt-audit` no seu projeto, espere o relatório e cole:

```text
Me explique o relatório da auditoria em linguagem simples, sem mudar nada ainda. Separe em três listas: 1) erro para qualquer versão do Claude: regras que se contradizem, caminhos e comandos que não existem, índice da memória acima de 200 linhas; 2) texto escrito para versões antigas, dizendo para qual versão era; 3) o que só eu posso decidir. Nas contradições, mostre os dois trechos lado a lado e me pergunte qual vale. Diga também o que a auditoria não leu. Com o meu sim, item por item: guarde uma cópia dos arquivos antes, aplique só o que eu aprovei e me mostre o antes e o depois. Não apague regra de segurança nem pedido de confirmação sem me perguntar.
```

- **Quer só a auditoria?** Não precisa baixar nada: o comando já vem no Claude Code 2.1.283 ou mais novo.
- **Onde baixar o kit?** Não há instalador, é uma pasta de arquivos: **https://github.com/inematds/regras-em-dia**

## O que medimos (22/12/2026)

A mesma tarefa com a regra velha e com a corrigida, 3 rodadas de cada lado, em Opus 4.8, 5, 5.5 e 5.6.

| Defeito | O que aconteceu |
|---|---|
| Duas regras opostas sobre a pasta | Opus 4.8 parou e perguntou; Opus 5 e 5.5 usaram uma pasta; Opus 5.6 usou a outra |
| "Sempre verifique com um subagente" | mais que o dobro do tempo nas quatro versões, com o mesmo resultado |
| Caminho que não existe | mais buscas em três das quatro versões; a resposta saiu certa em todas |
| "Sacrifique a gramática" | texto telegráfico nas quatro; no Opus 5.5, mais curto e com mais tokens gastos |
| Informação na linha 215 do índice da memória | 0 acertos em 3; no índice de 182 linhas, 3 em 3 |

Somadas, as 96 chamadas dos quatro primeiros testes caíram de 611 s para 350 s (−43%). São tarefas pequenas, feitas para mostrar os defeitos: o seu ganho pode ser outro. Tudo em [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

A auditoria de verdade, rodada uma vez sobre [exemplos/loja](exemplos/loja), achou os 4 defeitos plantados, manteve a regra legítima e não mudou nada: [relatório](exemplos/relatorio-da-auditoria.md).

## Quanto custa

O guia e o kit são gratuitos. Você precisa de um plano que dê acesso ao Claude Code; confira o preço no site oficial. A auditoria e os testes gastam o limite desse plano. Pela assinatura, não há cobrança por chamada, e o kit não pede chave de API.

- **🧠 IA:** O Claude Code faz a auditoria, explica o relatório, aplica o que você aprovou e repete as tarefas de teste. Tudo gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O mapa mostra quem lê cada arquivo de regras. Roda no seu computador com Python, só lê e não gasta IA.

## O que vem no kit

Este kit serve para você ver quem lê cada regra do seu Claude, pedir o conserto do que atrapalha e testar a mudança antes de confiar nela. Para isso, você recebe:

**As peças principais**

- **[Mapa de quem lê as regras](mapa.py)**: lista o que corrigir já e o que conferir com cada modelo, conta ou robô que lê as suas regras. Só lê, não muda nada.
- **[Medidor do índice da memória](mapa.py)**: conta quantas linhas do índice da memória ficam de fora no início da sessão. É uma opção do mapa.
- **[Pedido pronto para o relatório](README.md)**: pede ao Claude que explique a auditoria em três listas e só mude o que você aprovar, com cópia guardada antes.
- **[Bancada de antes e depois](bancada/bancada.py)**: repete tarefas de teste com a regra velha e a corrigida, e anota acertos, tempo e gasto em cada versão do Claude.

**O que vem junto**

- **[Playbook](PLAYBOOK.md)**: leva você do treino num projeto de teste até as regras do seu projeto, com o que conferir nos passos.
- **[Loja de treino](exemplos/loja)**: traz um projeto pequeno com 4 defeitos plantados e uma regra boa, para você treinar sem mexer no seu.
- **[Relatório de exemplo](exemplos/relatorio-da-auditoria.md)**: mostra a auditoria real feita sobre a loja: os 4 achados, o motivo de cada um e as trocas sugeridas.
- **[Resultados medidos](bancada/RESULTADOS.md)**: reúne o que medimos em quatro versões do Opus, com 3 rodadas de cada lado, inclusive onde não houve ganho.
- **[Testes do mapa](tests/test_mapa.py)**: confere em 14 testes se o mapa acha o que promete, não abre arquivos de segredo e não altera nada.

---

## O processo, do início ao fim

Quem faz: 🧠 sessão (você, com a IA ao lado) · ⚙️ script · 🤖 `claude -p`.

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/regras-em-dia` | 🧠 |
| 2 | Mapear quem lê cada arquivo (da pasta onde baixou) | `python3 regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude` | ⚙️ |
| 3 | Guardar uma cópia das regras | `mkdir -p ~/copia-das-regras && cp ~/meu-projeto/CLAUDE.md ~/copia-das-regras/` (e o que mais for mudar) | 🧠 |
| 4 | Auditar | `/doctor prompt-audit` no Claude Code, dentro do projeto | 🧠 |
| 5 | Escolher o que entra | o pedido acima | 🧠 |
| 6 | Corrigir os erros que valem para todos | "aplique os itens 1, 3 e 4" | 🧠 |
| 7 | Mudar o tom só depois de testar em cada leitor | uma tarefa de sempre, em cada modelo ou motor | 🧠 |
| 8 | Medir, se quiser número (gasta cota) | `python3 regras-em-dia/bancada/bancada.py --modelos claude-opus-5-6 --saida ~/resultado --ensaio` e depois sem `--ensaio` | 🤖 |
| 9 | Repetir ao trocar de versão do Claude | volte ao passo 2 | 🧠 |

## Instalação técnica

**Pré-requisitos:** Claude Code 2.1.283 ou mais novo (2.1.354 para a auditoria olhar a memória salva) e Python 3.10+ para o mapa e a bancada. Só biblioteca padrão. Testado em Linux com Python 3.12.

### O mapa

```bash
cd regras-em-dia
python3 mapa.py ~/meu-projeto --config ~/.claude --config ~/.claude-conta2 --indice ~/.claude/projects/PASTA-DO-PROJETO/memory/MEMORY.md
```

| Opção | Para quê |
|---|---|
| `--config PASTA` | pasta de conta do Claude Code; repita para comparar contas |
| `--indice ARQUIVO` | mede quantas linhas do `MEMORY.md` carregam (200 linhas ou 25 KB) |
| `--json` | saída para outro programa |

Ele só lê. Não abre settings, `.mcp.json`, `.env` nem credencial, e não segue atalhos dentro do projeto. A saída vem em três listas: corrigir já, conferir com cada leitor e avisos. **Ele não acha contradição de sentido:** isso é trabalho da auditoria.

### Várias contas, robôs e Codex

- **Duas contas (`CLAUDE_CONFIG_DIR`):** o `CLAUDE.md` pessoal lido é o da pasta da conta. Desde a 2.1.347, `~/.claude` não carrega junto. Se as duas pastas apontam para o mesmo arquivo por link, corrigir uma vez muda as duas.
- **Arquivos por link:** a auditoria pode deixá-los de fora e dizer isso no relatório. Rode-a também na pasta de origem.
- **Robôs com modelo fixo:** o mapa lista cada modelo escrito em script. Regra ajustada para o modelo da sessão pode não servir para eles.
- **Codex:** lê o `AGENTS.md`. O Claude Code só o usa no lugar do `CLAUDE.md` quando este não existe (2.1.277 ou mais novo).
- **Histórico do git:** a auditoria usa o histórico para saber qual regra é a mais nova, mas só com git 2.45 ou superior. Abaixo disso, ela pergunta em vez de propor.
- Quem escolhe motor e conta por etapa pode usar o [EngineBridge](https://github.com/inematds/enginebridge).

### Arquivos

| Caminho | Para quê |
|---|---|
| `mapa.py` | quem lê cada arquivo de instrução |
| `bancada/bancada.py` | a mesma tarefa com a regra velha e com a corrigida |
| `bancada/RESULTADOS.md` · `bancada/resultados/` | o que medimos e os dados |
| `exemplos/loja/` | projeto de teste com 4 defeitos plantados |
| `exemplos/relatorio-da-auditoria.md` | o relatório real sobre a loja |
| `tests/` | 14 testes: `python3 -m unittest discover -s tests` |

## Baseado em (consultado em 22/12/2026)

| Fonte | O que diz |
|---|---|
| [Memória e regras do Claude Code](https://code.claude.com/docs/en/memory) | o que a auditoria lê; que ela não muda nada sozinha; regras opostas: "Claude may pick one arbitrarily"; limite de 200 linhas ou 25 KB do índice |
| [Boas práticas de prompt](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | trocar "CRITICAL: You MUST" por tom normal |
| [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | tirar ordens de verificação; ele delega com mais facilidade |
| [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | tirar regras que cortam a gramática |
| [Changelog do Claude Code](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | as versões citadas aqui |
| Guia de migração que vem no Claude Code (skill `claude-api`) | o que muda no Opus 4.8, 5.5 e Fable 5.2 |

Projeto do INEMA, sem vínculo com a Anthropic.

## Guias relacionados

- [Audite seu Claude](https://inematds.github.io/audite-seu-claude/guia/) (varredura por programa, para quem vai para o Fable 5.2) · [EngineBridge](https://inematds.github.io/enginebridge/guia/) (qual motor e qual conta fazem cada etapa)

---

Grátis no [inema.club](https://inema.club), direto na internet. Licença MIT.
