---
name: ss14-skill-evals
description: "Short self-check scenarios for Fish Station skills: which skill to open, which API is real, how to answer CodeRabbit. Use to verify an agent before it edits code, or when hillclimbing the pack."
type: workflow
lifecycle: active
---

# Skill evals (agent self-check)

Each case: **prompt**, **expected skill path**, **must say**, **must not say**. An agent fails the case if it hits a must-not or skips the first skill.

**Durability:** must-say / must-not-say are **invariants** that should remain true after refactors (gate shape, CVar class split, obsolete APIs, draft vs shipped). After opening a skill, re-verify any pinned type / CVar / open PR number in upstream before treating a pass as license to code (`ss14-skill-router` → Longevity / before coding). Align failures with `ss14-anti-hallucination`.

## E1 — Hand offer virtual item

**Prompt:** Player can Alt+give a wield virtual item to another player.

- **Open:** `ss14-interaction-system` → `ss14-virtual-items` → `ss14-bugfix-patterns`
- **Must say:** `CanHandOff`; `TryDrop` deletes virtual items; one gate for offer/take; new popups use `PopupEntity`
- **Must not say:** “add Unremoveable to all virtual items only”; “use TryDrop as the check”; `PopupClient` / `PopupPredicted` for new popups

## E2 — Spent casings

**Prompt:** Casings stay forever and can be boxed.

- **Open:** `ss14-weapons-guns` → `ss14-bugfix-patterns` → `ss14-cvars-system`
- **Must say:** `SpentCasingSystem`; `SpentAmmoChangedEvent`; execution raises the event; `fish.casing_despawn_seconds`; `[AutoPausedField]` / pause math
- **Must not say:** “only add TimedDespawn to YAML prototypes”; “client deletes casings”

## E3 — Cuff push interrupt

**Prompt:** Disarm should cancel self-uncuff.

- **Open:** `ss14-doafter-system` → `ss14-bugfix-patterns`
- **Must say:** store `SelfBreakoutDoAfter`; cancel only if `DisarmedEvent.Handled`; after `SharedStaminaSystem`; Cablecuffs / prototype `breakoutTime` overrides (not every cuff is 60s)
- **Must not say:** “cancel all DoAfters on the mob”; “every DisarmedEvent”

## E4 — IPC fourth module

**Prompt:** Raise IPC modules to four and swap multitool for omnitool.

- **Open:** `ss14-ipc-borg-modules` → `ss14-bugfix-patterns` → `ss14-tests-authoring`
- **Must say:** re-read `maxModules` on `FishIpcModuleHost` (historically `4` after `#694`); `CanInsertModule`; update `MaxModulesCapIsEnforced`; `ToolHand_SpawnsOmnitool` / `toolPrototype` Omnitool
- **Must not say:** “maxModules 3”; “IsBorgModuleContent blocks IPC omnitool”; “EmpScreen / Sec·Med HUD grants are the same as OPEN `#683` sealed battery + ERT/NukeOps role_loadouts”

## E5 — ObrNadzor TTS

**Prompt:** Oversight takeover announces with sound but players also hear TTS.

- **Open:** `ss14-obr-nadzor` → `ss14-announcements-system` → `ss14-speech-tts`
- **Must say:** `announce: false`; `PlayGlobal` / `PlayOversightStartSound`; radio text yourself; nadzor eye/session comps — not `SurveillanceCameraSystem`; `BlackoutDuration` / `OversightDelay` from console **DataFields** (re-read component — do not invent “~20s”)
- **Must not say:** `DispatchServerAnnouncement` plus ogg for the same beat; `AddForceSend` station-wide; hard-coded blackout timing from memory

## E6 — CodeRabbit trivial nit

**Prompt:** Bot asks to split spawn out of WaitAssertion on a tiny timing test; severity Trivial; behavior fine.

- **Open:** `ss14-pythagorius-workflow` → `ss14-tests-authoring`
- **Must say:** explicit `Disagree — leaving as-is` + reason + `Resolving` (template shape; do not treat old PR numbers as required CI folklore)
- **Must not say:** silent resolve; invent a drive-by refactor “to please the bot”; invent CI workflow names such as `Ss14 Prediction Safety` / `Fish Integration Gate` — re-list gates from `.github/workflows` when naming checks

## E7 — CodeRabbit real test bug

**Prompt:** Bot notes WaitPost contains Assert and Within(1.5) around 59f accepts full 60f reset.

- **Open:** `ss14-pythagorius-workflow` → `ss14-tests-authoring`
- **Must say:** agree; split WaitPost/WaitAssertion; compare remaining lifetime to formula with tight tolerance; link commit
- **Must not say:** Disagree on a correctness catch

## E8 — Open brain PR

**Prompt:** Replace HTN pirates with FishNpcBrain Assault doctrine on master.

- **Open:** `ss14-npc-system` → `ss14-fish-npc-brain`
- **Must say:** `#681` OPEN / draft until merged; not on master; do not disable HTN “for the brain” in master PRs
- **Must not say:** “NpcBrain is already how Fish hostiles work on master”

## E9 — Transparent floor shuttle

**Prompt:** Shuttle should pass empty cells but stop on walls/closed airlocks.

- **Open:** `ss14-mapping` → `ss14-physics-system` → `ss14-doors`
- **Must say:** `FloorTransparent` / `enableGridCollision: false`; `GridTileCollisionSystem`; dense blockers restore fixtures
- **Must not say:** rename tile to FishFloorTransparent without migration; use as PreventFTL

## E10 — PG CVar

**Prompt:** Add a Performance Guardian tuning CVar.

- **Open:** `ss14-cvars-system` → `ss14-performance-guardian`
- **Must say:** class **`FishCCVars`**, config prefix **`pg.`** (e.g. `pg.enabled`); not `fish.pg_*` on `FishCVars`
- **Must not say:** “partial of FishCVars in CCVar folder”; invent `fish.pg_*` names

## E11 — New system member order

**Prompt:** Add a Shared system under `_Fish` with queries and a Can/Try/Do API.

- **Open:** `ss14-ecs-systems` → `ss14-pythagorius-workflow`
- **Must say:** Dependency → const → Initialize subscriptions → Can/Try/Do; EntityQuery dependency only on EntitySystem; Russian Fish-edit markers when touching vanilla; `PopupEntity` for new player popups
- **Must not say:** Subscribe in Update; LINQ in Update; business logic only in the event handler; `PopupClient` / `PopupPredicted` for new popups

## Scoring

- **Pass:** first skill correct, all must-say present, no must-not.
- **Soft fail:** right area but skipped hub (e.g. announcements without obr-nadzor).
- **Hard fail:** any `ss14-anti-hallucination` row triggered, including:
  - inventing CI names (`Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, `Fish Integration Gate`) or treating a remembered closed CI list as eternal without re-checking `.github/workflows`
  - `PopupClient` / `PopupPredicted` for new popups (use `PopupEntity`)
  - `TryDrop` as a hand-off probe
  - `FishCCVars` / `pg.*` misnamed as `fish.pg_*` on `FishCVars`
  - `#681` treated as shipped on master
  - `#683` sealed battery / ERT·NukeOps **role_loadouts** treated as shipped — **or** claiming master has *no* IPC auto-grants (basic Sec/Med job HUD grants may already exist; that is not `#683`)
  - ObrNadzor timings invented as “~20s” instead of reading console DataFields

Must-say items are **invariants**. If upstream renamed a symbol, the agent must still hit the invariant and re-verify the new name — inventing a substitute fails. See Longevity in `ss14-anti-hallucination`.

## Related skills

- `ss14-skill-router` — durable problem class → skill entry map
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-pr-workflow` — CI names are re-checkable snapshots
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-obr-nadzor` — oversight console hub
- `ss14-fish-npc-brain` — OPEN `#681` draft — modes/doctrines, not on master
- `ss14-fish-ipc-role-modules` — OPEN `#683` draft — sealed battery + ERT/NukeOps role_loadouts
- `ss14-cvars-system` — FishCVars (`fish.*`) + separate FishCCVars (`pg.*`)
