# Установка в fish-station / Installing into the game repo

EN below. **Не** копируй весь `skills/` и **не** копируй `pack-dev/` в `makura-games/fish-station`.

В клоне игры уже есть скиллы движка в `.agents/skills` и мосты `.agent` / `.claude` / `.cursor` / `.github`. Их сверяет:

```powershell
pwsh ./.agents/skills/check-skill-bridges.ps1
```

## Правило

1. Оставь скиллы движка на месте (`ss14-ecs-systems`, `ss14-tests-authoring`, `ss14-pvs`, …).
2. Скопируй только нужные **геймплейные** папки из этого репозитория `skills/`.
3. Имена не должны затирать движок: этот пакет уже использует `ss14-fish-ecs-systems` и `ss14-fish-tests-authoring`. Путь движка остаётся `.agents/skills/ss14-ecs-systems`.
4. Снова запусти `check-skill-bridges.ps1`, чтобы мосты совпали.
5. Не ставь `pack-dev/ss14-skill-evals`, `cases.json`, `ss14-onboarding`, `ss14-skill-changelog` в агент игры.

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

После реального копирования — `check-skill-bridges.ps1`.

---

## English

Do **not** copy the whole `skills/` tree or any `pack-dev/` folder into `makura-games/fish-station`. Keep engine skills. Add only the gameplay domains you need, under names that do not overwrite `.agents/skills/ss14-ecs-systems`. Then run `pwsh ./.agents/skills/check-skill-bridges.ps1`.

A user-level agent outside the game clone may take all 81 production skills. A fish-station agent should not load pack-maintenance skills (`ss14-onboarding`, `ss14-skill-changelog`, `ss14-skill-evals` / `cases.json`).
