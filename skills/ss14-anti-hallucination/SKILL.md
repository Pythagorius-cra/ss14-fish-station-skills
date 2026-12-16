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
3. Open / unmerged PRs are **not** shipped. Say “OPEN / draft” or omit. Do not keep draft skills in this pack for unmerged work.
4. If still unsure: say what you could not verify — do not guess a symbol name.

## CI and process

| False | True / how to re-verify |
| --- | --- |
| Workflows named `Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, `Fish Integration Gate` | Invented. List real names: `rg '^name:' .github/workflows/*.yml`. Common PR gates historically include `Build & Test Debug`, `YAML Linter`, `Validate Changelog`, CodeRabbit, `PR: Automatic Draft Management` — confirm in that listing, do not memorize a closed set. Table + procedure: `ss14-pr-workflow`. |
| Default branch `main` on fish-station | Default branch is **`master`**. Re-check: repo Settings / `git remote show origin`. |
| Auto-draft label is `needs-work` / `draft-required` | Exact string lives in `Tools/_sunrise/auto_draft/config.toml` under `[label] name`. Historically `🍄 автодрафт: нужны исправления`. |
| Silently resolve CodeRabbit after a no-op | Either commit + reply, or explicit `Disagree — leaving as-is` + `Resolving` (`ss14-pr-workflow`). |

## Hands / casings / cuffs / IPC

| False | True / how to re-verify |
| --- | --- |
| Spent casings are “just `TimedDespawn` on the prototype” | Server `SpentCasingSystem` + events + pause-safe `SpentAt`; timer armed **outside** containers. Search: `MarkSpent` under `Content.Shared/_Fish/Weapons/Casings/`. |
| `TryDrop` is a valid “can hand off?” probe | Virtual items: `TryDrop` succeeds and **deletes**. Gate is `CanHandOff`. Search that name in `HandOfferSystem.cs`. |
| Borg module tools are `UnremoveableComponent` | Often not; check is `IsBorgModuleContent` in `SharedBorgSystem.HandOffer.cs`. |
| All handcuffs break out in 60s | Component default can be 60; prototypes override `breakoutTime`. Re-verify: `BreakoutTime` on `HandcuffComponent` + `rg breakoutTime Resources/Prototypes -g '*cuff*'`. |
| Push always cancels uncuff | Only when `DisarmedEvent.Handled` after stamina; helper uncuff is not `SelfBreakoutDoAfter`. Path: `SharedCuffableSystem.Fish.cs`. |
| IPC `maxModules` is 3 | Read `maxModules` on `FishIpcModuleHost` in `Resources/Prototypes/_Fish/Ipc/ipc.yml`. |
| `FishIpcModuleToolHand` still spawns Multitool | Read `toolPrototype` on that id in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml`. |
| EmpScreen module / basic job HUD grants prove ERT·NukeOps sealed-battery **role_loadouts** are on master | Those are different stories. Confirm sealed-battery / `role_loadouts` paths on `master` (or `gh pr view` for open work) before claiming shipped. |

## ObrNadzor / audio

| False | True / how to re-verify |
| --- | --- |
| “ObrNadzor always uses eye comps and never cameras” (or the reverse) | **Re-read** `Content.Server/_Fish/ObrNadzor/` + `Content.Shared/_Fish/ObrNadzor/` on the target SHA. Architecture can change; do not freeze an old design into a plan. |
| Takeover should `DispatchServerAnnouncement` + play ogg for the same beat without checking TTS | Confirm the intentional split: custom sound vs alert `announce` / `playSound` flags vs radio text. Search those symbols under ObrNadzor. |
| `AddForceSend` the whole station for observe | Never. Force-send is a targeted PVS override, not a station-wide observe tool. |
| Blackout / oversight delay is “~20s” from memory | Read DataFields on the console component (historically `BlackoutDuration` / `OversightDelay`). |

## NPC / open work

| False | True / how to re-verify |
| --- | --- |
| `FishCombatBrain` is how master hostiles fight | Confirm with `rg FishCombatBrain Content.Shared Content.Server` on `master`. Until that lands, master combat AI is HTN (`Content.Server/NPC/HTN/`). |
| An open PR’s files are already on master | `gh pr view <n> --json state,mergedAt` and path existence on `master`. |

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
| Entity YAML `name:` is the FTL key | English fallback in YAML; FTL uses `ent-` keys / tile loc ids. Re-check fish-station `.agents/skills` for localization / prototypes if present. |
| New Fish entities skip `suffix: Fish` | Ids `Fish…`, YAML `suffix: Fish`, locale `.suffix = Fish` both cultures — unless documenting a known legacy exception. |
| `FloorTransparent` is the naming template for new entities | Legacy tile id **without** `Fish` prefix — do not copy. Path: `Resources/Prototypes/_Fish/Tiles/transparent.yml`. |

## Longevity (still true in a year)

Skills in this pack must age well. Prefer rules that survive refactors over trivia that rots in months.

1. Teach **invariants and decision procedures** (one `Can*` gate, server authority for despawn, pause-safe timestamps, `PopupEntity`, `FishCVars` vs `FishCCVars`).
2. When you name a type, method, or CVar, also give a **re-verify path** (file under `Content.*` / `_Fish`, or a search cue) so an agent can re-check after renames.
3. Separate **timeless rule** from **current snapshot**. Do not hard-bind skill MUST rules to a single historical PR’s architecture.
4. Do not pin advice to temporary CodeRabbit wording, exact CI job renames you have not re-checked, or line numbers.
5. Before coding from a skill: open upstream and confirm the cited symbol still exists. If it does not, search the skill’s Source of truth paths — do not invent a replacement name.

## When unsure

1. `ss14-skill-router` by symptom.
2. Read the skill’s Source of truth / re-verify cues in upstream.
3. If still unsure, say you verified against `master` (or could not) — do not guess a method name.

## Related skills


- `ss14-skill-router` — symptom → skill entry map
- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-pr-workflow` — master PRs, CI names, changelog, CodeRabbit replies
- `ss14-cvars-system` — FishCVars + separate FishCCVars (pg.*)
- `ss14-obr-nadzor` — oversight console hub (re-verify architecture)
- `ss14-bugfix-patterns` — durable fix shapes (not ticket folklore)
