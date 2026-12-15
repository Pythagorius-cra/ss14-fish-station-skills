# Скиллы для агентов Fish Station (SS14)

Это **готовые инструкции для ИИ-агента** (Cursor / Claude / и т.п.), чтобы он правил код Fish Station / Space Station 14 как человек, знакомый с форком.

Внутри папки `skills/` — около 90 файлов. Каждый файл про одну тему: руки, гильзы, PR, CodeRabbit, атмосферу, консоль надзора и т.д.

Тебе **не нужно** собирать игру и ставить .NET. Нужно только скопировать папку.

---

## Установка (очень просто)

### Куда копировать

| Твой агент | Куда положить содержимое `skills/` |
| --- | --- |
| **Cursor** | в проект: `.cursor/skills/` |
| **Claude Code** | в проект: `.claude/skills/` |
| Другой агент | обычно `.agents/skills/` |

### Шаги

1. Скачай этот репозиторий (кнопка **Code → Download ZIP**) или сделай `git clone`.
2. Открой папку **`skills`**.
3. Скопируй **все** папки из `skills` (типа `ss14-skill-router`, `ss14-pr-workflow`, …) в каталог из таблицы выше.
4. Если агент уже был открыт — перезапусти чат / перезагрузи skills.
5. Напиши агенту: **«открой скилл ss14-onboarding»** (потом `ss14-skill-router`).

Готово.

### Проверка

Спроси агента: *«Какой скилл открыть, если нельзя передать предмет из рук?»*  
Он должен указать что-то вроде `ss14-interaction-system` / `ss14-virtual-items`.

### Важно

- Это **не** замена скиллов внутри репозитория игры `makura-games/fish-station`. Там свои `.agents/skills`. Этот репозиторий — отдельный пакет: копируешь руками.
- Скиллы с пометкой **draft** / PR `#681`, `#683` — ещё **не** в master игры. Не считай их уже залитыми.

### С чего начать агенту

| Скилл | Зачем |
| --- | --- |
| `ss14-onboarding` | Первые 5 минут после установки |
| `ss14-skill-router` | «Что открыть по симптому» |
| `ss14-anti-hallucination` | Что агенту нельзя выдумывать |
| `ss14-pythagorius-workflow` | Как писать PR и отвечать CodeRabbit |
| `ss14-pr-workflow` | CI, changelog, ветка `master` |

### Зачем это нужно (симуляция)

Два одинаковых агента (со скиллами / без) на одних задачах, **без кода**. R1/R2: **~91%** vs **~41%** (**+50 п.п.**). После expand mega (33 кейса): **100%** vs **34.8%** (**+65.2 п.п.**). Графики: [docs/simulation-proof/MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md).

---

## Как пользоваться

1. Только поставил пакет → `ss14-onboarding` (зачем: [docs/simulation-proof/](docs/simulation-proof/README.md)).
2. Есть баг → `ss14-skill-router`.
3. Открой указанный скилл → читай **MUST** / **MUST NOT**.
4. Дальше иди по ссылкам **Related skills**.
5. Перед странным «фактом» глянь `ss14-anti-hallucination`.
6. Делаешь PR → `ss14-pythagorius-workflow` + `ss14-pr-workflow`.
7. После мержей в fish-station → `ss14-skill-changelog` (+ `docs/UPSTREAM-PIN.md`).

### Долговечность

Скиллы пишутся так, чтобы оставались полезными **и через год**: инварианты и «как перепроверить в upstream», а не хрупкие мелочи. Перед правкой кода агент должен заново найти названный тип/CVar в master игры.

---

## Каталог (кратко)

**Процесс:** `ss14-onboarding`, `ss14-skill-changelog`, `ss14-pythagorius-workflow`, `ss14-pr-workflow`, `ss14-ecs-systems`, `ss14-bugfix-patterns`, `ss14-tests-authoring`, `ss14-yaml-prototypes`, `ss14-localization`, `ss14-prediction-system`, `ss14-cvars-system`, `ss14-databases-migrations`, `ss14-skill-evals`

**Руки / бой / предметы:** `ss14-interaction-system`, `ss14-virtual-items`, `ss14-doafter-system`, `ss14-verbs`, `ss14-examine`, `ss14-weapons-guns`, `ss14-combat-damage`, `ss14-projectiles`, `ss14-wielding`, `ss14-throwing`, `ss14-explosions`, `ss14-emp`, `ss14-status-effects`, `ss14-buckle`, `ss14-stacks`, `ss14-storage`, `ss14-clothing`, `ss14-implants`, `ss14-paper`

**Тело / медицина:** `ss14-medical`, `ss14-body`, `ss14-chemistry`, `ss14-fluids`, `ss14-temperature`, `ss14-species`, `ss14-ipc-borg-modules`, `ss14-cloning`, `ss14-polymorph`, `ss14-zombies`, `ss14-nutrition`, `ss14-forensics`

**Станция:** `ss14-atmos-system`, `ss14-power-apc` (APC + SMES/solar/AME/PA/singularity), `ss14-shuttles`, `ss14-construction`, `ss14-research`, `ss14-lathe`, `ss14-cargo`, `ss14-vending`, `ss14-access`, `ss14-doors`, `ss14-device-linking`, `ss14-wires`, `ss14-mapping`, `ss14-subfloor`, `ss14-salvage`, `ss14-npc-system`, `ss14-fish-npc-brain` *(draft)*, `ss14-botany`, `ss14-disposal`, `ss14-lighting`, `ss14-radiation`

**Сеть / UI / звук:** `ss14-netcode-system`, `ss14-pvs-system`, `ss14-physics-system`, `ss14-audio-system`, `ss14-graphics-system`, `ss14-ui-hud`, `ss14-alerts`, `ss14-obr-nadzor`, `ss14-actions`, `ss14-announcements-system`, `ss14-speech-tts`, `ss14-jukebox`, `ss14-holopad`, `ss14-surveillance`, `ss14-gravity`, `ss14-fax`, `ss14-guidebook`

**Роли / админ:** `ss14-mind`, `ss14-game-rules`, `ss14-ghost-roles`, `ss14-loadouts-system`, `ss14-fish-ipc-role-modules` *(draft)*, `ss14-preferences`, `ss14-criminal-records`, `ss14-achievements`, `ss14-admin`, `ss14-performance-guardian`, `ss14-mechs`, `ss14-pai`, `ss14-nuke`, `ss14-blood-cult`, `ss14-xenoarchaeology`, `ss14-anomaly`

Отдельно без скилла: часть антагов и узких подсистем. Трубы — в `ss14-atmos-system` и `ss14-device-linking`. Генерация энергии (SMES/solar/сингулярность/PA) — секция в `ss14-power-apc`, не отдельный хаб.

---

# English

## Fish Station agent skills (SS14)

Ready-made **agent instructions** for Fish Station / Space Station 14 / RobustToolbox. About **90** skill folders under `skills/`. No game build required — copy the folder into your agent.

## Install (simple)

| Agent | Put `skills/` contents here |
| --- | --- |
| **Cursor** | `.cursor/skills/` |
| **Claude Code** | `.claude/skills/` |
| Other | usually `.agents/skills/` |

1. Download ZIP or `git clone` this repo.
2. Open the **`skills`** folder.
3. Copy **all** skill folders into the path from the table.
4. Restart / reload the agent if needed.
5. Tell the agent: **open `ss14-onboarding`** (then `ss14-skill-router`).

Done. These are markdown instructions, not a binary.

This pack does **not** auto-replace skills inside `makura-games/fish-station` (that repo has its own `.agents/skills` bridges). Copy manually. Skills marked **draft** / open PRs `#681` and `#683` are **not** shipped on game `master`.

### Start here

| Skill | Why |
| --- | --- |
| `ss14-onboarding` | First five minutes after install |
| `ss14-skill-router` | Symptom → which skill to open |
| `ss14-anti-hallucination` | Claims agents must not invent |
| `ss14-pythagorius-workflow` | PR style + CodeRabbit replies |
| `ss14-pr-workflow` | CI, changelog, `master` branch |

## How to use

1. Just installed → `ss14-onboarding` (why: [docs/simulation-proof/](docs/simulation-proof/README.md)).
2. Bug or feature → `ss14-skill-router`.
3. Open that skill → follow **MUST** / **MUST NOT**.
4. Follow **Related skills**.
5. Check `ss14-anti-hallucination` before inventing “facts”.
6. PRs → `ss14-pythagorius-workflow` + `ss14-pr-workflow`.
7. After fish-station merges → `ss14-skill-changelog` (+ `docs/UPSTREAM-PIN.md`).

### Longevity

Skills aim to stay useful **a year later**: invariants and re-verify-in-upstream recipes, not brittle trivia. Before coding, re-find any named type/CVar on game `master`.

### Why use this pack (simulation)

Two identical agents (with skills / without), plan-only. R1/R2: **~91%** vs **~41%** (**+50 pp**). After expand mega (33 cases): **100%** vs **34.8%** (**+65.2 pp**). Charts: [docs/simulation-proof/MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md).

## Catalog

Same skill names as in the Russian catalog above (workflow, hands/combat, medical, station, net/UI, rules/admin). Newer domain hubs: `ss14-botany`, `ss14-disposal`, `ss14-nutrition`, `ss14-radiation`, `ss14-forensics`, `ss14-fax`, `ss14-guidebook`, `ss14-lighting`. Power generation stays under `ss14-power-apc`. Drafts: `ss14-fish-npc-brain` (`#681`), `ss14-fish-ipc-role-modules` (`#683`).

Checked against `makura-games/fish-station` `master` and the RobustToolbox commit pinned there. Fish code lives under `_Fish`; vanilla edits use `Fish-edit` / `Fish-start`–`Fish-end`.
