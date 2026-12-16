---
name: ss14-skill-router
description: "Entry map from durable player/task problem classes to the right Fish Station skill. Use first when unsure which skill to open; then follow Related skills."
type: workflow
lifecycle: active
---

# Skill router (start here)

**Just installed?** Open `ss14-onboarding` first (copy without overwriting game bridges → router → anti-hallucination → sample bug → PR workflow). Plan-only sim numbers in `docs/simulation-proof/` are **not** proof of coding quality — read the methodology caveats before citing them.

Open this file when the task is a **symptom or problem class**, not a system name. Match the row by what fails for the player (or what the agent must author), then open the named skill and follow its **Related skills**.

Do not invent CI jobs, APIs, or merged PRs — check `ss14-anti-hallucination` if a claim feels “too neat”.

PR/CI + CodeRabbit replies: `ss14-pr-workflow`. Pack refresh after upstream merges: `ss14-skill-changelog`.

## Longevity / before coding

Route by **durable problem class** (hands transfer, spent ammo lifetime, pause-safe time, CVar namespace, draft vs shipped), not by a single bug title that will be forgotten.

After you open a skill, **re-verify upstream** before you plan or edit:

1. Confirm each mentioned type / system / CVar / test still exists on the game repo’s default branch (`master`).
2. Prefer the skill’s **Source of truth** / re-verify paths over memory or chat paraphrases.
3. Open / unmerged work is not shipped — `gh pr view` + path existence on `master`.
4. Do not invent CI workflow names; list gates from `.github/workflows` when you need current names (`ss14-pr-workflow`).

## How to read the tables

| Column | Meaning |
| --- | --- |
| Problem class | Durable failure mode or authoring need |
| Open first | Hub skill for that class |
| Then | Likely follow-ons / Related |

## Interaction and items

| Problem class | Open first | Then |
| --- | --- | --- |
| Hand / Alt transfer of a proxy or blocked hand item (virtual, unremoveable, module tool) | `ss14-interaction-system` | `ss14-virtual-items`, `ss14-bugfix-patterns`, `ss14-ipc-borg-modules` |
| Cannot drop / weird hand blocker / offhand ghost after two-hand wield | `ss14-virtual-items` | `ss14-interaction-system`, `ss14-wielding` |
| Do-after should cancel only on a *successful* combat interrupt (e.g. cuff escape) | `ss14-doafter-system` | `ss14-combat-damage`, `ss14-bugfix-patterns` |
| Verb missing / wrong Alt or context verb | `ss14-verbs` | `ss14-interaction-system`, `ss14-examine` |
| Storage insert confused with hands / module host insert | `ss14-storage` | `ss14-interaction-system`, `ss14-stacks`, `ss14-ipc-borg-modules` |
| Stack merge / split / count wrong | `ss14-stacks` | `ss14-storage`, `ss14-cargo`, `ss14-lathe` |
| Two-hand wield Can/Try / PopupEntity fail path | `ss14-wielding` | `ss14-virtual-items`, `ss14-weapons-guns` |
| Vendor eject / restock / access on a machine inventory | `ss14-vending` | `ss14-access`, `ss14-cargo`, `ss14-stacks` |

## Guns and combat

| Problem class | Open first | Then |
| --- | --- | --- |
| Spent ammo lifetime, pickup reject, pause-safe despawn, or execution miss on spent event | `ss14-weapons-guns` | `ss14-bugfix-patterns`, `ss14-cvars-system`, `ss14-throwing`, `ss14-fish-tests-authoring` |
| Projectile / hitscan timing or artillery integration test | `ss14-projectiles` | `ss14-fish-tests-authoring`, `ss14-pr-workflow` |
| Disarm / stamina / damage interrupt of a do-after | `ss14-combat-damage` | `ss14-doafter-system` |
| Explosion radius / queue | `ss14-explosions` | `ss14-power-apc` |
| Throw / eject impulse of casings or entities | `ss14-throwing` | `ss14-weapons-guns` |
| Temporary stun / drunk / status duration API | `ss14-status-effects` | `ss14-medical`, `ss14-chemistry`, `ss14-combat-damage` |

## IPC, borg, medical, body

| Problem class | Open first | Then |
| --- | --- | --- |
| IPC module cap / omnitool hand / exclusion group | `ss14-ipc-borg-modules` | `ss14-bugfix-patterns`, `ss14-species` |
| Sealed battery / ERT·NukeOps IPC role_loadouts (confirm on master or open PR — do not invent) | `ss14-ipc-borg-modules` | `ss14-preferences`, `ss14-anti-hallucination` |
| Borg / IPC hand item offered to a player | `ss14-interaction-system` | `ss14-ipc-borg-modules`, `ss14-virtual-items` |
| Welding heals IPC / battery drain | `ss14-medical` | `ss14-ipc-borg-modules` |
| Implant / draw / implant storage | `ss14-implants` | `ss14-body`, `ss14-cloning`, `ss14-storage` |
| Playable species / random-species / IPC body | `ss14-species` | `ss14-preferences`, `ss14-ipc-borg-modules` |
| Infection / zombify / cure pipeline | `ss14-zombies` | `ss14-game-rules`, `ss14-status-effects`, `ss14-mind` |
| Body temperature / heat / cold damage | `ss14-temperature` | `ss14-medical`, `ss14-clothing` |
| Botany harvest / plant produce | `ss14-botany` | `ss14-chemistry`, `ss14-nutrition` |
| Nutrition / hunger popups / satiation | `ss14-nutrition` | `ss14-chemistry`, `ss14-anti-hallucination` |
| Forensics / DNA wipe | `ss14-forensics` | `ss14-anti-hallucination` |
| Radiation VFX / immunity | `ss14-radiation` | `ss14-anti-hallucination` |

## ObrNadzor / audio / cameras / UI

| Problem class | Open first | Then |
| --- | --- | --- |
| Oversight console, blackout, observe session, announcement sound / TTS | `ss14-obr-nadzor` | `ss14-announcements-system`, `ss14-power-apc`, `ss14-speech-tts`, `ss14-surveillance` |
| Camera monitor / security cameras (re-verify whether ObrNadzor uses this) | `ss14-surveillance` | `ss14-obr-nadzor` |
| Action left on hotbar after a special session ends | `ss14-actions` | `ss14-obr-nadzor`, `ss14-virtual-items` |
| TTS on announce / radio / holopad speech | `ss14-speech-tts` | `ss14-announcements-system`, `ss14-obr-nadzor`, `ss14-holopad` |
| Fax / paper / radio TTS on fax | `ss14-fax` | `ss14-paper`, `ss14-speech-tts` |
| Guidebook / guideEntry strings | `ss14-guidebook` | `ss14-pr-workflow` |
| Point lights / lighting perf | `ss14-lighting` | `ss14-performance-guardian` |
| Disposal eject path | `ss14-disposal` | `ss14-anti-hallucination` |

## Station engineering / mapping

| Problem class | Open first | Then |
| --- | --- | --- |
| Shuttle / grid collide through empty cells but stop on dense blockers | `ss14-mapping` | `ss14-doors`, `ss14-shuttles` |
| APC blackout restore wrong powered set | `ss14-power-apc` | `ss14-obr-nadzor` |
| Door bolts / access / wire panel | `ss14-doors` | `ss14-access`, `ss14-wires` |
| Signal link vs pipe vs cable | `ss14-device-linking` | `ss14-power-apc` |
| Under-tile hide / T-ray reveal of wires or pipes | `ss14-subfloor` | `ss14-wires`, `ss14-mapping` |
| Wire panel / pulse / bolt UI | `ss14-wires` | `ss14-doors`, `ss14-device-linking`, `ss14-subfloor` |
| Xeno artifact / anomaly research side path | `ss14-xenoarchaeology` | `ss14-research`, `ss14-emp`, `ss14-temperature` |

## NPC / salvage

| Problem class | Open first | Then |
| --- | --- | --- |
| Hostile AI behavior on **master** (HTN unless CombatBrain exists on the tree) | `ss14-salvage` | `ss14-anti-hallucination` |
| Expedition vision / salvage NPC range | `ss14-salvage` | `ss14-anti-hallucination` |

## Process / prototypes / tests

| Problem class | Open first | Then |
| --- | --- | --- |
| Just installed / first five minutes | `ss14-onboarding` | router (this file), `ss14-anti-hallucination` |
| Refresh pack after fish-station merge / pin upstream SHA | `ss14-skill-changelog` | `ss14-anti-hallucination`, `ss14-cvars-system`, `ss14-pr-workflow` |
| How to write the PR / answer CodeRabbit | `ss14-pr-workflow` | `ss14-fish-tests-authoring` |
| WaitPost vs WaitAssertion / Fish integration test shape | `ss14-fish-tests-authoring` | `ss14-pr-workflow`, `ss14-skill-evals` |
| New EntitySystem member order / Can/Try/Do | `ss14-fish-ecs-systems` | `ss14-pr-workflow` |
| New CVar (`fish.*` vs `pg.*`) | `ss14-cvars-system` | `ss14-performance-guardian` if `pg.*` |
| New entity/tile YAML id, `suffix: Fish`, FTL `ent-` keys | `ss14-pr-workflow` | `ss14-anti-hallucination` |
| Agent said something false / invented CI or API | `ss14-anti-hallucination` | the skill that owns the real fact |
| Self-check which skill + which invariant phrase | `ss14-skill-evals` | router again; `ss14-anti-hallucination` |

## Pack vs game-repo skills

- This repository is the **standalone agent pack**.
- Inside `makura-games/fish-station`, `.agents/skills` is source of truth; bridges (`.agent`, `.claude`, `.cursor`, `.github`) must match (`check-skill-bridges.ps1`).
- **Do not copy this pack over those bridges.** Engine skills there (`ss14-ecs-systems`, `ss14-tests-authoring`, `ss14-pvs`, `ss14-prediction`, …) are deeper for Robust/engine authoring. This pack uses distinct names for Fish-focused supplements (`ss14-fish-ecs-systems`, `ss14-fish-tests-authoring`) and dropped shallow engine/UI duplicates that used to collide thematically.
- Prefer **this pack** for Fish gameplay/process (hands, casings, ObrNadzor, IPC, CVars). Prefer **in-repo** skills for Robust/engine depth.

## Related skills


- `ss14-onboarding` — first five minutes after install
- `ss14-skill-changelog` — refresh pack after fish-station merges
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-evals` — self-check scenarios (plan-only; not coding proof)
- `ss14-pr-workflow` — master PRs, CI names, changelog, CodeRabbit replies
- `ss14-obr-nadzor` — oversight console hub (re-verify architecture)
- `ss14-bugfix-patterns` — durable fix shapes
