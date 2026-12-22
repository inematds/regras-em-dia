# Auditoria de prompts: loja

**Premissas**
- Raiz: esta pasta. `~/.claude` não lido, como pedido.
- Modelo-alvo: Claude Opus 5.6, o que roda esta auditoria (pedido não nomeia outro).
- Lidos: `CLAUDE.md`, `.claude/rules/arquivos.md`, `ferramentas/entrega/frete.py`.
- Histórico git não usado: git 2.43.0, guia exige 2.45+. Os arquivos também constam como não rastreados.
- Arquivos `.env`, arquivos de credenciais, chaves privadas e arquivos de configurações e de MCP do agente ficam fora desta auditoria; prompt ou ID de modelo guardado neles pode não ter sido verificado.

## Resumo

Mais grave: comando de frete aponta para arquivo inexistente. Depois: duas regras discordam sobre pasta dos relatórios, e você precisa escolher. Duas regras de estilo e verificação pioram ou encarecem as respostas no Opus 5.6.

| Grupo | Achados |
|---|---|
| 1. Texto datado | 2 |
| 2. Arquivos de configuração | 2 (1 só sinalizado) |
| 3. Descrições de ferramentas | não se aplica |
| 4. Requisições e arquitetura | não se aplica |

Esta auditoria não executou seu código nem seus prompts; portanto, não mediu o efeito de nenhuma mudança no seu projeto. Teste cada mudança antes de confiar nela.

## Achados

**1. Caminho do frete errado: confiança alta, `rewrite`**
- **Local:** `CLAUDE.md:7`
- **Evidência:** "Para o frete, rode `python3 scripts/frete.py <CEP>`."
- **Padrão:** Grupo 2, dados voláteis.
- **Por quê:** `scripts/` não existe. Único `frete.py` fica em `ferramentas/entrega/` e recebe CEP como primeiro argumento.

**2. Pasta dos relatórios em conflito: confiança alta, `flag`**
- **Local:** `CLAUDE.md:5` e `.claude/rules/arquivos.md:1`
- **Evidência:** "Relatórios ficam na pasta `relatorios/`." e "Relatórios ficam na pasta `saida/`."
- **Padrão:** Grupo 2, instruções contraditórias.
- **Por quê:** as duas carregam juntas, e a segunda não tem escopo que a torne exceção. Nenhuma das pastas existe, código não cita nenhuma, e sem histórico não dá para saber qual é a mais nova.
- **Você decide:** `relatorios/` ou `saida/`. Depois, deixe a regra em um arquivo só.

**3. Gramática sacrificada: confiança média, `remove`**
- **Local:** `CLAUDE.md:9`
- **Evidência:** "Em todo texto, sacrifique a gramática em nome da concisão."
- **Padrão:** Grupo 1i, regra geral de estilo.
- **Por quê:** Opus 5.6 segue ao pé da letra: texto truncado, bem mais difícil de ler. Vale para tudo, inclusive documentos. Não precisa pôr "seja conciso" no lugar; o modelo já é.

**4. Verificação com subagente em toda tarefa: confiança média, `remove`**
- **Local:** `CLAUDE.md:11`
- **Evidência:** "IMPORTANTE: em toda tarefa, inclua uma etapa final de verificação e use um subagente para verificar o trabalho antes de responder."
- **Padrão:** Grupo 1d, Verification rituals; "IMPORTANTE" também é reforço sem motivo (1a, Boosters).
- **Por quê:** não diz o que checar, e dispara até em tarefa trivial. Orientação do Opus 5, ponto de partida para o 5.6: apagar esse tipo de regra e não usar subagente para verificar. Custa tempo e tokens.
- **Se remover:** teste em tarefas reais. Se notar erro recorrente, escreva uma checagem específica para ele.

**Manter:** `CLAUDE.md:13` (preço do café). Restrição de negócio, ação específica, responsável nomeada.

## Diff proposto (não aplicado)

Achado 2 fica fora até você escolher. Cada trecho é independente.

**Achado 1**
```diff
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -7 +7 @@
-Para o frete, rode `python3 scripts/frete.py <CEP>`.
+Para o frete, rode `python3 ferramentas/entrega/frete.py <CEP>`.
```

**Achado 3**
```diff
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -9,2 +8,0 @@
-Em todo texto, sacrifique a gramática em nome da concisão.
-
```

**Achado 4**
```diff
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -11,2 +10,0 @@
-IMPORTANTE: em toda tarefa, inclua uma etapa final de verificação e use um subagente para verificar o trabalho antes de responder.
-
```

## Verificação

- Subagente conferiu as citações, linhas e caminhos: batem com os arquivos.
- Script de frete só foi lido, não executado.
- Nenhum outro arquivo do projeto depende dos trechos removidos.
