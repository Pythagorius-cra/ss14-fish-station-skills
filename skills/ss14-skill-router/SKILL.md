---
name: ss14-skill-router
description: "Entry map from player bug or task symptom to the right Fish Station skill. Use first when unsure which skill to open; then follow Related skills."
type: workflow
lifecycle: active
---

# Skill router (start here)

Open this file when the task is a symptom, not a system name. Then open the named skill and follow its **Related skills**. Do not invent CI jobs, APIs, or merged PRs — check `ss14-anti-hallucination` if a claim feels “too neat”.

Author style for fixes and CodeRabbit: `ss14-pythagorius-workflow`. PR/CI contract: `ss14-pr-workflow`.

### Longevity

Route by **durable problem class** (hands transfer, spent ammo lifetime, pause-safe time, CVar namespace, draft vs shipped), not by a single bug title that will be forgotten. After you open a skill, **re-verify** any named type/CVar in upstream before you edit — skills must stay usable months later when symbols move. See `ss14-anti-hallucination` → Longevity.

## Interaction and items

| Symptom | Open first | Then |
| --- | --- | --- |
| Alt+LMB gives away a virtual item / borg tool | `ss14-interaction-system` | `ss14-virtual-items`, `ss14-bugfix-patterns`, `ss14-ipc-borg-modules` |
| Cannot drop / weird hand blocker | `ss14-virtual-items` | `ss14-interaction-system`, `ss14-wielding` |
| Push should cancel cuff escape | `ss14-doafter-system` | `ss14-combat-damage`, `ss14-bugfix-patterns` |
| Verb missing / wrong Alt verb | `ss14-verbs` | `ss14-interaction-system`, `ss14-examine` |
| Storage vs hand insert confused | `ss14-storage` | `ss14-interaction-system`, `ss14-stacks` |
| Two-hand wield / offhand ghost item | `ss14-wielding` | `ss14-virtual-items` |

## Guns and combat

| Symptom | Open first | Then |
| --- | --- | --- |
| Spent casings flood the floor / can be picked up | `ss14-weapons-guns` | `ss14-bugfix-patterns`, `ss14-cvars-system`, `ss14-throwing`, `ss14-tests-authoring` |
| Execution shot does not arm casing logic | `ss14-weapons-guns` | `ss14-bugfix-patterns` |
| Projectile / artillery timing test | `ss14-projectiles` | `ss14-tests-authoring`, `ss14-pythagorius-workflow` |
| Disarm / stamina / damage interrupt | `ss14-combat-damage` | `ss14-doafter-system`, `ss14-physics-system` |
| Explosion radius / queue | `ss14-explosions` | `ss14-atmos-system` |

## IPC, borg, medical

| Symptom | Open first | Then |
| --- | --- | --- |
| IPC module cap / omnitool / exclusion group | `ss14-ipc-borg-modules` | `ss14-bugfix-patterns`, `ss14-species` |
| ERT/NukeOps auto IPC modules or sealed battery | `ss14-fish-ipc-role-modules` (**OPEN `#683`**) | `ss14-ipc-borg-modules`, `ss14-loadouts-system` |
| Borg hand item offered to player | `ss14-interaction-system` | `ss14-ipc-borg-modules` |
| Welding heals IPC / battery drain | `ss14-medical` | `ss14-ipc-borg-modules` |
| Implant / draw | `ss14-implants` | `ss14-body`, `ss14-cloning` |

## ObrNadzor / audio / cameras

| Symptom | Open first | Then |
| --- | --- | --- |
| Oversight console, blackout, green eye, TTS on announce | `ss14-obr-nadzor` | `ss14-announcements-system`, `ss14-power-apc`, `ss14-speech-tts`, `ss14-audio-system` |
| Camera monitor vs admin eye | `ss14-surveillance` | `ss14-obr-nadzor`, `ss14-pvs-system` |
| Release action left after session | `ss14-actions` | `ss14-obr-nadzor`, `ss14-virtual-items` |
| nadzor.ogg / PlayGlobal | `ss14-audio-system` | `ss14-obr-nadzor` |

## Station engineering

| Symptom | Open first | Then |
| --- | --- | --- |
| Shuttle flies through floor / grid collide | `ss14-mapping` | `ss14-physics-system`, `ss14-doors` |
| APC blackout restore wrong set | `ss14-power-apc` | `ss14-obr-nadzor` |
| Door bolts / access | `ss14-doors` | `ss14-access`, `ss14-wires` |
| Signal link vs pipe vs cable | `ss14-device-linking` | `ss14-atmos-system`, `ss14-power-apc` |
| Grid weld / atmos after merge | `ss14-atmos-system` | `ss14-mapping` |

## NPC / salvage

| Symptom | Open first | Then |
| --- | --- | --- |
| Hostile AI on **master** | `ss14-npc-system` | `ss14-salvage` |
| FishNpcBrain / Assault-Defense doctrines | `ss14-fish-npc-brain` (**OPEN `#681`**) | `ss14-npc-system`, `ss14-salvage` |
| Expedition vision too short | `ss14-salvage` | `ss14-npc-system` |

## Process

| Symptom | Open first | Then |
| --- | --- | --- |
| How to write the PR / answer CodeRabbit | `ss14-pythagorius-workflow` | `ss14-pr-workflow`, `ss14-tests-authoring` |
| WaitPost vs WaitAssertion | `ss14-tests-authoring` | `ss14-pythagorius-workflow` |
| New EntitySystem shape | `ss14-ecs-systems` | `ss14-prediction-system`, `ss14-netcode-system` |
| New CVar | `ss14-cvars-system` | `ss14-performance-guardian` if `pg.*` |
| Agent said something false | `ss14-anti-hallucination` | the skill that owns the real fact |
| Self-check scenarios | `ss14-skill-evals` | router again |

## Pack vs game-repo skills

- This repository is the **standalone agent pack**.
- Inside `makura-games/fish-station`, `.agents/skills` is source of truth; bridges (`.agent`, `.claude`, `.cursor`, `.github`) must match (`check-skill-bridges.ps1`).
- Engine-oriented skills there (`ss14-pvs`, `ss14-prediction`, `ss14-tests-poolmanager`, …) complement this pack. Prefer **this pack** for Fish forks, Pythagorius PR patterns, and ObrNadzor. Prefer **in-repo** skills for Robust/engine authoring depth when both exist.
- Open-PR drafts here (`ss14-fish-npc-brain`, `ss14-fish-ipc-role-modules`) must not be copied into game-repo bridges as shipped until those PRs merge.

## Related skills

- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
