---
name: ss14-anti-hallucination
description: "Known false claims about Fish Station that agents must not invent: fake CI names, wrong casing APIs, open PRs as shipped, obsolete popups, wrong PG CVar names. Use before asserting a fact you did not read in a skill or in upstream."
type: knowledge
lifecycle: active
---

# Anti-hallucination (do not invent these)

If a claim below appears in a plan or PR text, **delete it** and open the skill that states the real fact — or re-verify in upstream before asserting.

## Decision procedure (timeless)

1. Prefer a skill’s **invariant** over a remembered number, PR anecdote, or CI nickname.
2. Before naming a workflow, method, CVar, or prototype field: open the path (or search cue) in `makura-games/fish-station` `master`.
3. Open PRs (`#681`, `#683`, …) are **not** shipped. Say “OPEN / draft” or omit.
4. If still unsure: say what you could not verify — do not guess a symbol name.

## CI and process

| False | True / how to re-verify |
| --- | --- |
| Workflows named `Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, `Fish Integration Gate` | Invented. List real names: `rg '^name:' .github/workflows/*.yml`. Common PR gates historically include `Build & Test Debug`, `YAML Linter`, `Validate Changelog`, CodeRabbit, `PR: Automatic Draft Management` — confirm in that listing, do not memorize a closed set. Table + procedure: `ss14-pr-workflow`. |
| Default branch `main` on fish-station | Default branch is **`master`**. Re-check: repo Settings / `git remote show origin`. |
| Auto-draft label is `needs-work` / `draft-required` | Exact string lives in `Tools/_sunrise/auto_draft/config.toml` under `[label] name`. Historically `🍄 автодрафт: нужны исправления`. |
| Silently resolve CodeRabbit after a no-op | Either commit + reply, or explicit `Disagree — leaving as-is` + `Resolving` (`ss14-pythagorius-workflow`). |

## Hands / casings / cuffs / IPC

| False | True / how to re-verify |
| --- | --- |
| Spent casings are “just `TimedDespawn` on the prototype” | Server `SpentCasingSystem` + events + pause-safe `SpentAt`; timer armed **outside** containers. Search: `MarkSpent` under `Content.Shared/_Fish/Weapons/Casings/`. |
| `TryDrop` is a valid “can hand off?” probe | Virtual items: `TryDrop` succeeds and **deletes**. Gate is `CanHandOff`. Search that name in `HandOfferSystem.cs`. |
| Borg module tools are `UnremoveableComponent` | Often not; check is `IsBorgModuleContent` in `SharedBorgSystem.HandOffer.cs`. |
| All handcuffs break out in 60s | Component default can be 60; prototypes override `breakoutTime`. Re-verify: `BreakoutTime` on `HandcuffComponent` + `rg breakoutTime Resources/Prototypes -g '*cuff*'`. |
| Push always cancels uncuff | Only when `DisarmedEvent.Handled` after stamina; helper uncuff is not `SelfBreakoutDoAfter`. Path: `SharedCuffableSystem.Fish.cs`. |
| IPC `maxModules` is 3 | Read `maxModules` on `FishIpcModuleHost` in `Resources/Prototypes/_Fish/Ipc/ipc.yml` (historically 4 after merged `#694`). |
| `FishIpcModuleToolHand` still spawns Multitool | Read `toolPrototype` on that id in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` (historically `Omnitool`). |

## ObrNadzor / audio

| False | True / how to re-verify |
| --- | --- |
| Nadzor uses `SurveillanceCameraSystem` for the takeover eye | Separate eye/session comps under `Content.Server/_Fish/ObrNadzor/` / `Content.Shared/_Fish/ObrNadzor/`. |
| Takeover should `DispatchServerAnnouncement` + play ogg | Sound via `PlayGlobal`; alert with `announce: false`; radio text yourself — avoids TTS. Search `announce:` / `PlayGlobal` in ObrNadzor Blackout partial. |
| `AddForceSend` the whole station for the eye | Never. `ss14-pvs-system`. |

## NPC / open PRs

| False | True / how to re-verify |
| --- | --- |
| `FishNpcBrain` is how master hostiles fight | **OPEN `#681`** until merged. Master combat AI is HTN (`Content.Server/NPC/HTN/`). Confirm absence: `rg FishNpcBrain Content.Shared Content.Server` on `master`. Draft skill: `ss14-fish-npc-brain`. |
| ERT/NukeOps IPC **role loadout prototypes** / sealed syndicate battery are on master | **OPEN `#683`**. EmpScreen **module** prototype and basic job HUD grants may already exist — that is not the sealed-battery / ERT-NukeOps loadout story. Draft: `ss14-fish-ipc-role-modules`. |
| `#734` changed APC behavior | Closed without merge; last files were ghost/suicide related. Re-check PR files before citing. |

## APIs and CVars

| False | True / how to re-verify |
| --- | --- |
| New popups should use `PopupClient` / `PopupPredicted` | Obsolete. Use `PopupEntity` (and non-obsolete coordinate/cursor variants). Confirm: `[Obsolete]` on `Content.Shared/Popups/SharedPopupSystem.cs`. |
| Performance Guardian CVars are `fish.pg_*` on `FishCVars` | Separate class **`FishCCVars`**, config prefix **`pg.`**. Paths: `Content.Shared/_Fish/PerformanceGuardian/FishCCVars*.cs` vs `Content.Shared/_Fish/CCVars/FishCVars.cs` (`fish.*`). |
| `EntityQuery<T>` `[Dependency]` on HTN operators / UI controls | Only inside `EntitySystem`. Others use `IEntityManager`. |
| Assert inside `WaitPost` for new tests | Mutations `WaitPost`, asserts `WaitAssertion`. A declined nit on an old PR is not a license for new tests. |

## Localization / prototypes

| False | True / how to re-verify |
| --- | --- |
| Entity YAML `name:` is the FTL key | English fallback in YAML; FTL uses `ent-` keys / tile loc ids — see `ss14-yaml-prototypes` / `ss14-localization`. |
| New Fish entities skip `suffix: Fish` | Ids `Fish…`, YAML `suffix: Fish`, locale `.suffix = Fish` both cultures — unless documenting a known legacy exception. |
| `FloorTransparent` is the naming template for new entities | Legacy tile id **without** `Fish` prefix — do not copy. Path: `Resources/Prototypes/_Fish/Tiles/transparent.yml`. |

## Longevity (still true in a year)

Skills in this pack must age well. Prefer rules that survive refactors over trivia that rots in months.

1. Teach **invariants and decision procedures** (one `Can*` gate, server authority for despawn, pause-safe timestamps, `PopupEntity`, `FishCVars` vs `FishCCVars`).
2. When you name a type, method, or CVar, also give a **re-verify path** (file under `Content.*` / `_Fish`, or a search cue) so an agent can re-check after renames.
3. Separate **timeless rule** from **current snapshot**. Open PRs (`#681`, `#683`) stay marked draft until master has them.
4. Do not pin advice to temporary CodeRabbit wording, exact CI job renames you have not re-checked, or line numbers.
5. Before coding from a skill: open upstream and confirm the cited symbol still exists. If it does not, search the skill’s Source of truth paths — do not invent a replacement name.

## When unsure

1. `ss14-skill-router` by symptom.
2. Read the skill’s Source of truth / re-verify cues in upstream.
3. If still unsure, say you verified against `master` (or could not) — do not guess a method name.

## Related skills

- `ss14-skill-router` — symptom → skill entry map
- `ss14-skill-evals` — E1–E11 + hard multi-trap H1–H12 (must-not ↔ rows in this file)
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-cvars-system` — FishCVars + separate FishCCVars (pg.*)
- `ss14-npc-system` — HTN on master; FishNpcBrain #681 open
- `ss14-obr-nadzor` — oversight console hub (#627)
