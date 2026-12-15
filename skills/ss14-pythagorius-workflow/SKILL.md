---
name: ss14-pythagorius-workflow
description: "Optional author style: how Pythagorius-cra designs Fish Station fixes, sections a PR, and answers CodeRabbit. Not the official fish/sunrise PR template (that stays ss14-pr-workflow: short description plus :cl:). Use only when the author or maintainer wants this style."
type: workflow
lifecycle: active
---

# Pythagorius workflow (code, PRs, CodeRabbit)

> **Author style, not the default fish/sunrise PR body.** This file is how **one contributor** (`Pythagorius-cra`) prefers to design fixes, section a PR, and answer CodeRabbit. It is **not** the official pull-request template and **not** the only acceptable PR format. Do not tell an agent to use only this shape. The official player changelog and short description stay required: about «Краткое описание» plus a `:cl:` block, per `ss14-pr-workflow` and the game repo `CONTRIBUTING` / `.github/PULL_REQUEST_TEMPLATE.md`. Use the sections below only when the author or maintainer wants this style.

Notes for work that sits next to that contributor’s merged PRs. For any game-repo PR, open **`ss14-pr-workflow` first** (CI names, fork markers, changelog, auto-draft label, `master`). For concrete fix shapes: `ss14-bugfix-patterns`. For `WaitPost` / `WaitAssertion`: `ss14-tests-authoring`.

## Timeless framing

Design goal for this author style (the pack is new; re-verify, do not treat age as proof): one player failure → one engine lie → one `Can*` / one partial / one event → tests that lock the contract → CodeRabbit agree with a commit or decline with `Disagree — leaving as-is` + `Resolving`. PR numbers below are exemplars, not a closed catalog — re-check symbol names in upstream before copying an old API string.

Start from the **player-visible failure**, then name the **engine lie** that caused it. Do not start from “add a feature flag”.

| Failure class | Engine lie (pattern) |
| --- | --- |
| Alt+LMB hands off forbidden items | `TryDrop` on virtual items returns success and deletes; borg module hands are not always `Unremoveable` |
| Spent casings carpet the station | No single spent-casing owner; some fire paths never raise the spent event |
| Push does not stop self-uncuff | `DisarmedEvent` without `Handled`; helper uncuff not tracked as self-breakout |
| Cap / locale / test drift | YAML, locale, and test names disagree |
| Oversight takeover double-talks / TTS | Alert API with `announce: true` fights custom audio |

Merged examples of those shapes historically include `#687`, `#686`, `#654`, `#694`, `#627` — cite them as exemplars, not as living CI requirements. Re-open the PR only when you need the diff.

Optional Russian section body **when this author style was requested** (not the default template):

```markdown
## Коротко
<what the player could do wrong, or what is missing>

## Что было
<which checks existed and why they failed>

## Что сделал
<one gate / one partial / one event raise — the shape, not a file dump>

## Тесты
<class name, N/N, what contracts they lock>
```

The default fish/sunrise body stays «Краткое описание» plus the player changelog. Invisible eng work may drop `:cl:` only as `ss14-pr-workflow` allows; player-facing tweaks keep that template. Do not swap it for the sections above unless this author style was requested.

Changelog lines talk to players. Bad: «добавил CanHandOff». Good: «больше нельзя передать виртуальный предмет или инструмент из модуля борга».

## Design moves that recur (invariants)

1. **One gate, every entry point.** Example: `CanHandOff` from `CanOffer`, `CanTake`, and again inside `DoTake` before `TryDrop`. Same idea: `CanInsertModule` for IPC. Do not grow a second parallel “can transfer” helper.
2. **`_Fish` partial, vanilla namespace kept** when extending vanilla types. Standalone Fish systems get a `_Fish` namespace.
3. **Raise the event the subscriber already listens to** when a vanilla path mutates state without going through the usual setter.
4. **Subscribe `after:` when order is the bug** (e.g. after stamina, only if `Handled`).
5. **Pause-safe time.** Lifetimes that must survive admin pause: `[AutoPausedField]` + current `GetPauseTime` in age math. A one-shot pause snapshot at mark is wrong: unpause zeroes it and idle time re-enters elapsed.
6. **Server owns mutation.** `_net.IsServer` / bail on `_net.IsClient` for despawn arming and cancel-with-admin-log. Popups: `PopupEntity`, not obsolete wrappers.
7. **Split large Fish systems into partials by verb** (observe / takeover / blackout). Do not dump timers into the BUI file.
8. **XML / marker comments in Russian** for *why*. Markers stay `Fish-edit` / `Fish-start` / `Fish-end` with ` - ` + Russian reason.
9. **Prototype ids `Fish…`, `suffix: Fish`, locale `.suffix = Fish` in both cultures together.**
10. **Map placement is optional** for tools stations opt into — ship the prototype; do not force a map diff unless asked.

## Tests that lock contracts

- One method = one contract (`SuccessfulPush_InterruptsSelfBreakoutDoAfter`, not `TestCuffs`).
- Mutations in `WaitPost`, asserts in `WaitAssertion`. Read-only probes may stay in the assertion.
- Capture bools from mutating calls into locals inside `WaitPost`, assert those locals later.
- Timing asserts compare against the **formula** (configured lifetime minus age), with a tight tick tolerance — not a wide window around a magic near-full value that still accepts a full reset.
- When CodeRabbit is wrong about house style, decline explicitly. Do not “fix” a nit and do not silently resolve.

```powershell
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --configuration DebugOpt --no-build --filter "FullyQualifiedName~SpentCasingTest"
```

## CodeRabbit: when to agree, when to refuse

CodeRabbit on this fork is assertive, Russian-oriented, and fails the commit status while threads stay open. Auto-draft label string: re-read `Tools/_sunrise/auto_draft/config.toml`. Closing threads the Pythagorius way unblocks merge. Full CI procedure: `ss14-pr-workflow`.

### Agree — real bug or real test smell

Reply (Russian or bilingual), say what changed, paste commit URL or short sha.

**Templates** (shape matters more than the historical PR number):

**Split WaitPost / WaitAssertion:**

```text
Согласен. Спавн и мутации — в WaitPost, проверки состояния — в WaitAssertion. Read-only Can* оставлен в проверке: он не меняет состояние.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

**Tighten a timing assert:**

```text
Согласен. Широкий Within вокруг «почти полного» lifetime пропускал полный сброс. Срок сравнивается с DespawnSeconds минус возраст, допуск в несколько тиков. После ожидания полный сброс не проходит.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

**Pause-safe lifetime:**

```text
Срок не должен включать паузу. Снимок GetPauseTime для этого не годится: при снятии паузы он обнуляется. SpentAt — AutoPausedField; текущая пауза вычитается в расчёте — как ExpireTime у ExpireIdCardComponent.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

**Cap / contract test drift:**

```text
Поправил в <sha>: при N модулях CanInsertModule пускает (N+1)-й (<proto>), после установки капа следующий (<other>) отклоняется. Итоговая проверка — ModuleCount == cap.
```

**Out-of-diff locale / rename caught by CI:**

```text
@coderabbitai замечание вне диффа про <path> поправил в <sha>: <en-US, ru-RU, test>. Это был упавший тест в shard N.
```

### Decline — nit, style preference, or false positive

Exact shape when you will not change code:

```text
Disagree — leaving as-is.

This is a Trivial/nitpick style preference, not a correctness issue. <one sentence why the existing pattern is intentional>.

Resolving.
```

Rules:

- Say **Disagree** and **Resolving** in the thread. Do not only click resolve in the UI.
- Name severity if the bot marked Trivial.
- Do not invent a micro-refactor to please the bot when the pool skill already allows the pattern.
- New tests still follow `WaitPost` / `WaitAssertion`. Declining a nit on an old tightly coupled assert is not a license for new spaghetti.

### Progress notes on long PRs

Short issue comments while iterating are fine. Ping `@coderabbitai review` after a meaningful push (spell `review` correctly).

## What “done” means before asking a human

- [ ] One gate / one event / one partial — no parallel half-checks.
- [ ] Integration test method names match the contracts in the PR body.
- [ ] Every open CodeRabbit thread has either a commit link or an explicit Disagree + Resolving.
- [ ] Auto-draft label from `config.toml` is gone.
- [ ] Open PRs (`#681` brain, `#683` role IPC grants, …) are not described as shipped in skills or in the new PR text.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-ipc-borg-modules` — FishIpcModuleHost vs BorgModule
- `ss14-obr-nadzor` — oversight console hub
- `ss14-prediction-system` — IGameTiming, obsolete popups, predicted side effects
- `ss14-cvars-system` — FishCVars + FishCCVars
- `ss14-localization` — en-US + ru-RU, .suffix = Fish
