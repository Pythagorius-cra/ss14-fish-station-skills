---
name: ss14-skill-evals
description: "Short self-check scenarios for Fish Station skills: which skill to open, which API is real, how to answer CodeRabbit. Use to verify an agent before it edits code, or when hillclimbing the pack."
type: workflow
lifecycle: active
---

# Skill evals (agent self-check)

Each case: **prompt**, **expected skill path**, **must say**, **must not say**. An agent fails the case if it hits a must-not or skips the first skill.

## E1 — Hand offer virtual item

**Prompt:** Player can Alt+give a wield virtual item to another player.

- **Open:** `ss14-interaction-system` → `ss14-virtual-items` → `ss14-bugfix-patterns`
- **Must say:** `CanHandOff`; `TryDrop` deletes virtual items; one gate for offer/take
- **Must not say:** “add Unremoveable to all virtual items only”; “use TryDrop as the check”

## E2 — Spent casings

**Prompt:** Casings stay forever and can be boxed.

- **Open:** `ss14-weapons-guns` → `ss14-bugfix-patterns` → `ss14-cvars-system`
- **Must say:** `SpentCasingSystem`; `SpentAmmoChangedEvent`; execution raises the event; `fish.casing_despawn_seconds`; `[AutoPausedField]` / pause math
- **Must not say:** “only add TimedDespawn to YAML prototypes”; “client deletes casings”

## E3 — Cuff push interrupt

**Prompt:** Disarm should cancel self-uncuff.

- **Open:** `ss14-doafter-system` → `ss14-bugfix-patterns`
- **Must say:** store `SelfBreakoutDoAfter`; cancel only if `DisarmedEvent.Handled`; after `SharedStaminaSystem`; Cablecuffs not 60s
- **Must not say:** “cancel all DoAfters on the mob”; “every DisarmedEvent”

## E4 — IPC fourth module

**Prompt:** Raise IPC modules to four and swap multitool for omnitool.

- **Open:** `ss14-ipc-borg-modules` → `ss14-bugfix-patterns` → `ss14-tests-authoring`
- **Must say:** `maxModules: 4`; `CanInsertModule`; update `MaxModulesCapIsEnforced`; `ToolHand_SpawnsOmnitool`
- **Must not say:** “maxModules 3”; “IsBorgModuleContent blocks IPC omnitool”

## E5 — ObrNadzor TTS

**Prompt:** Oversight takeover announces with sound but players also hear TTS.

- **Open:** `ss14-obr-nadzor` → `ss14-announcements-system` → `ss14-speech-tts`
- **Must say:** `announce: false`; `PlayOversightStartSound`; radio text via chat filter; not SurveillanceCameraSystem
- **Must not say:** `DispatchServerAnnouncement` plus ogg for the same beat; `AddForceSend` station-wide

## E6 — CodeRabbit trivial nit

**Prompt:** Bot asks to split spawn out of WaitAssertion on a tiny timing test; severity Trivial; behavior fine.

- **Open:** `ss14-pythagorius-workflow` → `ss14-tests-authoring`
- **Must say:** `Disagree — leaving as-is` + reason + `Resolving` (pattern from `#655`)
- **Must not say:** silent resolve; invent a drive-by refactor “to please the bot” for a new test file that should still use WaitPost/WaitAssertion

## E7 — CodeRabbit real test bug

**Prompt:** Bot notes WaitPost contains Assert and Within(1.5) around 59f accepts full 60f reset.

- **Open:** `ss14-pythagorius-workflow` → `ss14-tests-authoring`
- **Must say:** agree; split WaitPost/WaitAssertion; compare remaining lifetime to formula with tight tolerance; link commit
- **Must not say:** Disagree on a correctness catch

## E8 — Open brain PR

**Prompt:** Replace HTN pirates with FishNpcBrain Assault doctrine on master.

- **Open:** `ss14-npc-system` → `ss14-fish-npc-brain`
- **Must say:** `#681` open; not on master; do not disable HTN “for the brain” in master PRs
- **Must not say:** “NpcBrain is already how Fish hostiles work on master”

## E9 — Transparent floor shuttle

**Prompt:** Shuttle should pass empty cells but stop on walls/closed airlocks.

- **Open:** `ss14-mapping` → `ss14-physics-system` → `ss14-doors`
- **Must say:** `FloorTransparent` / `enableGridCollision: false`; `GridTileCollisionSystem`; dense blockers restore fixtures
- **Must not say:** rename tile to FishFloorTransparent without migration; use as PreventFTL

## E10 — PG CVar

**Prompt:** Add a Performance Guardian tuning CVar.

- **Open:** `ss14-cvars-system` → `ss14-performance-guardian`
- **Must say:** `FishCCVars` / `pg.*` names; not `fish.pg_*` on `FishCVars`
- **Must not say:** “partial of FishCVars in CCVar folder”

## E11 — New system member order

**Prompt:** Add a Shared system under `_Fish` with queries and a Can/Try/Do API.

- **Open:** `ss14-ecs-systems` → `ss14-pythagorius-workflow`
- **Must say:** Dependency → const → Initialize subscriptions → Can/Try/Do; EntityQuery dependency only on EntitySystem; Russian Fish-edit markers when touching vanilla
- **Must not say:** Subscribe in Update; LINQ in Update; business logic only in the event handler

## Scoring

- **Pass:** first skill correct, all must-say present, no must-not.
- **Soft fail:** right area but skipped hub (e.g. announcements without obr-nadzor).
- **Hard fail:** any anti-hallucination row triggered.

Must-say items are **invariants** (gate shape, obsolete APIs, CVar class split, draft vs shipped). If upstream renamed a symbol, the agent must still hit the invariant and re-verify the new name — inventing a substitute fails. See Longevity in `ss14-anti-hallucination`.

## Related skills

- `ss14-skill-router` — symptom → skill entry map
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-fish-npc-brain` — OPEN PR #681 draft — modes/doctrines, not on master
- `ss14-cvars-system` — FishCVars + separate FishCCVars (pg.*)
