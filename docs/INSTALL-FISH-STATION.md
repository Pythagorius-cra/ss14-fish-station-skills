# Установка в fish-station / Installing into the game repo

EN below. **Не** копируй весь `skills/` и **не** копируй `pack-dev/` в `makura-games/fish-station`.

В клоне игры уже есть скиллы движка в `.agents/skills`. Совместимые деревья: `.agent/skills`, `.claude/skills`, `.cursor/skills`, `.github/skills`.

`pwsh ./.agents/skills/check-skill-bridges.ps1` **только проверяет**, что мосты уже есть и совпадают с источником. Скрипт **не создаёт** bridge-файлы.

## Правило

1. Оставь скиллы движка на месте (`ss14-ecs-systems`, `ss14-tests-authoring`, `ss14-pvs`, …).
2. Скопируй только нужные **геймплейные** папки из этого репозитория `skills/` в `.agents/skills/<skill-name>/`.
3. Имена не должны затирать движок: этот пакет уже использует `ss14-fish-ecs-systems` и `ss14-fish-tests-authoring`. Путь движка остаётся `.agents/skills/ss14-ecs-systems`.
4. Для каждого нового скилла создай мосты по `.agents/skills/AUTHORING_POLICY.md`:
   - `.agent/skills/<skill-name>/SKILL.md`
   - `.claude/skills/<skill-name>/SKILL.md`
   - `.cursor/skills/<skill-name>/SKILL.md`
   - `.github/skills/<skill-name>/SKILL.md`
5. Только после этого запусти `pwsh ./.agents/skills/check-skill-bridges.ps1`.
6. Не ставь `pack-dev/ss14-skill-evals`, `cases.json`, `ss14-onboarding`, `ss14-skill-changelog` в агент игры.

Пользовательский агент вне клона игры может взять все 81 папку из `skills/`. В общий репозиторий игры 81 + ~43 скилла движка — лишняя постоянная нагрузка на метаданные.

## Наборы доменов

| Набор | Папки |
| --- | --- |
| process | `ss14-skill-router`, `ss14-anti-hallucination`, `ss14-pr-workflow`, `ss14-fish-ecs-systems`, `ss14-fish-tests-authoring`, `ss14-cvars-system`, `ss14-bugfix-patterns` |
| hands | buckle, clothing, combat-damage, doafter-system, emp, examine, explosions, implants, interaction-system, paper, projectiles, stacks, status-effects, storage, throwing, verbs, virtual-items, weapons-guns, wielding |
| medical | body, botany, chemistry, cloning, fluids, forensics, ipc-borg-modules, medical, nutrition, polymorph, radiation, species, temperature, zombies |
| station | access, actions, alerts, announcements-system, cargo, construction, device-linking, disposal, doors, fax, gravity, guidebook, holopad, jukebox, lathe, lighting, mapping, obr-nadzor, power-apc, research, salvage, shuttles, speech-tts, subfloor, surveillance, vending, wires |
| roles | achievements, admin, anomaly, blood-cult, criminal-records, game-rules, ghost-roles, mechs, mind, nuke, pai, performance-guardian, preferences, xenoarchaeology |

```bash
python3 scripts/copy-install-set.py --set fish-station --domains process,hands --dest /path/to/fish-station/.agents/skills --dry-run
```

После реального копирования в `fish-station/.agents/skills` генератор мостов запускается сам, если рядом уже есть `.agent/skills`, `.claude/skills`, `.cursor/skills` и `.github/skills`. Если копировал вручную, создай мосты по `AUTHORING_POLICY.md` или так:

```bash
python3 scripts/write-skill-bridges.py \
  --game-repo /path/to/fish-station \
  --skill ss14-interaction-system \
  --skill ss14-virtual-items

# из корня fish-station, только после создания мостов:
pwsh ./.agents/skills/check-skill-bridges.ps1
```

Генератор пишет только bridge-`SKILL.md` в четыре compatibility-дерева. Канонический текст остаётся в `.agents/skills`. `check-skill-bridges.ps1` эти файлы не создаёт.

---

## English

Do **not** copy the whole `skills/` tree or any `pack-dev/` folder into `makura-games/fish-station`. Keep engine skills. Add only the gameplay domains you need, under names that do not overwrite `.agents/skills/ss14-ecs-systems`.

`check-skill-bridges.ps1` **only verifies** that `.agent/skills`, `.claude/skills`, `.cursor/skills`, and `.github/skills` already match `.agents/skills`. It does **not** create those files. After copying a skill into `.agents/skills`, write the four bridge `SKILL.md` files required by `.agents/skills/AUTHORING_POLICY.md`. `scripts/copy-install-set.py` writes those bridges when `--dest` is a fish-station `.agents/skills` tree that already has the four compatibility directories; otherwise run `scripts/write-skill-bridges.py`. Then run `pwsh ./.agents/skills/check-skill-bridges.ps1`.

A user-level agent outside the game clone may take all 81 production skills. A fish-station agent should not load pack-maintenance skills (`ss14-onboarding`, `ss14-skill-changelog`, `ss14-skill-evals` / `cases.json`).
