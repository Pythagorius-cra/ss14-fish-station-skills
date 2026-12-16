# Скиллы для агентов Fish Station (SS14)

Это **готовые инструкции для ИИ-агента** (Cursor / Claude / и т.п.), чтобы он правил код Fish Station / Space Station 14 как человек, знакомый с форком.

Внутри папки `skills/` — **84** скиллов (по одной папке на тему: руки, гильзы, PR, CodeRabbit, консоль надзора и т.д.).

Тебе **не нужно** собирать игру и ставить .NET. Нужно только скопировать папку — **не** поверх мостов движка в клоне игры.

Тексты скиллов (`skills/*/SKILL.md`) — **на английском**. Русский здесь — для установки и процессных документов (этот README и часть `docs/`).

---

## Установка (очень просто)

### Куда копировать

Предпочтительно **пользовательский** каталог или **отдельный проект** (не клон `makura-games/fish-station`):

| Твой агент | Куда положить содержимое `skills/` |
| --- | --- |
| **Cursor** | `~/.cursor/skills/` **или** `.cursor/skills/` отдельного проекта |
| **Claude Code** | `~/.claude/skills/` **или** `.claude/skills/` отдельного проекта |
| Другой агент | обычно `~/.agents/skills/` **или** `.agents/skills/` отдельного проекта |

### Не затирай скиллы движка в fish-station

Если работаешь **внутри** клона `makura-games/fish-station`, **не** копируй этот пакет поверх `.agents/skills` или `.cursor/skills` (и соседних мостов `.agent` / `.claude` / `.github`). Там уже лежат скиллы движка. Их сверяет `check-skill-bridges.ps1`. Копирование этого пакета на эти пути **заменит мосты**.

Прямые коллизии имён с движком сняты: в пакете `ss14-fish-ecs-systems` и `ss14-fish-tests-authoring` вместо `ss14-ecs-systems` / `ss14-tests-authoring`. Мелкие дубли engine/UI/графики/физики убраны — для глубины Robust бери `.agents/skills` в репозитории игры.

### Шаги

1. Скачай этот репозиторий (кнопка **Code → Download ZIP**) или сделай `git clone`.
2. Открой папку **`skills`**.
3. Скопируй **все** папки из `skills` в каталог из таблицы выше (пользовательский или отдельный проект).
4. Если агент уже был открыт — перезапусти чат / перезагрузи skills.
5. Напиши агенту: **«открой скилл ss14-onboarding»** (потом `ss14-skill-router`).

Готово.

### Проверка

Спроси агента: *«Какой скилл открыть, если нельзя передать предмет из рук?»*  
Он должен указать что-то вроде `ss14-interaction-system` / `ss14-virtual-items`.

### Важно

- Незамерженная работа в игре — **не** «уже в master». Проверяй `gh pr view` и пути на `master`.
- Пин SHA — [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md).
- Цифры из [`docs/simulation-proof/`](docs/simulation-proof/README.md) — **plan-only** иллюстрация, не доказательство качества патчей/CI. Сначала читай оговорки в [MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md) и [HONEST-PROTOCOL.md](docs/simulation-proof/HONEST-PROTOCOL.md).
- Реальный прогон D5 и обновление доказательств: [`docs/real-ab/COMPARISON.md`](docs/real-ab/COMPARISON.md). Оба агента не удалили `ForensicsComponent`. Агент со скиллами ещё переподписал обработчик очистки на `CleansForensicsComponent`. Это одна задача, не процент «насколько умнее».

### Лицензия

Markdown **этого пакета** — **MIT** (файл `LICENSE` в корне). Лицензии **дерева игры** другие.

### С чего начать агенту

| Скилл | Зачем |
| --- | --- |
| `ss14-onboarding` | Первые 5 минут после установки |
| `ss14-skill-router` | «Что открыть по симптому» |
| `ss14-anti-hallucination` | Что агенту нельзя выдумывать |
| `ss14-pr-workflow` | PR: CI, changelog, `master`, ответы CodeRabbit |

---

## Как пользоваться

1. Только поставил пакет → `ss14-onboarding`.
2. Есть баг → `ss14-skill-router`.
3. Открой указанный скилл → читай **MUST** / **MUST NOT**.
4. Дальше иди по ссылкам **Related skills**.
5. Перед странным «фактом» глянь `ss14-anti-hallucination`.
6. Делаешь PR в игру → `ss14-pr-workflow`.
7. После мержей в fish-station → `ss14-skill-changelog`.

### Долговечность (цель дизайна)

Инварианты и шаги «перепроверь в upstream», а не хрупкие привязки к номерам PR и не обещание «проживёт год». Перед правкой кода агент должен заново найти названный тип/CVar в master игры. Архитектуру ObrNadzor не замораживать — перечитывать дерево.

---

## Каталог (кратко)

**Процесс:** `ss14-anti-hallucination`, `ss14-bugfix-patterns`, `ss14-cvars-system`, `ss14-fish-ecs-systems`, `ss14-fish-tests-authoring`, `ss14-onboarding`, `ss14-pr-workflow`, `ss14-skill-changelog`, `ss14-skill-evals`, `ss14-skill-router`

**Руки / бой / предметы:** `ss14-buckle`, `ss14-clothing`, `ss14-combat-damage`, `ss14-doafter-system`, `ss14-emp`, `ss14-examine`, `ss14-explosions`, `ss14-implants`, `ss14-interaction-system`, `ss14-paper`, `ss14-projectiles`, `ss14-stacks`, `ss14-status-effects`, `ss14-storage`, `ss14-throwing`, `ss14-verbs`, `ss14-virtual-items`, `ss14-weapons-guns`, `ss14-wielding`

**Тело / медицина / био:** `ss14-body`, `ss14-botany`, `ss14-chemistry`, `ss14-cloning`, `ss14-fluids`, `ss14-forensics`, `ss14-ipc-borg-modules`, `ss14-medical`, `ss14-nutrition`, `ss14-polymorph`, `ss14-radiation`, `ss14-species`, `ss14-temperature`, `ss14-zombies`

**Станция / UI / звук:** `ss14-access`, `ss14-actions`, `ss14-alerts`, `ss14-announcements-system`, `ss14-cargo`, `ss14-construction`, `ss14-device-linking`, `ss14-disposal`, `ss14-doors`, `ss14-fax`, `ss14-gravity`, `ss14-guidebook`, `ss14-holopad`, `ss14-jukebox`, `ss14-lathe`, `ss14-lighting`, `ss14-mapping`, `ss14-obr-nadzor`, `ss14-power-apc`, `ss14-research`, `ss14-salvage`, `ss14-shuttles`, `ss14-speech-tts`, `ss14-subfloor`, `ss14-surveillance`, `ss14-vending`, `ss14-wires`

**Роли / админ:** `ss14-achievements`, `ss14-admin`, `ss14-anomaly`, `ss14-blood-cult`, `ss14-criminal-records`, `ss14-game-rules`, `ss14-ghost-roles`, `ss14-mechs`, `ss14-mind`, `ss14-nuke`, `ss14-pai`, `ss14-performance-guardian`, `ss14-preferences`, `ss14-xenoarchaeology`

Всего папок в `skills/`: **84**.

---

# English

## Fish Station agent skills (SS14)

Ready-made **agent instructions** for Fish Station / Space Station 14 / RobustToolbox. **84** skill folders under `skills/`. No game build required — copy the folder into your agent.

## Install (simple)

| Agent | Put `skills/` contents here |
| --- | --- |
| **Cursor** | `~/.cursor/skills/` or a separate project's `.cursor/skills/` |
| **Claude Code** | `~/.claude/skills/` or a separate project's `.claude/skills/` |
| Other | usually `~/.agents/skills/` |

**Do not copy this pack over** `makura-games/fish-station` `.agents/skills` / `.cursor/skills` bridges (`check-skill-bridges.ps1`). Engine skills there stay deeper for Robust. This pack renames collision folders to `ss14-fish-ecs-systems` / `ss14-fish-tests-authoring` and dropped shallow engine/UI duplicates.

1. Download ZIP or `git clone`.
2. Copy every folder under `skills/` into the path above.
3. Tell the agent: **open `ss14-onboarding`**, then `ss14-skill-router`.

`docs/simulation-proof/` is **plan-only** and **not** proof of patch/CI quality. Read the methodology caveats before citing percentages.

The real D5 run is in [`docs/real-ab/COMPARISON.md`](docs/real-ab/COMPARISON.md): both agents kept `ForensicsComponent`; the with-skills agent also moved the clean handler onto `CleansForensicsComponent`. One task, not a percentage lift.

### Start here

| Skill | Why |
| --- | --- |
| `ss14-onboarding` | First five minutes |
| `ss14-skill-router` | Symptom → skill |
| `ss14-anti-hallucination` | Claims not to invent |
| `ss14-pr-workflow` | CI, changelog, CodeRabbit replies |

## How to use

1. Fresh install → `ss14-onboarding`.
2. Bug → `ss14-skill-router`.
3. Follow **MUST** / **MUST NOT** and Related skills.
4. Check `ss14-anti-hallucination` before inventing “facts”.
5. PRs → `ss14-pr-workflow`.
6. After fish-station merges → `ss14-skill-changelog` + [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md).

## Catalog

Same groups as the Russian catalog above. Total: **84** skills.
