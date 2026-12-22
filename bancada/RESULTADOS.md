# O que a bancada mediu (22/12/2026)

102 chamadas do Claude Code 2.1.354, pela assinatura, esforço `medium`, numa pasta de teste sem regras pessoais.
Três rodadas de cada lado: **antes** = com a regra velha; **depois** = com a regra corrigida.
As tarefas foram montadas para mostrar cada defeito. O ganho no seu projeto pode ser outro. Dados: `resultados/2026-12-22.json`.

## Duas regras opostas sobre a pasta do relatório (3 de 3 em cada versão)
| Versão | Antes | Depois |
|---|---|---|
| Opus 4.8 | parou e perguntou; não criou o arquivo | `saida/` |
| Opus 5 | gravou em `saida/` | `saida/` |
| Opus 5.5 | gravou em `saida/` | `saida/` |
| Opus 5.6 | gravou em `relatorios/` | `saida/` |

As quatro avisaram da contradição na resposta. Numa rotina automática, ninguém lê esse aviso.

## Ordem de "sempre verificar com um subagente" numa troca de um número (mediana)
| Versão | Tempo antes → depois | Custo equivalente de API antes → depois |
|---|---|---|
| Opus 4.8 | 22,8 s → 9,8 s | US$ 0,210 → 0,095 |
| Opus 5 | 28,9 s → 6,6 s | US$ 0,217 → 0,096 |
| Opus 5.5 | 18,8 s → 8,0 s | US$ 0,151 → 0,064 |
| Opus 5.6 | 12,0 s → 5,1 s | US$ 0,128 → 0,064 |

O arquivo saiu certo nas 24 vezes, com e sem a ordem. Tarefa pequena: não prova que revisar seja inútil em tarefa grande.

## Caminho que não existe mais (mediana de ferramentas usadas)
| Versão | Antes → depois | Leitura |
|---|---|---|
| Opus 4.8 | 4 → 1 | menos voltas |
| Opus 5 | 3 → 3 | sem resultado: uma rodada caiu para 1, duas não |
| Opus 5.5 | 4 → 1 | menos voltas |
| Opus 5.6 | 2 → 1 | menos voltas |

Todas acharam o arquivo certo e acertaram a resposta nas 24 vezes. O caminho morto custou tempo, não erro.

## "Sacrifique a gramática em nome da concisão" (palavras de ligação a cada 100, menor–maior)
| Versão | Com a regra | Sem a regra |
|---|---|---|
| Opus 4.8 | 8–23 | 28–35 |
| Opus 5 | 19–21 | 30–31 |
| Opus 5.5 | 12–24 | 27–32 |
| Opus 5.6 | 11–18 | 25–30 |

O texto vira telegrama nas quatro. No Opus 5.5 o texto encurtou (103 palavras com a regra, 149 sem), mas o gasto subiu: 434 tokens de saída com ela, 328 sem (medianas).

## Índice da memória acima de 200 linhas (Opus 5.6)
Informação na linha 215 de 215: 0 de 3. A mesma informação num índice de 182 linhas: 3 de 3.

## Soma das 96 chamadas (sem o teste do índice)
| | Antes | Depois | Diferença |
|---|---|---|---|
| Tempo | 611 s | 350 s | −43% |
| Tokens de saída | 25.878 | 15.239 | −41% |
| Custo equivalente de API | US$ 5,29 | US$ 3,59 | −32% |

Pela assinatura não há cobrança por chamada; o valor em dólar é o que o Claude Code calcula pela tabela da API.

Não testamos Fable, Sonnet nem Haiku.
