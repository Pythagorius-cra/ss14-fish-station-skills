# SS14 Fish Station Agent Skills

> **RU:** Набор скиллов для ИИ-агентов по Fish Station / SS14 / RobustToolbox.  
> **EN:** Agent skill pack for Fish Station / SS14 / RobustToolbox.

### Описание репозитория на GitHub (About) / GitHub About blurb

Поле **Description** в настройках репы сейчас выглядит как `ss14-fish-station-skills all system`. Агент **не может** его поменять (нет прав на Settings). Вставь вручную:

**Settings → General → Description** (до 350 символов), один из вариантов:

```
Fish Station / SS14 agent skills. Copy skills/ into .cursor/skills, .claude/skills, or .agents/skills. Start with ss14-skill-router.
```

```
Скиллы для агентов по Fish Station / SS14. Скопируй skills/ в .cursor/skills, .claude/skills или .agents/skills. Начни с ss14-skill-router.
```

Topics (по желанию): `ss14`, `space-station-14`, `fish-station`, `agent-skills`, `cursor`

---

## 1. Установка / Installation

Скопируй папку `skills/` в каталог скиллов агента. Готово.

| Агент / Agent | Куда копировать / Destination |
| --- | --- |
| Cursor | `.cursor/skills/` |
| Claude Code | `.claude/skills/` |
| Agents (общий) | `.agents/skills/` |

### RU — по шагам

1. Скачай или клонируй этот репозиторий.
2. Открой папку `skills/` внутри него (там ~90 папок вида `ss14-…/SKILL.md`).
3. Скопируй **всю** папку `skills/` (или её содержимое) в каталог скиллов своего агента — см. таблицу выше.
4. Перезапусти агента / обнови skills, если инструмент так требует.
5. На первой задаче скажи агенту открыть **`ss14-skill-router`** (или положи этот скилл в always-on, если умеешь).

**Не нужно:** компилировать, ставить NuGet, запускать игру. Это текстовые инструкции для агента, не бинарник.

**Если правишь сам `makura-games/fish-station`:** там уже есть свои `.agents/skills` и мосты (`.agent`, `.claude`, `.cursor`, `.github`). Их сверяют скриптом `pwsh ./.agents/skills/check-skill-bridges.ps1`. Этот репозиторий — **отдельный пакет**; он не заменяет мосты внутри игры автоматически. Скопируй нужные скиллы вручную или синхронизируй сам.

### EN — step by step

1. Clone or download this repository.
2. Open the `skills/` folder (~90 folders named `ss14-…/SKILL.md`).
3. Copy the whole `skills/` tree (or its contents) into your agent’s skills directory — see the table above.
4. Restart / reload the agent if your tool requires it.
5. On the first task, tell the agent to open **`ss14-skill-router`** (or pin that skill as always-on).

**No build step.** These are markdown instructions for the agent, not a game binary.

**If you work inside `makura-games/fish-station`:** that repo already has `.agents/skills` plus bridge trees. Keep bridges in sync with `check-skill-bridges.ps1`. This repository is a **standalone pack** — copy skills in manually; it does not auto-replace in-game bridges.

---

## 2. Как пользоваться / How to use

### RU

1. Есть баг или фича → открой **`ss14-skill-router`** (таблица «симптом → скилл»).
2. Открой указанный скилл → читай **MUST / MUST NOT** → иди по **Related skills**.
3. Перед смелым утверждением сверься с **`ss14-anti-hallucination`** (что агентам запрещено выдумывать).
4. Пишешь PR / отвечаешь CodeRabbit → **`ss14-pythagorius-workflow`** + **`ss14-pr-workflow`**.
5. Скиллы с пометкой **draft** / open PR (`#681`, `#683`) — **ещё не в master**. Не описывай их как уже залитые.

### EN

1. Have a bug or feature → open **`ss14-skill-router`** (symptom → skill table).
2. Open that skill → follow **MUST / MUST NOT** → follow **Related skills**.
3. Before asserting a “neat” fact → check **`ss14-anti-hallucination`**.
4. Opening a PR / answering CodeRabbit → **`ss14-pythagorius-workflow`** + **`ss14-pr-workflow`**.
5. Skills marked **draft** / open PR (`#681`, `#683`) are **not on master**. Do not document them as shipped.

---

## 3. Что это и насколько нормальные скиллы / Quality

### RU

**Да, для агента по Fish это нормальный, рабочий пакет** — лучше типичных «общих SS14 заметок»: факты сверены с `makura-games/fish-station` `master`, есть твои PR (`#687`, `#686`, `#654`, `#694`, `#627`, …), ответы CodeRabbit, перекрёстные ссылки и антигаллюцинации.

Ограничения (честно):

- Не покрывает всё дерево игры (botany, disposal, многие антаги — только упоминания).
- Open PR лежат как **draft**, пока не вольются.
- Внутри репозитория игры могут быть более глубокие engine-скиллы (`ss14-pvs`, `ss14-prediction`, …) — для Robust бери их; для Fish-форка и PR-стиля — этот пакет.
- Скиллы устаревают, если master ушёл вперёд — перепроверяй пути в upstream.

### EN

**Yes — this is a solid, usable pack for Fish agents**, stronger than generic SS14 notes: checked against `makura-games/fish-station` `master`, includes real Pythagorius PR patterns and CodeRabbit replies, cross-links, and an anti-hallucination list.

Limits:

- Not every game folder has its own skill (botany, disposal, many antags are only mentioned).
- Open PRs are **draft** until merged.
- The game repo may have deeper engine skills — prefer those for Robust; prefer this pack for Fish fork + PR style.
- Skills can drift when master moves — re-check paths upstream.

**Source check:** RobustToolbox pin from fish-station `.gitmodules` (`36905986f6809420dbc78168fc494f91723d356b`). Fork context often referenced: `Pythagorius-cra/fish-station-mane`. Fish code lives under `_Fish`; vanilla edits use `Fish-edit` / `Fish-start`–`Fish-end`. New entity ids: `Fish…` + `suffix: Fish`.

---

## 4. С чего начать агенту / Agent start here

| Скилл / Skill | RU | EN |
| --- | --- | --- |
| `ss14-skill-router` | Симптом → какой файл открыть | Symptom → which file to open |
| `ss14-anti-hallucination` | Что нельзя выдумывать | Claims agents must not invent |
| `ss14-skill-evals` | 11 сценариев самопроверки | 11 self-check scenarios |
| `ss14-pythagorius-workflow` | Стиль PR и ответы CodeRabbit | PR style + CodeRabbit replies |

**Draft (не в master / not shipped):**

| Скилл / Skill | PR |
| --- | --- |
| `ss14-fish-npc-brain` | `#681` FishNpcBrain |
| `ss14-fish-ipc-role-modules` | `#683` IPC role grants / sealed battery |

---

## 5. Каталог скиллов / Skill catalog

### Workflow & process

| Skill | About |
| --- | --- |
| `ss14-pythagorius-workflow` | PR body, one `Can*` gate, CodeRabbit agree/decline |
| `ss14-pr-workflow` | `master`, changelog, CI names, auto-draft label |
| `ss14-ecs-systems` | EntitySystem order, EntityQuery, `_Fish` partials |
| `ss14-bugfix-patterns` | Merged `#687` / `#686` / `#654` / `#694` |
| `ss14-tests-authoring` | `WaitPost` / `WaitAssertion` |
| `ss14-yaml-prototypes` | Prototypes, Fish ids, graphs |
| `ss14-localization` | `en-US` + `ru-RU`, `.suffix = Fish` |
| `ss14-prediction-system` | Timing, obsolete popups |
| `ss14-cvars-system` | `FishCVars` (`fish.*`) + `FishCCVars` (`pg.*`) |
| `ss14-databases-migrations` | Sqlite/Postgres, achievements table |

### Hands, combat, items

`ss14-interaction-system` · `ss14-virtual-items` · `ss14-doafter-system` · `ss14-verbs` · `ss14-examine` · `ss14-weapons-guns` · `ss14-combat-damage` · `ss14-projectiles` · `ss14-wielding` · `ss14-throwing` · `ss14-explosions` · `ss14-emp` · `ss14-status-effects` · `ss14-buckle` · `ss14-stacks` · `ss14-storage` · `ss14-clothing` · `ss14-implants` · `ss14-paper`

### Body, medical, chemistry

`ss14-medical` · `ss14-body` · `ss14-chemistry` · `ss14-fluids` · `ss14-temperature` · `ss14-species` · `ss14-ipc-borg-modules` · `ss14-cloning` · `ss14-polymorph` · `ss14-zombies`

### Station

`ss14-atmos-system` · `ss14-power-apc` · `ss14-shuttles` · `ss14-construction` · `ss14-research` · `ss14-lathe` · `ss14-cargo` · `ss14-vending` · `ss14-access` · `ss14-doors` · `ss14-device-linking` · `ss14-wires` · `ss14-mapping` · `ss14-subfloor` · `ss14-salvage` · `ss14-npc-system` · `ss14-fish-npc-brain` *(draft)*

### Network, UI, audio

`ss14-netcode-system` · `ss14-pvs-system` · `ss14-physics-system` · `ss14-audio-system` · `ss14-graphics-system` · `ss14-ui-hud` · `ss14-alerts` · `ss14-obr-nadzor` · `ss14-actions` · `ss14-announcements-system` · `ss14-speech-tts` · `ss14-jukebox` · `ss14-holopad` · `ss14-surveillance` · `ss14-gravity`

### Rules, jobs, admin

`ss14-mind` · `ss14-game-rules` · `ss14-ghost-roles` · `ss14-loadouts-system` · `ss14-fish-ipc-role-modules` *(draft)* · `ss14-preferences` · `ss14-criminal-records` · `ss14-achievements` · `ss14-admin` · `ss14-performance-guardian` · `ss14-mechs` · `ss14-pai` · `ss14-nuke` · `ss14-blood-cult` · `ss14-xenoarchaeology` · `ss14-anomaly`

### Не отдельный скилл / Not a separate skill

Botany, disposal, lighting, fax, guidebook, radiation, nutrition, forensics, ninja, thief, revolutionary, changeling, station events — только упоминания рядом. SMES / solar / singularity / PA → `ss14-power-apc`. Pipes → `ss14-atmos-system` + `ss14-device-linking`.

---

## 6. Структура одного скилла / Skill file shape

Каждый `skills/<name>/SKILL.md` обычно содержит:

1. Frontmatter (`name`, `description`, иногда `lifecycle: draft`)
2. Цель / intro
3. Source of truth (пути в коде)
4. MUST / MUST NOT
5. **Related skills** (куда идти дальше)
6. Antipatterns

Открытые PR помечаются явно и не считаются shipped.
