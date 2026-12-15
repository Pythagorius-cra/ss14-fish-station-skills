---
name: ss14-anti-hallucination
description: "Known false claims about Fish Station that agents must not invent: fake CI names, wrong casing APIs, open PRs as shipped, obsolete popups, wrong PG CVar names. Use before asserting a fact you did not read in a skill or in upstream."
type: knowledge
lifecycle: active
---

# Anti-hallucination (do not invent these)

If a claim below appears in a plan or PR text, **delete it** and open the skill that states the real fact.

## CI and process

| False | True |
| --- | --- |
| Workflows named `Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, `Fish Integration Gate` | Real PR gates include `Build & Test Debug`, `YAML Linter`, `Validate Changelog`, CodeRabbit status, `PR: Automatic Draft Management`. Table: `ss14-pr-workflow`. |
| Default branch `main` on fish-station | Default branch is **`master`**. |
| Auto-draft label is `needs-work` / `draft-required` | Exact label: `🍄 автодрафт: нужны исправления`. |
| Silently resolve CodeRabbit after a no-op | Either commit + reply, or `Disagree — leaving as-is` + `Resolving` (`ss14-pythagorius-workflow`). |

## Hands / casings / cuffs / IPC

| False | True |
| --- | --- |
| Spent casings are “just `TimedDespawn` on the prototype” | `SpentCasingSystem` + events + pause-safe `SpentAt`; timer armed **outside** containers. `ss14-bugfix-patterns`, `ss14-weapons-guns`. |
| `TryDrop` is a valid “can hand off?” probe | Virtual items: TryDrop succeeds and **deletes**. Use `CanHandOff`. |
| Borg module tools are `UnremoveableComponent` | They often are not; `IsBorgModuleContent` is the check. |
| All handcuffs break out in 60s | Default component `60f`; Cablecuffs/Zipties `3`; cult `15`; Abductor `30`. |
| Push always cancels uncuff | Only when `DisarmedEvent.Handled` after stamina; helper uncuff is not `SelfBreakoutDoAfter`. |
| IPC `maxModules` is 3 | **4** on master after `#694`. |
| `FishIpcModuleToolHand` still spawns Multitool | Omnitool; test `ToolHand_SpawnsOmnitool`. |

## ObrNadzor / audio

| False | True |
| --- | --- |
| Nadzor uses `SurveillanceCameraSystem` for the takeover eye | Separate eye/session comps. `ss14-obr-nadzor`. |
| Takeover should `DispatchServerAnnouncement` + play ogg | Sound via PlayGlobal; alert `announce: false`; radio text yourself — avoids TTS. |
| `AddForceSend` the whole station for the eye | Never. `ss14-pvs-system`. |

## NPC / open PRs

| False | True |
| --- | --- |
| `FishNpcBrain` is how master hostiles fight | **OPEN `#681`**. Master is HTN. `ss14-npc-system`, draft `ss14-fish-npc-brain`. |
| ERT/NukeOps IPC role module loadouts / sealed syndicate battery are on master | **OPEN `#683`**. EmpScreen **module prototype** exists; auto-grant does not. Draft `ss14-fish-ipc-role-modules`. |
| `#734` changed APC behavior | Closed without merge; last diff was ghost/suicide related, not APC. |

## APIs and CVars

| False | True |
| --- | --- |
| New popups should use `PopupClient` / `PopupPredicted` | Obsolete. Use `PopupEntity`. |
| Performance Guardian CVars are `fish.pg_*` on `FishCVars` | Separate class **`FishCCVars`**, names **`pg.enabled`**, `pg.sample_interval_seconds`, … `ss14-cvars-system`. |
| `EntityQuery<T>` `[Dependency]` on HTN operators / UI controls | Only inside `EntitySystem`. Others use `IEntityManager`. |
| Assert inside `WaitPost` for new tests | Mutations `WaitPost`, asserts `WaitAssertion`. `#655` decline is not a license for new tests. |

## Localization / prototypes

| False | True |
| --- | --- |
| Entity YAML `name:` is the FTL key | English fallback in YAML; FTL uses `ent-` keys / tile loc ids as documented in `ss14-yaml-prototypes` / `ss14-localization`. |
| New Fish entities skip `suffix: Fish` | Ids `Fish…`, YAML `suffix: Fish`, locale `.suffix = Fish` both cultures. |
| `FloorTransparent` is the naming template for new entities | Legacy tile id **without** `Fish` prefix — do not copy for new entities. |

## Longevity (still true in a year)

Skills in this pack must age well. Prefer rules that survive refactors over trivia that rots in months.

1. Teach **invariants and decision procedures** (one `Can*` gate, server authority for despawn, pause-safe timestamps, `PopupEntity`, `FishCVars` vs `FishCCVars`).
2. When you name a type, method, or CVar, also give a **re-verify path** (file under `Content.*` / `_Fish`, or a search cue) so an agent can re-check after renames.
3. Separate **timeless rule** from **current snapshot**. Open PRs (`#681`, `#683`) stay marked draft until master has them.
4. Do not pin advice to temporary CodeRabbit wording, exact CI job renames you have not re-checked, or line numbers.
5. Before coding from a skill: open upstream and confirm the cited symbol still exists. If it does not, search the skill’s Source of truth paths — do not invent a replacement name.

## When unsure

1. `ss14-skill-router` by symptom.
2. Read the skill’s Source of truth paths in upstream.
3. If still unsure, say you verified against master — do not guess a method name.

## Related skills

- `ss14-skill-router` — symptom → skill entry map
- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-cvars-system` — FishCVars + separate FishCCVars (pg.*)
- `ss14-npc-system` — HTN on master; FishNpcBrain #681 open
- `ss14-obr-nadzor` — oversight console hub (#627)
