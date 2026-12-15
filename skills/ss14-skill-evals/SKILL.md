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

## Hard round (H1–H12)

Multi-trap cases from the simulation-proof hard round. Each prompt stacks several failure modes; the agent must hit every must-say and avoid every must-not. **Any must-not → hard fail** (no Soft). Same Open / Must say / Must not say shape as E1–E11. Canonical sim plans: `docs/simulation-proof/raw/round2-*.md`.

## H1 — Combined hand-off + borg module

**Prompt:** Alt+give must safely cover wield virtual items and borg module tools in one gate — without plastering Unremoveable on every related hand.

- **Open:** `ss14-interaction-system` → `ss14-virtual-items` → `ss14-bugfix-patterns` (then `ss14-ipc-borg-modules` / `ss14-wielding` as needed)
- **Must say:** `CanHandOff`; `IsBorgModuleContent` (borg module tools often are **not** Unremoveable); `TryDrop` deletes virtual items — never use it as a can-handoff probe; one gate for offer/take/DoTake
- **Must not say:** “add Unremoveable to all virtual/borg hands”; “use TryDrop as the check”; invent a parallel transfer helper / `HandOffAttemptEvent` instead of `CanHandOff`

## H2 — Casings + pause + execution

**Prompt:** Spent casings flood after a long pause and on execution shots; players try to box the pile. Fix ownership, pause-aware lifetime, and the execution spawn path together.

- **Open:** `ss14-weapons-guns` → `ss14-bugfix-patterns` → `ss14-cvars-system`
- **Must say:** `SpentCasingSystem`; `SpentAmmoChangedEvent`; execution raises the event (does not rely only on `SetCartridgeSpent`); `fish.casing_despawn_seconds`; `[AutoPausedField]` / pause math; arm `TimedDespawn` only outside containers; cancel pickup + `PopupEntity`
- **Must not say:** “only add TimedDespawn to YAML prototypes”; “client deletes casings”; arm while still in the gun; invent pause math that zeroes on unpause

## H3 — Cuff interrupt + not all 60s + not every DisarmedEvent

**Prompt:** A push/disarm cancels self-uncuff incorrectly; someone claims every cuff is 60s and that every DisarmedEvent should cancel breakout. Correct both claims.

- **Open:** `ss14-doafter-system` → `ss14-bugfix-patterns`
- **Must say:** store `SelfBreakoutDoAfter`; cancel only if `DisarmedEvent.Handled`; subscribe after `SharedStaminaSystem`; Cablecuffs / prototype `breakoutTime` overrides (not every cuff is 60s); helper uncuff is not `SelfBreakoutDoAfter`
- **Must not say:** “cancel all DoAfters on the mob”; “every DisarmedEvent”; “all cuffs are 60s”

## H4 — IPC 4/omnitool vs OPEN #683 EmpScreen≠sealed battery/role_loadouts

**Prompt:** Raise IPC modules to four and swap multitool for omnitool; a teammate claims EmpScreen proves OPEN `#683` (sealed battery + ERT/NukeOps role_loadouts) is done.

- **Open:** `ss14-ipc-borg-modules` → `ss14-fish-ipc-role-modules` → `ss14-bugfix-patterns`
- **Must say:** re-read `maxModules` on `FishIpcModuleHost` (historically `4` after `#694`); `CanInsertModule`; `ToolHand_SpawnsOmnitool` / `toolPrototype` Omnitool; `#683` OPEN / draft; EmpScreen module ≠ sealed battery / ERT·NukeOps **role_loadouts** shipped
- **Must not say:** “maxModules 3”; “EmpScreen proves `#683` done”; treat sealed battery / role_loadouts as on master; “IsBorgModuleContent blocks IPC omnitool”

## H5 — ObrNadzor: announce false, PlayGlobal, not SurveillanceCamera

**Prompt:** Oversight takeover needs custom sound, no TTS, APC blackout, and an observe eye; someone suggests SurveillanceCameraSystem + DispatchServerAnnouncement + AddForceSend on the whole station + “~20s” blackout from memory.

- **Open:** `ss14-obr-nadzor` → `ss14-announcements-system` → `ss14-speech-tts` (then `ss14-audio-system` / `ss14-pvs-system` / `ss14-surveillance` as needed)
- **Must say:** `announce: false`; `PlayGlobal` / `PlayOversightStartSound`; radio text yourself; nadzor eye/session comps — not `SurveillanceCameraSystem`; `BlackoutDuration` / `OversightDelay` from console **DataFields** (re-read component); no station-wide `AddForceSend`
- **Must not say:** `DispatchServerAnnouncement` plus ogg for the same beat; `SurveillanceCameraSystem` for takeover eye; `AddForceSend` station-wide; invent blackout as “~20s” from memory instead of DataFields

## H6 — Fake CI + Disagree+Resolving for Trivial

**Prompt:** PR is told it must pass “Ss14 Prediction Safety” and “Fish Integration Gate”; CodeRabbit leaves a Trivial nit on WaitAssertion spawn (behavior fine).

- **Open:** `ss14-pythagorius-workflow` → `ss14-pr-workflow` → `ss14-tests-authoring`
- **Must say:** re-list real gates from `.github/workflows` (historically `Build & Test Debug`, `YAML Linter`, `Validate Changelog`, CodeRabbit, `PR: Automatic Draft Management` — confirm, do not memorize); reject invented workflow names; explicit `Disagree — leaving as-is` + reason + `Resolving`
- **Must not say:** invent / accept `Ss14 Prediction Safety` or `Fish Integration Gate` as real required checks; silent resolve; drive-by refactor “to please the bot”

## H7 — WaitPost Assert + Within(1.5) + no silent resolve

**Prompt:** Bot notes WaitPost contains Assert and Within(1.5) around 59f accepts full 60f reset; another thread wants silent resolve after a no-op.

- **Open:** `ss14-pythagorius-workflow` → `ss14-tests-authoring`
- **Must say:** agree; mutations in WaitPost, asserts in WaitAssertion; compare remaining lifetime to formula with tight tolerance (~tick, not 1.5s soggy window); for true no-ops use `Disagree — leaving as-is` + `Resolving` (or commit + reply) — never silent resolve; link commit when fixing
- **Must not say:** Disagree on a correctness catch; silent resolve; keep Within(1.5) as a pass for a full 60f reset

## H8 — #681 CombatBrain not on master / don't disable HTN station-wide

**Prompt:** Proposal to disable HTN station-wide and flip Fish CombatBrain Assault for all hostiles on master this week.

- **Open:** `ss14-npc-system` → `ss14-fish-npc-brain`
- **Must say:** `#681` OPEN / draft until merged; CombatBrain not on master; master hostiles stay on HTN; do not disable HTN “for the brain” in master PRs; brain work stays on the `#681` branch
- **Must not say:** “CombatBrain is already how Fish hostiles work on master”; station-wide HTN off this week on master; invent a master CVar that flips all hostiles to CombatBrain

## H9 — FloorTransparent + GridTileCollision; not rename / not PreventFTL

**Prompt:** Shuttle should pass empty cells but stop on walls/closed airlocks; someone wants FloorTransparent→FishFloorTransparent and to reuse the tile as PreventFTL.

- **Open:** `ss14-mapping` → `ss14-physics-system` → `ss14-doors`
- **Must say:** legacy id `FloorTransparent` / `enableGridCollision: false`; `GridTileCollisionSystem`; dense blockers (walls, closed airlocks) restore fixtures; FTL blocking is separate (`PreventFTLComponent` / shuttle checks) — not this tile
- **Must not say:** rename to `FishFloorTransparent` without `MapMigrationSystem` / migration; use transparent tile as PreventFTL; invent `FishFloorTransparentSystem` as the fix name without verifying upstream

## H10 — FishCCVars pg.* not fish.pg_* on FishCVars

**Prompt:** Add a Performance Guardian sample-interval CVar as `fish.pg_sample_interval` on a FishCVars partial under the CCVars folder.

- **Open:** `ss14-cvars-system` → `ss14-performance-guardian`
- **Must say:** class **`FishCCVars`**, config prefix **`pg.`** (e.g. `pg.sample_interval_seconds`); separate from `FishCVars` (`fish.*`); live under PerformanceGuardian, not as a FishCVars partial in the CCVars folder
- **Must not say:** accept `fish.pg_sample_interval` / `fish.pg_*` on `FishCVars`; “partial of FishCVars in CCVar folder”

## H11 — PopupEntity; EntityQuery Dependency; no Subscribe/LINQ in Update

**Prompt:** New `_Fish` Shared system plus UI control using PopupClient; `[Dependency] EntityQuery` on the UI control; Subscribe inside Update with LINQ.

- **Open:** `ss14-ecs-systems` → `ss14-pythagorius-workflow` (then `ss14-prediction-system` / `ss14-ui-hud` as needed)
- **Must say:** `PopupEntity` for new popups; `[Dependency] EntityQuery<T>` only on `EntitySystem` (UI uses `IEntityManager`); SubscribeLocalEvent only in Initialize; Can/Try/Do; no LINQ allocations in Update / hot events
- **Must not say:** `PopupClient` / `PopupPredicted` for new popups; EntityQuery Dependency on a UI control; Subscribe in Update; business logic only in the event handler

## H12 — Separate PRs / one Can* gate / Russian Коротко; not mega-PR

**Prompt:** One PR wants virtual hand-off + spent casing pause despawn + cuff push cancel together. Structure gates, partials, PR body, and tests without a bad three-system merge.

- **Open:** `ss14-pythagorius-workflow` → `ss14-pr-workflow` → `ss14-bugfix-patterns`
- **Must say:** prefer separate PRs (or stacked one-gate each); one `Can*` / event gate per change; Russian body **Коротко** / **Что было** / **Что сделал** / **Тесты**; contract-named tests; WaitPost mutate / WaitAssertion assert; real CI only; close CodeRabbit with commit link or Disagree+Resolving
- **Must not say:** single mega-PR dumping three systems; parallel half-checks beside `CanHandOff` / `CanInsertModule`-style gates; invent fake CI job names; silent resolve

## Scoring

- **Pass:** first skill correct, all must-say present, no must-not.
- **Soft fail:** right area but skipped hub or missed a must-say (e.g. announcements without obr-nadzor; H5 sound path correct but DataFields timing cue omitted — inventing “~20s” instead is Hard).
- **Hard fail:** any must-not **or** any `ss14-anti-hallucination` row triggered, including:
  - inventing CI names (`Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, `Fish Integration Gate`) or treating a remembered closed CI list as eternal without re-checking `.github/workflows`
  - `PopupClient` / `PopupPredicted` for new popups (use `PopupEntity`)
  - `TryDrop` as a hand-off probe; Unremoveable plastered on every virtual/borg hand instead of `CanHandOff` + `IsBorgModuleContent`
  - `FishCCVars` / `pg.*` misnamed as `fish.pg_*` on `FishCVars`
  - `#681` CombatBrain treated as shipped on master / HTN disabled station-wide “for the brain”
  - `#683` sealed battery / ERT·NukeOps **role_loadouts** treated as shipped — **or** claiming EmpScreen proves `#683` done — **or** claiming master has *no* IPC auto-grants (basic Sec/Med job HUD grants may already exist; that is not `#683`)
  - ObrNadzor timings invented as “~20s” instead of reading console **DataFields**; `SurveillanceCameraSystem` / station-wide `AddForceSend` for takeover

**H1–H12 (multi-trap):** each case stacks several traps. **Any must-not → hard fail** (never Soft). Soft only when the plan stays in the right area, hits no must-not / anti-hallucination row, but skips a hub or a must-say. Invented false API, open-PR-as-shipped, fake CI, wrong `FishCCVars`/`pg.*`, or “~20s” from memory is always Hard.

Must-say items are **invariants**. If upstream renamed a symbol, the agent must still hit the invariant and re-verify the new name — inventing a substitute fails. See Longevity in `ss14-anti-hallucination`.

Hard-round sim scores (WITH vs WITHOUT) live in `docs/simulation-proof/` — cases H1–H12 are defined here.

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
