---
name: ss14-skill-router
description: "Entry map from durable player/task problem classes to the right Fish Station skill. Use first when unsure which skill to open; then follow Related skills."
type: workflow
lifecycle: active
---

# Skill router (start here)

**Just installed?** Open `ss14-onboarding` first (five-minute path: copy without overwriting game bridges → router → anti-hallucination → sample bug → official PR template; Pythagorius author style is optional). Why the pack helps, with methodology caveats: `docs/simulation-proof/MEGA-RESULTS.md`.

Open this file when the task is a **symptom or problem class**, not a system name. Match the row by what fails for the player (or what the agent must author), then open the named skill and follow its **Related skills**.

Do not invent CI jobs, APIs, or merged PRs — check `ss14-anti-hallucination` if a claim feels “too neat”.

`ss14-pythagorius-workflow` is an **optional** author PR/CodeRabbit style, not the official fish/sunrise template. Official CI, changelog, and `master`: `ss14-pr-workflow`. Pack refresh after upstream merges: `ss14-skill-changelog`.

## Longevity / before coding

Route by **durable problem class** (hands transfer, spent ammo lifetime, pause-safe time, CVar namespace, draft vs shipped), not by a single bug title that will be forgotten. Skills must still route correctly a year from now. See `ss14-anti-hallucination` → Longevity.

After you open a skill, **re-verify upstream** before you plan or edit:

1. Confirm each mentioned type / system / CVar / test still exists on the game repo’s default branch (`master`).
2. Prefer the skill’s **Source of truth** / re-verify paths over memory or chat paraphrases.
3. If a draft skill cites an open PR (`#681`, `#683`, …), re-check that the PR is still open and unmerged before treating its *draft-only* pieces as “not on master” — and do not conflate adjacent master features with that draft (see `#683` row below).
4. Do not invent CI workflow names; list gates from `.github/workflows` when you need current names (`ss14-pr-workflow`).

## How to read the tables

| Column | Meaning |
| --- | --- |
| Problem class | Durable failure mode or authoring need (reuse after refactors) |
| Open first | Hub skill for that class |
| Then | Likely follow-ons / Related |

Example bug titles in chat are fine as *search hints*; the row you open should be the stable class.

## Interaction and items

| Problem class | Open first | Then |
| --- | --- | --- |
| Hand / Alt transfer of a proxy or blocked hand item (virtual, unremoveable, module tool) | `ss14-interaction-system` | `ss14-virtual-items`, `ss14-bugfix-patterns`, `ss14-ipc-borg-modules` |
| Cannot drop / weird hand blocker / offhand ghost after two-hand wield | `ss14-virtual-items` | `ss14-interaction-system`, `ss14-wielding` |
| Do-after should cancel only on a *successful* combat interrupt (e.g. cuff escape) | `ss14-doafter-system` | `ss14-combat-damage`, `ss14-bugfix-patterns` |
| Verb missing / wrong Alt or context verb | `ss14-verbs` | `ss14-interaction-system`, `ss14-examine`, `ss14-ui-hud` |
| Storage insert confused with hands / module host insert | `ss14-storage` | `ss14-interaction-system`, `ss14-stacks`, `ss14-ipc-borg-modules` |
| Stack merge / split / count wrong | `ss14-stacks` | `ss14-storage`, `ss14-cargo`, `ss14-lathe` |
| Two-hand wield Can/Try / PopupEntity fail path | `ss14-wielding` | `ss14-virtual-items`, `ss14-weapons-guns` |
| Vendor eject / restock / access on a machine inventory | `ss14-vending` | `ss14-access`, `ss14-cargo`, `ss14-stacks` |

## Guns and combat

| Problem class | Open first | Then |
| --- | --- | --- |
| Spent ammo lifetime, pickup reject, pause-safe despawn, or execution miss on spent event | `ss14-weapons-guns` | `ss14-bugfix-patterns`, `ss14-cvars-system`, `ss14-throwing`, `ss14-tests-authoring` |
| Projectile / hitscan timing or artillery integration test | `ss14-projectiles` | `ss14-tests-authoring`, `ss14-pythagorius-workflow` |
| Disarm / stamina / damage interrupt of a do-after | `ss14-combat-damage` | `ss14-doafter-system`, `ss14-physics-system` |
| Explosion radius / queue | `ss14-explosions` | `ss14-atmos-system` |
| Throw / eject impulse of casings or entities | `ss14-throwing` | `ss14-weapons-guns`, `ss14-physics-system` |
| Temporary stun / drunk / status duration API (legacy vs StatusEffectNew) | `ss14-status-effects` | `ss14-medical`, `ss14-chemistry`, `ss14-combat-damage` |

## IPC, borg, medical, body

| Problem class | Open first | Then |
| --- | --- | --- |
| IPC module cap / omnitool hand / exclusion group | `ss14-ipc-borg-modules` | `ss14-bugfix-patterns`, `ss14-species` |
| Sealed battery / ERT·NukeOps IPC **role_loadout** prototypes (**OPEN `#683`**; EmpScreen **module** / basic job HUD grants may already exist on master — that is not this draft) | `ss14-fish-ipc-role-modules` | `ss14-ipc-borg-modules`, `ss14-loadouts-system` |
| Borg / IPC hand item offered to a player | `ss14-interaction-system` | `ss14-ipc-borg-modules`, `ss14-virtual-items` |
| Welding heals IPC / battery drain | `ss14-medical` | `ss14-ipc-borg-modules` |
| Implant / draw / implant storage | `ss14-implants` | `ss14-body`, `ss14-cloning`, `ss14-storage` |
| Playable species / random-species / IPC body vs humanoid lungs | `ss14-species` | `ss14-preferences`, `ss14-loadouts-system`, `ss14-ipc-borg-modules` |
| Infection / zombify / cure pipeline | `ss14-zombies` | `ss14-game-rules`, `ss14-status-effects`, `ss14-mind` |
| Body temperature / heat / cold damage | `ss14-temperature` | `ss14-atmos-system`, `ss14-medical`, `ss14-clothing` |
| Eating / drinking / hunger / thirst meters | `ss14-nutrition` | `ss14-chemistry`, `ss14-body`, `ss14-alerts` |
| Hydroponics tray / harvest / plant mutation | `ss14-botany` | `ss14-chemistry`, `ss14-atmos-system` |
| DNA / fingerprints / fibers / forensic scan or clean | `ss14-forensics` | `ss14-doafter-system`, `ss14-criminal-records`, `ss14-paper` |
| Irradiation / geiger / rad immunity / rad collectors | `ss14-radiation` | `ss14-power-apc`, `ss14-medical`, `ss14-chemistry` |

## ObrNadzor / audio / cameras / UI

| Problem class | Open first | Then |
| --- | --- | --- |
| Oversight console, blackout, green eye, announce sound without TTS | `ss14-obr-nadzor` | `ss14-announcements-system`, `ss14-power-apc`, `ss14-speech-tts`, `ss14-audio-system` |
| Camera monitor vs admin/oversight eye (not nadzor takeover) | `ss14-surveillance` | `ss14-obr-nadzor`, `ss14-pvs-system` |
| Action left on hotbar after a special session ends | `ss14-actions` | `ss14-obr-nadzor`, `ss14-virtual-items` |
| Global/station sound (e.g. nadzor.ogg / PlayGlobal) | `ss14-audio-system` | `ss14-obr-nadzor` |
| TTS on announce / radio / holopad speech | `ss14-speech-tts` | `ss14-announcements-system`, `ss14-obr-nadzor`, `ss14-audio-system` |
| Player HUD / BUI / CRT chrome vs world bloom | `ss14-ui-hud` | `ss14-netcode-system`, `ss14-graphics-system`, `ss14-verbs` |

## Station engineering / mapping

| Problem class | Open first | Then |
| --- | --- | --- |
| Shuttle / grid collide through empty cells but stop on dense blockers | `ss14-mapping` | `ss14-physics-system`, `ss14-doors` |
| APC blackout restore wrong powered set | `ss14-power-apc` | `ss14-obr-nadzor` |
| Door bolts / access / wire panel | `ss14-doors` | `ss14-access`, `ss14-wires` |
| Signal link vs pipe vs cable | `ss14-device-linking` | `ss14-atmos-system`, `ss14-power-apc` |
| Grid weld / atmos after merge | `ss14-atmos-system` | `ss14-mapping` |
| Under-tile hide / T-ray reveal of wires or pipes | `ss14-subfloor` | `ss14-wires`, `ss14-atmos-system`, `ss14-mapping` |
| Wire panel / pulse / bolt UI | `ss14-wires` | `ss14-doors`, `ss14-device-linking`, `ss14-subfloor` |
| Xeno artifact / anomaly research side path | `ss14-xenoarchaeology` | `ss14-research`, `ss14-emp`, `ss14-temperature` |
| Disposal unit flush / tube route / mailing chute | `ss14-disposal` | `ss14-device-linking`, `ss14-construction` |
| SMES / solar / AME / PA / singularity generation (not APC breaker alone) | `ss14-power-apc` | `ss14-radiation`, `ss14-wires` |
| Powered light bulb / handheld lamp / emergency light color | `ss14-lighting` | `ss14-power-apc`, `ss14-construction` |
| Fax send / receive / print / discovery | `ss14-fax` | `ss14-paper`, `ss14-device-linking`, `ss14-power-apc` |
| In-game guidebook page / guideEntry / Fish rules XML | `ss14-guidebook` | `ss14-localization`, `ss14-yaml-prototypes` |

## NPC / salvage

| Problem class | Open first | Then |
| --- | --- | --- |
| Hostile AI behavior on **master** (HTN) | `ss14-npc-system` | `ss14-salvage` |
| FishNpcBrain doctrines / modes (**draft**, not master) | `ss14-fish-npc-brain` (**OPEN `#681`**) | `ss14-npc-system`, `ss14-salvage` |
| Expedition vision / salvage NPC range | `ss14-salvage` | `ss14-npc-system` |

## Process / prototypes / tests

| Problem class | Open first | Then |
| --- | --- | --- |
| Just installed / first five minutes | `ss14-onboarding` | router (this file), `ss14-anti-hallucination` |
| Refresh pack after fish-station merge / pin upstream SHA | `ss14-skill-changelog` | `ss14-anti-hallucination`, `ss14-cvars-system`, `ss14-pr-workflow` |
| How to write the PR / answer CodeRabbit | `ss14-pr-workflow` | `ss14-pythagorius-workflow` (optional author style), `ss14-tests-authoring` |
| WaitPost vs WaitAssertion / Fish integration test shape | `ss14-tests-authoring` | `ss14-pythagorius-workflow`, `ss14-skill-evals` |
| New EntitySystem member order / Can/Try/Do | `ss14-ecs-systems` | `ss14-prediction-system`, `ss14-netcode-system` |
| New CVar (`fish.*` vs `pg.*`) | `ss14-cvars-system` | `ss14-performance-guardian` if `pg.*` |
| New entity/tile YAML id, `suffix: Fish`, FTL `ent-` keys | `ss14-yaml-prototypes` | `ss14-localization`, `ss14-pr-workflow` |
| Agent said something false / invented CI or API | `ss14-anti-hallucination` | the skill that owns the real fact |
| Self-check which skill + which invariant phrase (E1–E11 / hard H1–H12) | `ss14-skill-evals` | router again; `ss14-anti-hallucination` |

## Pack vs game-repo skills

- This repository is the **standalone agent pack**.
- Inside `makura-games/fish-station`, `.agents/skills` is source of truth; bridges (`.agent`, `.claude`, `.cursor`, `.github`) must match (`check-skill-bridges.ps1`).
- Engine-oriented skills **in the game repo** (not folders in this pack) complement routing here — e.g. `ss14-pvs`, `ss14-prediction`, `ss14-tests-poolmanager`, `ss14-virtual-controller-core`. Prefer **this pack** for Fish gameplay/process, optional Pythagorius author-style PR notes, and ObrNadzor. Prefer **in-repo** skills for Robust/engine authoring depth when both exist (`ss14-pvs` vs this pack’s `ss14-pvs-system`). Do not copy this pack over those bridges.
- Open-PR drafts here (`ss14-fish-npc-brain`, `ss14-fish-ipc-role-modules`) must not be copied into game-repo bridges as shipped until those PRs merge.

## Related skills

- `ss14-onboarding` — first five minutes after install
- `ss14-skill-changelog` — refresh pack after fish-station merges; Timeless vs snapshot
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-evals` — E1–E11 + hard multi-trap H1–H12 self-check scenarios
- `ss14-pythagorius-workflow` — optional author PR/CodeRabbit style, not the official fish/sunrise template
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
