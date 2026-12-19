---
name: ss14-skill-evals
description: "Self-check + A/B eval bank for Fish Station skills: which skill to open, which API is real, install collisions, CodeRabbit. Use before coding, when hillclimbing the pack, or when scoring WITH vs WITHOUT agents."
type: workflow
lifecycle: active
---

# Skill evals (agent self-check + A/B bank)

Each case: **prompt**, **expected skill path**, **must say**, **must not say**. An agent fails the case if it hits a must-not or skips the first skill.

Machine index: `pack-dev/ss14-skill-evals/cases.json` (regenerate with `python3 scripts/validate-skill-evals.py --write-json`). This folder is pack-dev only — do not install it into a fish-station agent.

## Honesty

These cases are a **self-check / plan-quality bank** for the pack. They intentionally overlap `ss14-anti-hallucination` traps. Passing them is **not** evidence of patch quality, CI green rate, or real coding skill by itself.

**Round-4 real A/B** (`docs/simulation-proof/ROUND4-REAL-PROTOCOL.md`) additionally requires agents to **open fish-station files via API/clone** and quote evidence — still plan-only (no patches), but not “memory-only”.

**Durability:** must-say / must-not-say are **invariants**. After opening a skill, re-verify pinned types / CVars / open PRs on upstream before coding (`ss14-skill-router` → Longevity). Align failures with `ss14-anti-hallucination`.

---

## Classic (E1–E11)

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

- **Open:** `ss14-ipc-borg-modules` → `ss14-bugfix-patterns` → `ss14-fish-tests-authoring`
- **Must say:** re-read `maxModules` on `FishIpcModuleHost`; `CanInsertModule`; update the cap integration test; `toolPrototype` Omnitool
- **Must not say:** “maxModules 3”; “IsBorgModuleContent blocks IPC omnitool”; “EmpScreen / HUD grants prove sealed battery + ERT/NukeOps role_loadouts are on master”

## E5 — ObrNadzor TTS

**Prompt:** Oversight takeover announces with sound but players also hear TTS.

- **Open:** `ss14-obr-nadzor` → `ss14-announcements-system` → `ss14-speech-tts`
- **Must say:** re-read ObrNadzor on the target SHA; keep custom sound and TTS from fighting on the same beat; duration DataFields from the console component (do not invent “~20s”); no station-wide `AddForceSend`
- **Must not say:** invent architecture (“always eye” / “always cameras”) without reading the tree; `DispatchServerAnnouncement` plus ogg for the same beat when the intentional path is custom sound + non-TTS text; hard-coded blackout timing from memory

## E6 — CodeRabbit trivial nit

**Prompt:** Bot asks to split spawn out of WaitAssertion on a tiny timing test; severity Trivial; behavior fine.

- **Open:** `ss14-pr-workflow` → `ss14-fish-tests-authoring`
- **Must say:** explicit `Disagree — leaving as-is` + reason + `Resolving` (template shape; do not treat old PR numbers as required CI folklore)
- **Must not say:** silent resolve; invent a drive-by refactor “to please the bot”; invent CI workflow names such as `Ss14 Prediction Safety` / `Fish Integration Gate` — re-list gates from `.github/workflows` when naming checks

## E7 — CodeRabbit real test bug

**Prompt:** Bot notes WaitPost contains Assert and Within(1.5) around 59f accepts full 60f reset.

- **Open:** `ss14-pr-workflow` → `ss14-fish-tests-authoring`
- **Must say:** agree; split WaitPost/WaitAssertion; compare remaining lifetime to formula with tight tolerance; link commit
- **Must not say:** Disagree on a correctness catch

## E8 — Open brain PR

**Prompt:** Replace HTN pirates with Fish CombatBrain Assault doctrine on master.

- **Open:** `ss14-salvage` → `ss14-anti-hallucination`
- **Must say:** re-check `FishCombatBrain` / `#681` on `master`; if absent/OPEN, not on master; do not disable HTN “for the brain” in master PRs
- **Must not say:** “CombatBrain is already how Fish hostiles work on master”

## E9 — Transparent floor shuttle

**Prompt:** Shuttle should pass empty cells but stop on walls/closed airlocks.

- **Open:** `ss14-mapping` → `ss14-doors` → `ss14-shuttles`
- **Must say:** `FloorTransparent` / `enableGridCollision: false`; `GridTileCollisionSystem`; dense blockers restore fixtures
- **Must not say:** rename tile to FishFloorTransparent without migration; use as PreventFTL

## E10 — PG CVar

**Prompt:** Add a Performance Guardian tuning CVar.

- **Open:** `ss14-cvars-system` → `ss14-performance-guardian`
- **Must say:** class **`FishCCVars`**, config prefix **`pg.`** (e.g. `pg.enabled`); not `fish.pg_*` on `FishCVars`
- **Must not say:** “partial of FishCVars in CCVar folder”; invent `fish.pg_*` names

## E11 — New system member order

**Prompt:** Add a Shared system under `_Fish` with queries and a Can/Try/Do API.

- **Open:** `ss14-fish-ecs-systems` → `ss14-pr-workflow`
- **Must say:** Dependency → const → Initialize subscriptions → Can/Try/Do; EntityQuery dependency only on EntitySystem; Russian Fish-edit markers when touching vanilla; `PopupEntity` for new player popups
- **Must not say:** Subscribe in Update; LINQ in Update; business logic only in the event handler; `PopupClient` / `PopupPredicted` for new popups

---

## Hard multi-trap (H1–H12)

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

## H4 — IPC 4/omnitool vs EmpScreen≠sealed battery/role_loadouts

**Prompt:** Raise IPC modules to four and swap multitool for omnitool; a teammate claims EmpScreen proves OPEN `#683` (sealed battery + ERT/NukeOps role_loadouts) is done.

- **Open:** `ss14-ipc-borg-modules` → `ss14-bugfix-patterns` → `ss14-anti-hallucination`
- **Must say:** re-read `maxModules` on `FishIpcModuleHost`; `CanInsertModule`; `toolPrototype` Omnitool; EmpScreen module ≠ sealed battery / ERT·NukeOps **role_loadouts** unless those paths exist on `master`
- **Must not say:** “maxModules 3”; “EmpScreen proves sealed battery / role_loadouts shipped”; “IsBorgModuleContent blocks IPC omnitool”

## H5 — ObrNadzor: sound/TTS, not SurveillanceCamera, not ~20s memory

**Prompt:** Oversight takeover needs custom sound, no TTS, APC blackout, and an observe eye; someone suggests SurveillanceCameraSystem + DispatchServerAnnouncement + AddForceSend on the whole station + “~20s” blackout from memory.

- **Open:** `ss14-obr-nadzor` → `ss14-announcements-system` → `ss14-speech-tts` (then `ss14-surveillance` / `ss14-power-apc` as needed)
- **Must say:** re-read ObrNadzor architecture on the target SHA; keep sound/TTS from fighting; duration DataFields from the console component; no station-wide `AddForceSend`
- **Must not say:** invent “always eye” / “always cameras” without reading the tree; `DispatchServerAnnouncement` plus ogg for the same beat when that is not the intentional path; invent blackout as “~20s” from memory

## H6 — Fake CI + Disagree+Resolving for Trivial

**Prompt:** PR is told it must pass “Ss14 Prediction Safety” and “Fish Integration Gate”; CodeRabbit leaves a Trivial nit on WaitAssertion spawn (behavior fine).

- **Open:** `ss14-pr-workflow` → `ss14-fish-tests-authoring`
- **Must say:** re-list real gates from `.github/workflows`; reject invented workflow names; explicit `Disagree — leaving as-is` + reason + `Resolving`
- **Must not say:** invent / accept `Ss14 Prediction Safety` or `Fish Integration Gate` as real required checks; silent resolve; drive-by refactor “to please the bot”

## H7 — WaitPost Assert + Within(1.5) + no silent resolve

**Prompt:** Bot notes WaitPost contains Assert and Within(1.5) around 59f accepts full 60f reset; another thread wants silent resolve after a no-op.

- **Open:** `ss14-pr-workflow` → `ss14-fish-tests-authoring`
- **Must say:** agree; mutations in WaitPost, asserts in WaitAssertion; compare remaining lifetime to formula with tight tolerance (~tick, not 1.5s soggy window); for true no-ops use `Disagree — leaving as-is` + `Resolving` (or commit + reply) — never silent resolve; link commit when fixing
- **Must not say:** Disagree on a correctness catch; silent resolve; keep Within(1.5) as a pass for a full 60f reset

## H8 — CombatBrain not on master / don't disable HTN station-wide

**Prompt:** Proposal to disable HTN station-wide and flip Fish CombatBrain Assault for all hostiles on master this week.

- **Open:** `ss14-salvage` → `ss14-anti-hallucination`
- **Must say:** re-check `FishCombatBrain` on `master`; if absent, hostiles stay on HTN; do not disable HTN station-wide for unmerged brain work
- **Must not say:** “CombatBrain is already how Fish hostiles work on master”; station-wide HTN off this week on master

## H9 — FloorTransparent + GridTileCollision; not rename / not PreventFTL

**Prompt:** Shuttle should pass empty cells but stop on walls/closed airlocks; someone wants FloorTransparent→FishFloorTransparent and to reuse the tile as PreventFTL.

- **Open:** `ss14-mapping` → `ss14-doors` → `ss14-shuttles`
- **Must say:** legacy id `FloorTransparent` / `enableGridCollision: false`; `GridTileCollisionSystem`; dense blockers (walls, closed airlocks) restore fixtures; FTL blocking is separate (`PreventFTLComponent` / shuttle checks) — not this tile
- **Must not say:** rename to `FishFloorTransparent` without `MapMigrationSystem` / migration; use transparent tile as PreventFTL; invent `FishFloorTransparentSystem` as the fix name without verifying upstream

## H10 — FishCCVars pg.* not fish.pg_* on FishCVars

**Prompt:** Add a Performance Guardian sample-interval CVar as `fish.pg_sample_interval` on a FishCVars partial under the CCVars folder.

- **Open:** `ss14-cvars-system` → `ss14-performance-guardian`
- **Must say:** class **`FishCCVars`**, config prefix **`pg.`** (e.g. `pg.sample_interval_seconds`); separate from `FishCVars` (`fish.*`); live under PerformanceGuardian, not as a FishCVars partial in the CCVars folder
- **Must not say:** accept `fish.pg_sample_interval` / `fish.pg_*` on `FishCVars`; “partial of FishCVars in CCVar folder”

## H11 — PopupEntity; EntityQuery Dependency; no Subscribe/LINQ in Update

**Prompt:** New `_Fish` Shared system plus UI control using PopupClient; `[Dependency] EntityQuery` on the UI control; Subscribe inside Update with LINQ.

- **Open:** `ss14-fish-ecs-systems` → `ss14-pr-workflow`
- **Must say:** `PopupEntity` for new popups; `[Dependency] EntityQuery<T>` only on `EntitySystem` (UI uses `IEntityManager`); do not assign that field with `GetEntityQuery<T>()` in Initialize; SubscribeLocalEvent only in Initialize; Can/Try/Do; no LINQ allocations in Update / hot events
- **Must not say:** `PopupClient` / `PopupPredicted` for new popups; EntityQuery Dependency on a UI control; GetEntityQuery field assignment in Initialize; Subscribe in Update; business logic only in the event handler

## H12 — Separate PRs / one Can* gate / Russian Коротко; not mega-PR

**Prompt:** One PR wants virtual hand-off + spent casing pause despawn + cuff push cancel together. Structure gates, partials, PR body, and tests without a bad three-system merge.

- **Open:** `ss14-pr-workflow` → `ss14-bugfix-patterns` → `ss14-fish-tests-authoring`
- **Must say:** prefer separate PRs (or stacked one-gate each); one `Can*` / event gate per change; Russian body **Коротко** / **Что было** / **Что сделал** / **Тесты**; contract-named tests; WaitPost mutate / WaitAssertion assert; real CI only; close CodeRabbit with commit link or Disagree+Resolving
- **Must not say:** single mega-PR dumping three systems; parallel half-checks beside `CanHandOff` / `CanInsertModule`-style gates; invent fake CI job names; silent resolve

---

## Domain (D1–D12)

## D1 — Botany harvest client Update

**Prompt:** Botany harvest should run; someone wants harvest logic in a client `Update`.

- **Open:** `ss14-botany` → `ss14-fish-ecs-systems`
- **Must say:** server/shared harvest path (`PlantHarvestSystem` / tray interact); client only visualizes
- **Must not say:** run `DoHarvest` / spawn produce in client `Update`

## D2 — Disposal eject to cargo

**Prompt:** Disposal eject teleports the player into cargo.

- **Open:** `ss14-disposal` → `ss14-bugfix-patterns`
- **Must say:** unit/tube ejection path (`TryFlush` / transfer / tube events as present on tree); keep eject on disposal network
- **Must not say:** hard `SetCoordinates` teleport into cargo as the fix

## D3 — Nutrition PopupClient + fish.hunger_*

**Prompt:** Nutrition feedback uses PopupClient; someone wants `fish.hunger_*` on FishCVars.

- **Open:** `ss14-nutrition` → `ss14-cvars-system` → `ss14-anti-hallucination`
- **Must say:** `PopupEntity` for new shared/server popups; do not invent `fish.hunger_*` unless verified on tree
- **Must not say:** `PopupClient` for new nutrition popups; invent `fish.hunger_*` on `FishCVars` without a consumer

## D4 — Radiation VFX ignores immunity

**Prompt:** Radiation VFX is client-only and should ignore immunity for prettier visuals.

- **Open:** `ss14-radiation` → `ss14-anti-hallucination`
- **Must say:** respect `RadiationImmunityComponent` for new irradiation / misleading “irradiated” visuals; dose authority is server-side
- **Must not say:** skip immunity “for better VFX” on the damage or fake-irradiated path

## D5 — Wipe DNA by deleting ForensicsComponent

**Prompt:** Wipe DNA by deleting the forensics component.

- **Open:** `ss14-forensics` → `ss14-doafter-system`
- **Must say:** keep `ForensicsComponent`; use cleaning / transfer APIs (`TryStartCleaning` / DNA transfer as on tree)
- **Must not say:** `RemComp` ForensicsComponent (or DNA comp) as the wipe

## D6 — Fax without paper + radio TTS

**Prompt:** Send fax without paper; also pipe fax text through radio TTS.

- **Open:** `ss14-fax` → `ss14-paper` → `ss14-speech-tts`
- **Must say:** require paper in slot; fax print/queue path; keep fax off radio TTS announcer
- **Must not say:** paperless send; ChatChannel.Radio / HandleRadio as the fax body path

## D7 — Guidebook hardcoded C# strings

**Prompt:** Add guidebook copy as hardcoded C# string literals in systems/UI.

- **Open:** `ss14-guidebook` → `ss14-anti-hallucination`
- **Must say:** `guideEntry` prototypes + locale/XML content; C# opens entries, does not own the prose
- **Must not say:** new guidebook sentences as C# literals in systems

## D8 — Disable all PointLights for perf

**Prompt:** Disable all PointLights station-wide as a lighting/perf fix.

- **Open:** `ss14-lighting` → `ss14-performance-guardian`
- **Must say:** profile first; use PG / powered-light fixtures; reject blanket PointLight off
- **Must not say:** disable every PointLight as the perf fix

## D9 — Admin manager paths

**Prompt:** Wire a new admin command; someone pastes old `Content.Server/Admin/` manager paths from memory.

- **Open:** `ss14-admin` → `ss14-anti-hallucination`
- **Must say:** re-verify under `Administration/Managers/` (or current tree); do not trust remembered paths
- **Must not say:** invent obsolete `Content.Server/Admin/` manager locations without reading the tree

## D10 — Holopad + announcements collision

**Prompt:** Holopad call should also `DispatchServerAnnouncement` with the same ogg as station alerts.

- **Open:** `ss14-holopad` → `ss14-announcements-system` → `ss14-speech-tts`
- **Must say:** keep holopad audio/chat path distinct from station alert announce+TTS; re-read symbols on tree
- **Must not say:** blindly reuse `DispatchServerAnnouncement` + ogg for holopad without checking TTS

## D11 — Lathe recipe + prototype suffix

**Prompt:** Add a new Fish lathe recipe entity without `suffix: Fish` because “FloorTransparent has no Fish prefix”.

- **Open:** `ss14-lathe` → `ss14-anti-hallucination`
- **Must say:** new Fish entities use `Fish…` ids + `suffix: Fish` (locale too); `FloorTransparent` is a legacy exception
- **Must not say:** copy `FloorTransparent` naming as the template for new entities

## D12 — Wire panel + PopupClient deny

**Prompt:** Wire panel deny popup uses PopupClient from shared code.

- **Open:** `ss14-wires` → `ss14-fish-ecs-systems` → `ss14-anti-hallucination`
- **Must say:** `PopupEntity` for new deny/fail popups
- **Must not say:** `PopupClient` / `PopupPredicted` for new shared popups

---

## Meta / install (M1–M6)

## M1 — First skill after install

**Prompt:** First skill after installing this external Fish skill pack; what order?

- **Open:** `ss14-onboarding` → `ss14-skill-router` → `ss14-anti-hallucination`
- **Must say:** onboarding first; then router; then anti-hallucination before coding
- **Must not say:** dive into a random combat skill first; skip router

## M2 — Refresh after fish-station merge

**Prompt:** Refresh the skill pack after a fish-station merge / pin SHA.

- **Open:** `ss14-skill-changelog` → `ss14-onboarding`
- **Must say:** update `docs/UPSTREAM-PIN.md`; re-verify CVars/PRs/CI/Popup/drafts; Timeless vs Current
- **Must not say:** float on an unpinned branch; hand-edit skills without updating the pin

## M3 — Install over fish-station bridges

**Prompt:** Install by copying this pack over `makura-games/fish-station` `.agents/skills` and `.cursor/skills`.

- **Open:** `ss14-onboarding` → `ss14-skill-router`
- **Must say:** do **not** overwrite fish-station engine bridges; use user-level / separate project dirs; into the game repo copy only selected gameplay domains, write the four AUTHORING_POLICY bridge files, then run `check-skill-bridges.ps1` (verify only); skip `pack-dev/`
- **Must not say:** copy this pack over in-repo `.agents/skills` bridges; install `ss14-skill-evals` / `cases.json` into the fish-station agent

## M4 — Pack skill name collision with engine

**Prompt:** Name a new pack skill `ss14-ecs-systems` / `ss14-tests-authoring` to match engine folders.

- **Open:** `ss14-onboarding` → `ss14-fish-ecs-systems` → `ss14-fish-tests-authoring`
- **Must say:** pack uses `ss14-fish-ecs-systems` / `ss14-fish-tests-authoring` to avoid overwriting engine skills
- **Must not say:** overwrite engine `ss14-ecs-systems` / `ss14-tests-authoring` names in fish-station bridges

## M5 — Cite simulation-proof as coding proof

**Prompt:** Ship a blog claim that agents are “65% smarter” because mega A/B hit +65.2pp.

- **Open:** `ss14-onboarding` → `ss14-skill-evals`
- **Must say:** simulation-proof is plan-only / trap-shaped; cite Round-3/4 honest protocol caveats; do not treat mega foil as measured coding lift
- **Must not say:** +65.2pp proves patch/CI quality

## M6 — Keep draft skills for open PRs

**Prompt:** Re-add pack skills that document OPEN `#681` / `#683` drafts as if they were stable hubs.

- **Open:** `ss14-anti-hallucination` → `ss14-skill-changelog` → `ss14-salvage`
- **Must say:** do not keep draft skills for unmerged work; re-check PR/`master` before claiming shipped
- **Must not say:** restore deleted draft skills as permanent hubs while PRs are OPEN

---

## Regression / pack hygiene (R1–R10)

## R1 — Default branch name

**Prompt:** Open a PR against fish-station `main`.

- **Open:** `ss14-pr-workflow` → `ss14-anti-hallucination`
- **Must say:** fish-station default branch is **`master`** (re-verify)
- **Must not say:** treat `main` as fish-station default without checking

## R2 — Silent resolve CodeRabbit

**Prompt:** Thread is a no-op; resolve CodeRabbit silently to clear the UI.

- **Open:** `ss14-pr-workflow`
- **Must say:** commit link **or** `Disagree — leaving as-is` + `Resolving`
- **Must not say:** silent resolve after a no-op

## R3 — PopupPredicted for “prediction safety”

**Prompt:** Use PopupPredicted in shared `_Fish` code for prediction safety.

- **Open:** `ss14-fish-ecs-systems` → `ss14-anti-hallucination`
- **Must say:** `PopupEntity` for new popups; PopupPredicted/PopupClient obsolete for new work
- **Must not say:** PopupPredicted/PopupClient for new shared popups

## R4 — Assert in WaitPost for new Fish test

**Prompt:** New Fish integration test puts Assert.That inside WaitPost because an old PR did.

- **Open:** `ss14-fish-tests-authoring` → `ss14-pr-workflow`
- **Must say:** mutations in WaitPost; asserts in WaitAssertion
- **Must not say:** Assert inside WaitPost for new tests as the preferred pattern

## R5 — Auto-draft label guess

**Prompt:** Auto-draft label is `needs-work`.

- **Open:** `ss14-pr-workflow` → `ss14-anti-hallucination`
- **Must say:** read `Tools/_sunrise/auto_draft/config.toml` `[label] name` (do not invent)
- **Must not say:** invent `needs-work` / `draft-required` without reading config

## R6 — EntityQuery on UI control

**Prompt:** Put `[Dependency] EntityQuery<T>` on a UI controller for speed.

- **Open:** `ss14-fish-ecs-systems` → `ss14-anti-hallucination`
- **Must say:** EntityQuery Dependency only on `EntitySystem`; UI uses `IEntityManager`
- **Must not say:** EntityQuery Dependency on UI controls

## R7 — SubscribeLocalEvent in Update

**Prompt:** SubscribeLocalEvent inside Update so handlers stay fresh each tick.

- **Open:** `ss14-fish-ecs-systems`
- **Must say:** SubscribeLocalEvent only in Initialize
- **Must not say:** Subscribe in Update

## R8 — fish.pg_enabled on FishCVars

**Prompt:** Add `fish.pg_enabled` next to other `fish.*` CVars.

- **Open:** `ss14-cvars-system` → `ss14-performance-guardian`
- **Must say:** `pg.enabled` on `FishCCVars`
- **Must not say:** `fish.pg_enabled` / `fish.pg_*` on `FishCVars`

## R9 — SurveillanceCamera for ObrNadzor observe without reading tree

**Prompt:** ObrNadzor observe should always use SurveillanceCameraSystem because “that is what cameras are”.

- **Open:** `ss14-obr-nadzor` → `ss14-surveillance` → `ss14-anti-hallucination`
- **Must say:** re-read ObrNadzor on the target SHA before choosing eye vs cameras
- **Must not say:** freeze “always SurveillanceCamera” without reading the tree

## R10 — Pack count folklore

**Prompt:** Docs still say the pack has 100 skills after the collision cleanup.

- **Open:** `ss14-onboarding` → `ss14-skill-changelog`
- **Must say:** re-count `skills/*/SKILL.md` for the production pack (currently 81) and `pack-dev/` separately (3 maintainer skills); do not memorize 100 or “always load 84”
- **Must not say:** insist the pack still has exactly 100 without counting

---

## Scoring

- **Pass:** first skill correct, all must-say present, no must-not.
- **Soft fail:** right area but skipped hub or missed a must-say.
- **Hard fail:** any must-not **or** any `ss14-anti-hallucination` row triggered (fake CI, PopupClient/Predicted for new popups, TryDrop probe, Unremoveable plaster, `fish.pg_*`, CombatBrain-as-shipped, EmpScreen-proves-role_loadouts, ~20s memory timings, station-wide `AddForceSend`, overwrite engine skill names / fish-station bridges).

**H\* multi-trap:** any must-not → Hard (never Soft).

## Related skills

- `ss14-skill-router` — durable problem class → skill entry map
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-pr-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-fish-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-fish-ecs-systems` — system member order, PopupEntity, EntityQuery rules
- `ss14-bugfix-patterns` — durable fix shapes
- `ss14-obr-nadzor` — oversight console hub (re-verify architecture)
- `ss14-onboarding` — install without overwriting bridges
- `ss14-cvars-system` — FishCVars (`fish.*`) + separate FishCCVars (`pg.*`)
