# 🧹 Reglas al Día

[![Reglas al Día: encuentra las instrucciones antiguas de tu Claude con /doctor prompt-audit](guia/assets/banner-es.jpg)](https://inematds.github.io/regras-em-dia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Una guía y un kit gratuitos para quienes usan Claude Code y ya acumularon muchas instrucciones. Con el tiempo, algunas reglas se vuelven contradictorias y otras fueron escritas para una versión anterior de Claude. El comando `/doctor prompt-audit`, incluido en Claude Code, encuentra esas reglas y propone cómo corregirlas. El kit muestra cómo usar el resultado, presenta lo que medimos en cuatro versiones de Opus e incluye un mapa para quienes tienen varias cuentas, bots o Codex leyendo las mismas reglas.

## 📖 Guía de uso

La guía completa, con la página de presentación y el paso a paso, está en **https://inematds.github.io/regras-em-dia/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=LZYvAjTOVf0 (Short, 46 s, en portugués: ¿quién lee las reglas de tus agentes?)

## Tres perspectivas

| Perspectiva | Dónde | Para qué |
|---|---|---|
| **Roadmap (ruta)** | [la guía](https://inematds.github.io/regras-em-dia/guia/es/) | entender la auditoría, la mejora y las versiones |
| **Playbook** | [PLAYBOOK.md](PLAYBOOK.es.md) | pasar del primer informe a las reglas corregidas y probadas |
| **Kit** | este repositorio | el mapa (`mapa.py`), el banco de pruebas (`bancada`) y el ejemplo |

## Para empezar, pega esta solicitud en Claude Code

Escribe `/doctor prompt-audit` en tu proyecto, espera el informe y pega lo siguiente

```text
Explícame el informe de la auditoría en lenguaje sencillo, sin cambiar nada todavía. Organiza los hallazgos en tres listas: 1) errores que afectan a cualquier versión de Claude: reglas contradictorias, rutas y comandos que no existen, e índice de memoria de más de 200 líneas; 2) texto escrito para versiones anteriores, indicando para qué versión se escribió; 3) lo que solo yo puedo decidir. Cuando haya reglas contradictorias, muéstrame los dos fragmentos uno al lado del otro y pregúntame cuál debe quedar vigente. Dime también qué no leyó la auditoría. Con mi aprobación, y para cada punto por separado, guarda primero una copia de los archivos, aplica solo lo que aprobé y muéstrame el antes y el después. No borres ninguna regla de seguridad ni solicitud de confirmación sin preguntarme. Las respuestas del kit están en portugués. Tradúcelas al español para que pueda entenderlas.
```

- **¿Solo quieres la auditoría?** Claude Code 2.1.283 o posterior ya incluye el comando, así que puedes usarlo sin descargar nada.
- **¿Dónde se descarga el kit?** El kit viene como una carpeta de archivos y se usa sin instalador. **https://github.com/inematds/regras-em-dia**

## Qué medimos (22/12/2026)

Ejecutamos la misma tarea con la regla antigua y con la corregida, 3 rondas con cada una, en Opus 4.8, 5, 5.5 y 5.6.

| Defecto | Qué pasó |
|---|---|
| Dos reglas contradictorias sobre la carpeta | Opus 4.8 se detuvo y preguntó. Opus 5 y 5.5 usaron una carpeta y Opus 5.6 usó la otra |
| «Verifica siempre con un subagente» | las cuatro versiones tardaron más del doble y obtuvieron el mismo resultado |
| Ruta que no existe | tres de las cuatro versiones hicieron más búsquedas y todas dieron la respuesta correcta |
| «Sacrifica la gramática» | las cuatro produjeron texto telegráfico. Opus 5.5 escribió menos y gastó más tokens |
| Información en la línea 215 del índice de memoria | 0 aciertos en 3 intentos, frente a 3 en 3 con el índice de 182 líneas |

En total, el tiempo de las 96 llamadas de las primeras cuatro pruebas bajó de 611 s a 350 s (−43%). Usamos tareas pequeñas para mostrar los defectos. La mejora en tu proyecto puede variar. Los resultados están en [bancada/RESULTADOS.md](bancada/RESULTADOS.md).

Ejecutamos la auditoría real una vez en [exemplos/loja](exemplos/loja). Encontró los 4 defectos introducidos a propósito, conservó la regla válida y dejó los archivos intactos. [Informe](exemplos/relatorio-da-auditoria.md)

## Cuánto cuesta

La guía y el kit son gratis. Necesitas un plan que te dé acceso a Claude Code; consulta el precio en el sitio oficial. La auditoría y las pruebas gastan el límite de ese plan. Con la suscripción no hay cobro por llamada, y el kit no pide clave de API.

- **🧠 IA:** Claude Code hace la auditoría, explica el informe, aplica lo que aprobaste y repite las tareas de prueba. Todo gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El mapa muestra quién lee cada archivo de reglas. Se ejecuta en tu computadora con Python, solo lee y no gasta IA.

## Qué incluye el kit

Este kit te ayuda a ver quién lee cada regla de tu Claude, pedir que se corrija lo que estorba y probar el cambio antes de confiar en él. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Mapa de quién lee las reglas](mapa.py)**: enumera qué corregir ya y qué revisar con cada modelo, cuenta o bot que lee tus reglas. Solo lee, no cambia nada.
- **[Medidor del índice de la memoria](mapa.py)**: cuenta cuántas líneas del índice de la memoria quedan fuera al inicio de la sesión. Es una opción del mapa.
- **[Solicitud lista para el informe](README.es.md)**: le pide a Claude que explique la auditoría en tres listas y que solo cambie lo que apruebes, con una copia guardada antes.
- **[Banco de pruebas de antes y después](bancada/bancada.py)**: repite tareas de prueba con la regla vieja y con la corregida, y anota aciertos, tiempo y consumo en cada versión de Claude.

**Qué más incluye**

- **[Playbook](PLAYBOOK.es.md)**: te lleva de la práctica en un proyecto de prueba a las reglas de tu proyecto, con lo que debes revisar en cada paso.
- **[Tienda de práctica](exemplos/loja)**: trae un proyecto pequeño con 4 defectos puestos a propósito y una regla buena, para que practiques sin tocar el tuyo.
- **[Informe de ejemplo (en portugués)](exemplos/relatorio-da-auditoria.md)**: muestra la auditoría real hecha sobre la tienda: los 4 hallazgos, el motivo de cada uno y los reemplazos propuestos.
- **[Resultados medidos (en portugués)](bancada/RESULTADOS.md)**: reúne lo que medimos en cuatro versiones de Opus, con 3 rondas de cada lado, incluso donde no hubo mejora.
- **[Pruebas del mapa](tests/test_mapa.py)**: comprueba en 14 pruebas que el mapa encuentra lo que promete, no abre archivos con secretos y no altera nada.

---

## El proceso, de principio a fin

🧠 sesión (tú, con ayuda de la IA) · ⚙️ script · 🤖 `claude -p`.

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/regras-em-dia` | 🧠 |
| 2 | Identificar quién lee cada archivo (desde la carpeta donde descargaste el kit) | `python3 regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude` | ⚙️ |
| 3 | Guardar una copia de las reglas | `mkdir -p ~/copia-das-regras && cp ~/meu-projeto/CLAUDE.md ~/copia-das-regras/` (y copia cualquier otro archivo que vayas a cambiar) | 🧠 |
| 4 | Auditar | `/doctor prompt-audit` en Claude Code, dentro del proyecto | 🧠 |
| 5 | Elegir qué cambios aplicar | la solicitud de arriba | 🧠 |
| 6 | Corregir los errores que afectan a todos | «aplica los puntos 1, 3 y 4» | 🧠 |
| 7 | Cambiar el tono solo después de hacer pruebas con cada lector | una tarea habitual en cada modelo o motor | 🧠 |
| 8 | Medir si quieres cifras (consume cuota) | `python3 regras-em-dia/bancada/bancada.py --modelos claude-opus-5-6 --saida ~/resultado --ensaio` y luego sin `--ensaio` | 🤖 |
| 9 | Repetir al cambiar de versión de Claude | vuelve al paso 2 | 🧠 |

## Instalación técnica

**Requisitos previos.** Claude Code 2.1.283 o posterior (2.1.354 para que la auditoría revise la memoria guardada) y Python 3.10+ para el mapa y el banco de pruebas. Solo se usa la biblioteca estándar. El kit se probó en Linux con Python 3.12.

Las salidas del kit están en portugués.

### El mapa

```bash
cd regras-em-dia
python3 mapa.py ~/meu-projeto --config ~/.claude --config ~/.claude-conta2 --indice ~/.claude/projects/PASTA-DO-PROJETO/memory/MEMORY.md
```

| Opción | Para qué |
|---|---|
| `--config PASTA` | indica la carpeta de una cuenta de Claude Code. Repite la opción para comparar cuentas |
| `--indice ARQUIVO` | mide cuántas líneas de `MEMORY.md` se cargan (200 líneas o 25 KB) |
| `--json` | genera una salida para otro programa |

El mapa solo lee archivos. Omite settings, `.mcp.json`, `.env` y las credenciales, e ignora los enlaces dentro del proyecto. La salida se divide en tres listas: `corrigir já` (corregir de inmediato), `conferir com cada leitor` (verificar con cada lector) y `avisos` (avisos). **La auditoría detecta las reglas contradictorias por su significado.**

### Varias cuentas, bots y Codex

- **Dos cuentas (`CLAUDE_CONFIG_DIR`).** Claude Code lee el `CLAUDE.md` personal de la carpeta de la cuenta. Desde la 2.1.347, solo carga el de la cuenta seleccionada. Si ambas carpetas apuntan al mismo archivo mediante un enlace, corregirlo una vez cambia las dos.
- **Archivos enlazados.** La auditoría puede omitirlos e indicarlo en el informe. Ejecútala también en la carpeta de origen.
- **Bots con un modelo fijo.** El mapa enumera los modelos especificados en los scripts. Una regla ajustada para el modelo de la sesión podría fallar con esos modelos.
- **Codex.** Lee `AGENTS.md`. Claude Code 2.1.277 o posterior usa `AGENTS.md` únicamente cuando falta `CLAUDE.md`.
- **Historial de git.** Con git 2.45 o superior, la auditoría usa el historial para identificar la regla más reciente. En versiones anteriores, te pregunta cuál debe quedar vigente.
- Si eliges el motor y la cuenta para cada etapa, puedes usar [EngineBridge](https://github.com/inematds/enginebridge).

### Archivos

| Ruta | Para qué |
|---|---|
| `mapa.py` | identificar quién lee cada archivo de instrucciones |
| `bancada/bancada.py` | ejecutar la misma tarea con la regla antigua y con la corregida |
| `bancada/RESULTADOS.md` · `bancada/resultados/` | consultar lo que medimos y los datos |
| `exemplos/loja/` | probar con un proyecto que tiene 4 defectos introducidos a propósito |
| `exemplos/relatorio-da-auditoria.md` | consultar el informe real de la auditoría de la tienda |
| `tests/` | ejecutar 14 pruebas con `python3 -m unittest discover -s tests` |

## Fuentes consultadas (22/12/2026)

| Fuente | Qué dice |
|---|---|
| [Memoria y reglas de Claude Code](https://code.claude.com/docs/en/memory) | qué lee la auditoría, que requiere tu intervención para aplicar cambios y que el índice tiene un límite de 200 líneas o 25 KB. Ante reglas contradictorias, “Claude may pick one arbitrarily” (Claude puede elegir una arbitrariamente) |
| [Buenas prácticas para prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | reemplazar «CRITICAL: You MUST» por un tono normal |
| [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) | quitar las órdenes de verificación, ya que el modelo delega con más facilidad |
| [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | quitar las reglas que llevan a omitir elementos gramaticales |
| [Registro de cambios de Claude Code](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | las versiones citadas aquí |
| Guía de migración incluida en Claude Code (skill `claude-api`) | qué cambia en Opus 4.8, 5.5 y Fable 5.2 |

Proyecto de INEMA, sin vínculo con Anthropic.

## Guías relacionadas

- [Audita tu Claude](https://inematds.github.io/audite-seu-claude/guia/) (revisión automatizada para quienes van a migrar a Fable 5.2) · [EngineBridge](https://inematds.github.io/enginebridge/guia/) (qué motor y qué cuenta se usan en cada etapa)

---

Gratis en [inema.club](https://inema.club), directamente en internet. Licencia MIT.
