# Скиллы для агентов Fish Station (SS14)

Это **готовые инструкции для ИИ-агента** (Cursor / Claude / и т.п.), чтобы он правил код Fish Station / Space Station 14 как человек, знакомый с форком.

Внутри папки `skills/` — **100** скиллов (по одной папке на тему: руки, гильзы, PR, CodeRabbit, атмосферу, консоль надзора и т.д.).

Тебе **не нужно** собирать игру и ставить .NET. Нужно только скопировать папку — **не** поверх мостов движка в клоне игры.

Тексты скиллов (`skills/*/SKILL.md`) — **на английском**. Русский здесь — для установки и процессных документов (этот README и часть `docs/`). Массовый перевод скиллов не делается.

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

Если работаешь **внутри** клона `makura-games/fish-station`, **не** копируй этот пакет поверх `.agents/skills` или `.cursor/skills` (и соседних мостов `.agent` / `.claude` / `.github`). Там уже лежат скиллы движка (~42). Их сверяет `check-skill-bridges.ps1` (`pwsh ./.agents/skills/check-skill-bridges.ps1` в репозитории игры). Копирование этого пакета на эти пути **заменит мосты**.

Нужен пакет рядом с игрой — положи его в пользовательский каталог или в отдельный overlay-путь, который **не** подменяет эти мосты.

Этот пакет — **второй источник правды**: геймплей и процесс Fish (пример: `ss14-pvs-system`). В репозитории игры рядом живут свои engine-скиллы (пример: `ss14-pvs`). Они дополняют друг друга; этот пакет их не заменяет.

### Шаги

1. Скачай этот репозиторий (кнопка **Code → Download ZIP**) или сделай `git clone`.
2. Открой папку **`skills`**.
3. Скопируй **все** папки из `skills` (типа `ss14-skill-router`, `ss14-pr-workflow`, …) в каталог из таблицы выше (пользовательский или отдельный проект).
4. Если агент уже был открыт — перезапусти чат / перезагрузи skills.
5. Напиши агенту: **«открой скилл ss14-onboarding»** (потом `ss14-skill-router`).

Готово.

### Проверка

Спроси агента: *«Какой скилл открыть, если нельзя передать предмет из рук?»*  
Он должен указать что-то вроде `ss14-interaction-system` / `ss14-virtual-items`.

### Важно

- Скиллы с пометкой **draft** / PR `#681`, `#683` — ещё **не** в master игры. Не считай их уже залитыми.
- Пин SHA RobustToolbox (и tip `fish-station` `master`) — в [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md).

### Лицензия

Markdown **этого пакета** — **MIT** (файл `LICENSE` в корне). Лицензии **дерева игры** другие: Sunrise `LICENSE` / CLA. Код Fish-original из игры **не** становится MIT от того, что скиллы пакета под MIT.

### С чего начать агенту

| Скилл | Зачем |
| --- | --- |
| `ss14-onboarding` | Первые 5 минут после установки |
| `ss14-skill-router` | «Что открыть по симптому» |
| `ss14-anti-hallucination` | Что агенту нельзя выдумывать |
| `ss14-pr-workflow` | Официальный PR: CI, changelog, ветка `master`, короткое описание + `:cl:` |
| `ss14-pythagorius-workflow` | **Необязательный** стиль одного автора (секции PR и ответы CodeRabbit). Не шаблон fish/sunrise. Бери его, только если автор или мейнтейнер хочет этот стиль |

### Зачем это нужно (симуляция)

Ссылка на разбор: [docs/simulation-proof/](docs/simulation-proof/README.md) и [MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md).

Это **план без кода**, рубрика набрана автором. Это **не** измеренный успех патчей и **не** успех CI. Проценты в том разборе (в том числе большой разрыв WITH/WITHOUT) — иллюстрация того прогона, не жёсткое доказательство. Оговорки методологии читай в [MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md), до того как цитировать цифры как proof.

---

## Как пользоваться

1. Только поставил пакет → `ss14-onboarding` (контекст симуляции, с оговорками: [docs/simulation-proof/](docs/simulation-proof/README.md)).
2. Есть баг → `ss14-skill-router`.
3. Открой указанный скилл → читай **MUST** / **MUST NOT**.
4. Дальше иди по ссылкам **Related skills**.
5. Перед странным «фактом» глянь `ss14-anti-hallucination`.
6. Делаешь PR в игру → сначала `ss14-pr-workflow` (официальный шаблон ≈ «Краткое описание» + player changelog `:cl:`, CI, ветка `master`). `ss14-pythagorius-workflow` — только если автор или мейнтейнер хочет этот стиль секций и ответов CodeRabbit.
7. После мержей в fish-station → `ss14-skill-changelog`. Пины (включая SHA RobustToolbox) — [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md).

### Долговечность (цель дизайна)

Пакет **новый**. Долгая полезность — **цель дизайна**, не измеренный факт: инварианты и шаги «перепроверь в upstream», а не хрупкие мелочи и не обещание «проживёт год». Перед правкой кода агент должен заново найти названный тип/CVar в master игры.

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

Ready-made **agent instructions** for Fish Station / Space Station 14 / RobustToolbox. **100** skill folders under `skills/`. No game build required — copy the folder into your agent.

**Language:** skill bodies (`skills/*/SKILL.md`) are **English**. Russian is for install and process docs (this README and parts of `docs/`). This change does not mass-translate skills.

## Install (simple)

Prefer a **user-level** skills directory, or a **separate project** that is not a `makura-games/fish-station` clone:

| Agent | Put `skills/` contents here |
| --- | --- |
| **Cursor** | `~/.cursor/skills/` **or** `.cursor/skills/` in a separate project |
| **Claude Code** | `~/.claude/skills/` **or** `.claude/skills/` in a separate project |
| Other | usually `~/.agents/skills/` **or** `.agents/skills/` in a separate project |

**Do not overwrite engine bridges inside a fish-station clone.** If you are working **inside** `makura-games/fish-station`, do **not** copy this pack over `.agents/skills` or `.cursor/skills` (or the `.agent` / `.claude` / `.github` bridges). Those paths already hold the game engine skills (~42), checked by `check-skill-bridges.ps1` (`pwsh ./.agents/skills/check-skill-bridges.ps1` in the game repo). Copying this pack there replaces the bridges.

Use a user-level directory or a dedicated overlay path that does not replace those bridges.

This pack is a **second source of truth** for gameplay and Fish process (example: `ss14-pvs-system`), alongside in-repo engine skills (example: `ss14-pvs`). Keep both; do not treat this pack as a replacement for the bridges.

1. Download ZIP or `git clone` this repo.
2. Open the **`skills`** folder.
3. Copy **all** skill folders into the user-level or separate-project path from the table.
4. Restart / reload the agent if needed.
5. Tell the agent: **open `ss14-onboarding`** (then `ss14-skill-router`).

Done. These are markdown instructions, not a binary.

Skills marked **draft** / open PRs `#681` and `#683` are **not** shipped on game `master`. The RobustToolbox SHA pin (and the fish-station `master` tip) lives in [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md).

### License

**This pack’s markdown** is **MIT** (root `LICENSE`). **Game tree** licenses differ (Sunrise `LICENSE` / CLA). Do not treat Fish-original game code as MIT because this pack is MIT.

### Start here

| Skill | Why |
| --- | --- |
| `ss14-onboarding` | First five minutes after install |
| `ss14-skill-router` | Symptom → which skill to open |
| `ss14-anti-hallucination` | Claims agents must not invent |
| `ss14-pr-workflow` | Official PR path: CI, changelog, `master`, short description + `:cl:` |
| `ss14-pythagorius-workflow` | **Optional** one-contributor PR/CodeRabbit style. Not the fish/sunrise template. Use it only when the author or maintainer wants that style |

## How to use

1. Just installed → `ss14-onboarding` (simulation context, with caveats: [docs/simulation-proof/](docs/simulation-proof/README.md)).
2. Bug or feature → `ss14-skill-router`.
3. Open that skill → follow **MUST** / **MUST NOT**.
4. Follow **Related skills**.
5. Check `ss14-anti-hallucination` before inventing “facts”.
6. Game PRs → `ss14-pr-workflow` first (official template ≈ «Краткое описание» + player changelog `:cl:`, CI, `master`). Open `ss14-pythagorius-workflow` only when the author or maintainer wants that section style and CodeRabbit replies.
7. After fish-station merges → `ss14-skill-changelog`. Pins, including the RobustToolbox SHA, are in [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md).

### Longevity (design goal)

The pack is **new**. Staying useful is a **design goal**, not a measured result: invariants plus re-verify-in-upstream steps. It is not a claim that the text has already stayed accurate for a year. Before coding, re-find any named type/CVar on game `master`.

### Why use this pack (simulation)

Write-up: [docs/simulation-proof/](docs/simulation-proof/README.md) and [MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md).

The exercise is **plan-only** (no code) and the rubric is **author-scored**. It is **not** measured patch success and **not** CI success. Figures in that write-up, including a large WITH/WITHOUT gap, illustrate that run. Read the methodology caveats in [MEGA-RESULTS.md](docs/simulation-proof/MEGA-RESULTS.md) before citing a percentage as proof.

## Catalog

Same skill names as in the Russian catalog above (workflow, hands/combat, medical, station, net/UI, rules/admin). Newer domain hubs: `ss14-botany`, `ss14-disposal`, `ss14-nutrition`, `ss14-radiation`, `ss14-forensics`, `ss14-fax`, `ss14-guidebook`, `ss14-lighting`. Power generation stays under `ss14-power-apc`. Drafts: `ss14-fish-npc-brain` (`#681`), `ss14-fish-ipc-role-modules` (`#683`).

Checked against `makura-games/fish-station` `master` and the RobustToolbox commit pinned in [`docs/UPSTREAM-PIN.md`](docs/UPSTREAM-PIN.md). Fish code lives under `_Fish`; vanilla edits use `Fish-edit` / `Fish-start`–`Fish-end`.
