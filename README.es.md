# 🧹 Reglas al Día

[![Reglas al Día: encuentra las instrucciones antiguas de tu Claude con /doctor prompt-audit](guia/assets/banner-es.jpg)](https://inematds.github.io/regras-em-dia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Una guía y un kit gratuitos para quienes usan Claude Code y ya acumularon muchas instrucciones. Con el tiempo, algunas reglas se vuelven contradictorias y otras quedan desactualizadas porque se escribieron para una versión anterior de Claude. El comando `/doctor prompt-audit`, que ya viene con Claude Code, encuentra esas reglas y propone cómo corregirlas. El kit muestra cómo usar el resultado, reúne lo que medimos en cuatro versiones de Opus e incluye un mapa para quienes tienen varias cuentas, bots o Codex que leen las mismas reglas.

## 📖 Guía de uso

Consulta la guía completa (página de inicio y paso a paso) en **https://inematds.github.io/regras-em-dia/guia/es/**

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (ruta)** | [la guía](https://inematds.github.io/regras-em-dia/guia/es/) | entender la auditoría, la mejora y las versiones |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.es.md) | pasar del primer informe a las reglas corregidas y probadas |
| **Kit** | este repositorio | el mapa (`mapa.py`), el banco de pruebas y el ejemplo |

## Para empezar, pega esta solicitud en Claude Code

Escribe `/doctor prompt-audit` en tu proyecto, espera el informe y pega lo siguiente:

```text
Explícame el informe de auditoría en lenguaje sencillo, sin cambiar nada todavía. Organiza los hallazgos en tres listas: 1) errores que afectan a cualquier versión de Claude: reglas contradictorias, rutas y comandos que no existen e índice de memoria de más de 200 líneas; 2) texto escrito para versiones anteriores, indicando para qué versión se escribió; 3) lo que solo yo puedo decidir. Cuando encuentres reglas contradictorias, muestra ambos fragmentos lado a lado y pregúntame cuál debe aplicarse. Dime también qué archivos o contenido quedaron fuera de la auditoría. Cuando te dé el sí para cada punto, guarda primero una copia de los archivos, aplica solo lo que aprobé y muéstrame el antes y el después. Pregúntame antes de borrar cualquier regla de seguridad o solicitud de confirmación. Las respuestas del kit están en portugués: tradúcelas al español para que pueda entenderlas.
```

- **¿Solo quieres la auditoría?** Puedes usar el comando directamente en Claude Code 2.1.283 o posterior.
- **¿Dónde descargar el kit?** El kit se distribuye como una carpeta de archivos y se usa sin instalador. **https://github.com/inematds/regras-em-dia**

## Lo que medimos (22/12/2026)

Ejecutamos la misma tarea con la regla antigua y con la corregida, 3 rondas con cada una, en Opus 4.8, 5, 5.5 y 5.6.

| Defecto | Qué pasó |
|---|---|
| Dos reglas contradictorias sobre la carpeta | Opus 4.8 se detuvo a preguntar. Opus 5 y 5.5 usaron una carpeta y Opus 5.6 usó la otra |
| «Verifica siempre con un subagente» | más del doble de tiempo en las cuatro versiones, con el mismo resultado |
| Ruta inexistente | hubo más búsquedas en tres de las cuatro versiones y todas dieron la respuesta correcta |
| «Sacrifica la gramática» | texto telegráfico en las cuatro versiones |
| Información en la línea 215 del índice de memoria | 0 aciertos de 3 con ese índice y 3 de 3 con el índice de 182 líneas |

En total, el tiempo de las 96 llamadas de las cuatro primeras pruebas bajó de 611 s a 350 s (−43%). Son tareas pequeñas diseñadas para mostrar los defectos, así que la mejora en tu proyecto puede variar. Todos los resultados están en [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

Ejecutamos una auditoría real una vez sobre [exemplos/loja](exemplos/loja). Encontró los 4 defectos introducidos para la prueba, conservó la regla válida y dejó los archivos intactos. [Ver el informe](exemplos/relatorio-da-auditoria.md).

---

## El proceso de principio a fin

Quién hace cada paso · 🧠 sesión (tú, con la IA a tu lado) · ⚙️ script · 🤖 `claude -p`.

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/regras-em-dia` | 🧠 |
| 2 | Identificar quién lee cada archivo | `python3 regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude` | ⚙️ |
| 3 | Guardar una copia de las reglas | `cp -r ~/meu-projeto/CLAUDE.md ~/copia-das-regras/` (y una copia de los demás archivos que vayas a cambiar) | 🧠 |
| 4 | Auditar | `/doctor prompt-audit` en Claude Code, dentro del proyecto | 🧠 |
| 5 | Elegir qué cambios aplicar | la solicitud de arriba | 🧠 |
| 6 | Corregir los errores que afectan a todos | «aplica los puntos 1, 3 y 4» | 🧠 |
| 7 | Cambiar el tono solo después de probarlo con cada lector | una tarea habitual en cada modelo o motor | 🧠 |
| 8 | Medir si quieres cifras (consume cuota) | `python3 bancada/bancada.py --modelos <ids> --saida ~/resultado --ensaio` y luego sin `--ensaio` | 🤖 |
| 9 | Repetir al cambiar de versión de Claude | vuelve al paso 2 | 🧠 |

## Instalación técnica

**Requisitos previos.** Claude Code 2.1.283 o posterior (2.1.354 para que la auditoría revise la memoria guardada) y Python 3.10+ para el mapa y el banco de pruebas. Solo se usa la biblioteca estándar. Se probó en Linux con Python 3.12.

Las salidas del kit están en portugués.

### El mapa

```bash
python3 mapa.py ~/meu-projeto --config ~/.claude --config ~/.claude-conta2 --indice <caminho>/MEMORY.md
```

| Opción | Para qué |
|---|---|
| `--config PASTA` | indica la carpeta de una cuenta de Claude Code. Repite la opción para comparar cuentas |
| `--indice ARQUIVO` | mide cuántas líneas de `MEMORY.md` se cargan (200 líneas o 25 KB) |
| `--json` | genera una salida para otro programa |

El mapa funciona en modo de solo lectura. Omite `settings`, `.mcp.json`, `.env` y las credenciales, e ignora los enlaces simbólicos dentro del proyecto. La salida se divide en tres listas: `corrigir já` (corregir de inmediato), `conferir com cada leitor` (verificar con cada lector) y `avisos` (avisos). **La auditoría detecta las reglas contradictorias por su significado.**

### Varias cuentas, bots y Codex

- **Dos cuentas (`CLAUDE_CONFIG_DIR`).** Cada cuenta lee el `CLAUDE.md` personal de su propia carpeta. Desde la versión 2.1.347, la carga se limita a esa carpeta y excluye `~/.claude`. Si ambas carpetas enlazan al mismo archivo, basta con corregirlo una vez para que el cambio se aplique a las dos.
- **Archivos enlazados.** La auditoría puede excluirlos e indicarlo en el informe. Ejecútala también en la carpeta de origen.
- **Bots con un modelo fijo.** El mapa enumera cada modelo especificado en un script. Comprueba si las reglas ajustadas para el modelo de la sesión también funcionan con esos bots.
- **Codex.** Lee `AGENTS.md`. A partir de la versión 2.1.277, Claude Code recurre a `AGENTS.md` únicamente cuando falta `CLAUDE.md`.
- **Historial de git.** Con git 2.45 o posterior, la auditoría usa el historial para identificar la regla más reciente. Con versiones anteriores, te pregunta cuál debe aplicarse.
- Quienes eligen un motor y una cuenta para cada paso pueden usar [EngineBridge](https://github.com/inematds/enginebridge).

### Archivos

| Ruta | Para qué |
|---|---|
| `mapa.py` | identificar quién lee cada archivo de instrucciones |
| `bancada/bancada.py` | ejecutar la misma tarea con la regla antigua y con la corregida |
| `bancada/RESULTADOS.md` · `bancada/resultados/` | consultar lo que medimos y los datos |
| `exemplos/loja/` | proyecto de prueba con 4 defectos introducidos a propósito |
| `exemplos/relatorio-da-auditoria.md` | informe real de la auditoría de `loja` |
| `tests/` | 14 pruebas (`python3 -m unittest discover -s tests`) |

## Fuentes consultadas (22/12/2026)

| Fuente | Qué dice |
|---|---|
| [Memoria y reglas de Claude Code](https://code.claude.com/docs/en/memory) | qué lee la auditoría, que los cambios requieren aprobación, que ante reglas contradictorias Claude puede elegir una arbitrariamente («Claude may pick one arbitrarily») y que el índice tiene un límite de 200 líneas o 25 KB |
| [Buenas prácticas para escribir prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | reemplazar «CRITICAL: You MUST» por una instrucción en tono normal |
| [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | quitar las órdenes de verificación porque el modelo delega con más facilidad |
| [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | quitar las reglas que piden sacrificar la gramática |
| [Registro de cambios de Claude Code](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | las versiones citadas aquí |
| Guía de migración incluida en Claude Code (skill `claude-api`) | qué cambia en Opus 4.8, 5.5 y Fable 5.2 |

Proyecto de INEMA, sin vínculos con Anthropic.

## Guías relacionadas

- [Audita tu Claude](https://inematds.github.io/audite-seu-claude/guia/) (revisión automatizada para quienes migran a Fable 5.2) · [EngineBridge](https://inematds.github.io/enginebridge/guia/) (qué motor y qué cuenta ejecutan cada paso)

---

Gratis en [inema.club](https://inema.club), directo en internet. Licencia MIT.
