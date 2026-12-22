# Playbook: del primer informe a las reglas corregidas

**🇧🇷 [Português](PLAYBOOK.md) · 🇺🇸 [English](PLAYBOOK.en.md) · 🇪🇸 [Español](PLAYBOOK.es.md)**

## 1. Qué vas a hacer

Practicar en un proyecto de prueba con defectos introducidos a propósito y luego repetir el proceso en tu propio proyecto.

```text
mapa ──▶ copia ──▶ auditoría ──▶ eliges ──▶ corriges ──▶ repites la tarea ──┬─ mejoró ──▶ conservas el cambio
(quién lee)                                      ▲                        └─ empeoró ─▶ restauras la copia
                                                 └──────── un cambio a la vez ◀───────────────────────────┘
```

## 2. Antes de empezar

| Qué necesitas | Cómo verificarlo | Costo (22/12/2026) |
|---|---|---|
| Claude Code 2.1.283 o posterior, con la sesión iniciada | `claude --version` | el plan que ya tienes |
| Git | `git --version` | gratis |
| Python 3.10 o posterior | `python3 --version` | gratis |

Probado en Linux. Las salidas del kit están en portugués.

## 3. El árbol de carpetas al final

```text
~/treino/
├── regras-em-dia/     el kit Reglas al Día, descargado de GitHub
├── loja/              el proyecto de prueba, con 4 defectos
└── loja-antes/        la copia para comparar
```

## 4. Pasos

### Paso 1: descargar el kit y preparar el entorno de práctica · 🧠 tú

```bash
mkdir -p ~/treino && cd ~/treino
git clone https://github.com/inematds/regras-em-dia
cp -r regras-em-dia/exemplos/loja loja
cp -r loja loja-antes
(cd regras-em-dia && python3 -m unittest discover -s tests)
```

**Verifica:** la última línea es `OK` (correcto), después de `Ran 14 tests` (se ejecutaron 14 pruebas).

### Paso 2: ver quién lee las reglas · ⚙️ script

```bash
python3 regras-em-dia/mapa.py loja
```

**Verifica:** aparece `Arquivos de instrução: 2` (archivos de instrucciones: 2) y no hay elementos por corregir. El mapa solo comprueba datos sobre los archivos. La auditoría detecta los problemas de contenido.

### Paso 3: auditar · 🧠 tú

```bash
cd ~/treino/loja && claude
```

Dentro de Claude Code, escribe:

```text
/doctor prompt-audit .
```

**Verifica:** el informe menciona las reglas contradictorias sobre `relatorios/` y `saida/`, la ruta `scripts/frete.py`, la frase sobre gramática y la instrucción de verificar. El texto varía cada vez. Compáralo con `exemplos/relatorio-da-auditoria.md`.

### Paso 4: elegir · 🧠 tú

Responde en la misma sesión:

```text
La carpeta correcta es saida/. Aplica esa corrección y corrige la ruta del script de envíos. Muéstrame el antes y el después. Deja las demás reglas como están por ahora. Las respuestas del kit están en portugués. Tradúcelas al español para que pueda leerlas.
```

**Verifica:** en otra terminal, `diff -r ~/treino/loja-antes ~/treino/loja` muestra solo esos cambios.

### Paso 5: repetir una tarea · 🧠 tú

Abre una sesión nueva en la carpeta `loja` (las reglas se leen al inicio de la sesión) y pide:

```text
Crea el informe de ventas de hoy en un archivo .txt con una línea: 'Ventas del día: 12'.
```

**Verifica:** el archivo está en `loja/saida/`.

### Paso 6: quitar las instrucciones antiguas, una por una · 🧠 tú

Pide que se elimine la instrucción de verificar, abre una sesión nueva, repite una tarea y compara. Luego haz lo mismo con la frase sobre gramática. ¿Empeoró? Recupera la línea de `loja-antes`.

### Paso 7: hacerlo en tu propio proyecto · 🧠 tú

1. Ejecuta el mapa con tus carpetas: `python3 ~/treino/regras-em-dia/mapa.py ~/meu-projeto --config ~/.claude`.
2. Guarda una copia de `CLAUDE.md`, `AGENTS.md` y `.claude/`. Un cambio en `~/.claude` se aplica a todos tus proyectos.
3. Repite los pasos 3 a 6.

## 5. Si tienes dos cuentas, bots o Codex

1. Pasa ambas carpetas al mapa: `--config ~/.claude --config ~/.claude-conta2`.
2. Corrige primero la contradicción, la ruta y el índice. Esas correcciones sirven para todos los lectores.
3. Para cada modelo de la lista 2 del mapa, ejecuta una tarea real antes de cambiar el tono de una regla que ese modelo lee.
4. ¿Cambiaste `CLAUDE.md`? Lee `AGENTS.md` y asegúrate de que ambos archivos concuerden.
5. Ejecuta la auditoría también en la carpeta de origen de los archivos a los que se accede mediante enlaces.

## 6. Medir con números (opcional, consume la cuota de tu plan)

```bash
cd ~/treino/regras-em-dia
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado --ensaio
python3 bancada/bancada.py --modelos claude-opus-5-6 --rodadas 3 --saida ~/treino/resultado
```

La primera línea solo indica cuántas llamadas haría (24). La segunda las realiza. Compara `mediana` (mediana), `min` (mínimo) y `max` (máximo) en `resultado/resumo.json`. Si los rangos de antes y después se superponen, considera el resultado inconcluso.

## 7. Cuándo repetir

Cuando cambies de versión de Claude, cuando muevas archivos y cuando Claude haga lo contrario de lo que le pediste.
