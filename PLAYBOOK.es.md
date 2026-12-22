# Playbook: del primer informe a las reglas corregidas

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Lo que vas a hacer

Practicar en un proyecto de prueba con errores introducidos a propósito y luego repetir el proceso en el tuyo.

```text
mapa ──▶ copia ──▶ auditoría ──▶ eliges ──▶ corriges ──▶ repites la tarea ──┬─ mejoró ───▶ lo dejas así
(quién lee)                                    ▲                         └─ empeoró ──▶ restauras la copia
                                               └────── un cambio a la vez ◀─────────────────────────────┘
```

## 2. Antes de empezar

| Requisito | Cómo verificarlo | Costo (22/12/2026) |
|---|---|---|
| Claude Code 2.1.283 o posterior, con la sesión iniciada | `claude --version` | el plan que ya tienes |
| Git | `git --version` | gratis |
| Python 3.10 o posterior | `python3 --version` | gratis |

Probado en Linux. Las salidas del kit están en portugués.

## 3. La estructura de carpetas al final

```text
~/treino/
├── regras-em-dia/     el kit Reglas al Día, descargado de GitHub
├── loja/              el proyecto de prueba, con 4 errores
└── loja-antes/        la copia para comparar
```

## 4. Pasos

### Paso 1: descargar el kit y preparar la práctica · 🧠 tú

```bash
mkdir -p ~/treino && cd ~/treino
git clone https://github.com/inematds/regras-em-dia
cp -r regras-em-dia/exemplos/loja loja
cp -r loja loja-antes
(cd regras-em-dia && python3 -m unittest discover -s tests)
```

**Verifica que** la última línea sea `OK` (correcto), después de `Ran 14 tests` (se ejecutaron 14 pruebas).

### Paso 2: ver quién lee las reglas · ⚙️ script

```bash
python3 regras-em-dia/mapa.py loja
```

**Verifica que** aparezca `Arquivos de instrução: 2` (archivos de instrucciones: 2) y que no haya nada que corregir. El mapa solo comprueba datos de los archivos. La auditoría detecta los problemas de significado.

### Paso 3: auditar · 🧠 tú

En Claude Code, escribe:

```bash
cd ~/treino/loja && claude
```

Una vez dentro de Claude Code, escribe:

```text
/doctor prompt-audit .
```

**Verifica que** el informe mencione las reglas contradictorias sobre `relatorios/` y `saida/`, la ruta `scripts/frete.py`, la frase sobre gramática y la instrucción de verificar. El texto cambia cada vez. Compáralo con `exemplos/relatorio-da-auditoria.md`.

### Paso 4: elegir · 🧠 tú

Responde en la misma sesión:

```text
La carpeta correcta es saida/. Aplica esa corrección y la de la ruta del script de envíos. Muestra el antes y el después. Aún no cambies las demás.
```

**Verifica que** en otra terminal, `diff -r ~/treino/loja-antes ~/treino/loja` muestre solo esos cambios.

### Paso 5: repetir una tarea · 🧠 tú

Abre una sesión nueva en la carpeta `loja` (las reglas se leen al inicio de la sesión) y pide:

```text
Crea el informe de ventas de hoy en un archivo .txt con una línea: 'Ventas del día: 12'.
Las respuestas del kit están en portugués. Tradúcelas al español para la persona que las va a leer.
```

**Verifica que** el archivo esté en `loja/saida/`.

### Paso 6: quitar el texto anterior, un cambio a la vez · 🧠 tú

Pide que se elimine la instrucción de verificar, abre una sesión nueva, repite una tarea y compara el resultado. Luego haz lo mismo con la frase sobre gramática. Si empeora, restaura la línea desde `loja-antes`.

### Paso 7: hacerlo en tu proyecto · 🧠 tú

1. Ejecuta el mapa con tus carpetas: `python3 ~/treino/regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude`.
2. Guarda una copia de `CLAUDE.md`, `AGENTS.md` y `.claude/`. Los cambios en `~/.claude` se aplican a todos tus proyectos.
3. Repite los pasos 3 a 6.

## 5. Si tienes dos cuentas, bots o Codex

1. Pasa las dos carpetas al mapa: `--config ~/.claude --config ~/.claude-conta2`.
2. Corrige primero la contradicción, la ruta y el índice. Esas correcciones sirven para todos los que leen las reglas.
3. Para cada modelo de la lista 2 del mapa, ejecuta una tarea real antes de cambiar el tono de una regla que ese modelo lee.
4. Si cambiaste `CLAUDE.md`, lee `AGENTS.md` y asegúrate de que ambos coincidan.
5. Ejecuta también la auditoría en la carpeta de origen de los archivos enlazados.

## 6. Medir con números (opcional, consume la cuota de tu plan)

```bash
cd ~/treino/regras-em-dia
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado --ensaio
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado
```

El comando con `--ensaio` solo indica cuántas llamadas haría (24). El siguiente las ejecuta. Compara `mediana` (mediana), `min` (mínimo) y `max` (máximo) en `resultado/resumo.json`. Si los rangos del antes y el después se superponen, considera que no hay un resultado concluyente.

## 7. Cuándo repetir el proceso

Cuando cambies de versión de Claude, cuando muevas archivos y cuando Claude haga lo contrario de lo que le pediste.
