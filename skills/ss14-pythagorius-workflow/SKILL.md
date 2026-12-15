---
name: ss14-pythagorius-workflow
description: "How Pythagorius-cra designs Fish Station fixes, writes PRs, and answers CodeRabbit — including agree/decline reply templates through Resolving. Use when implementing a bugfix, drafting a PR body, or closing a review thread the way this author does."
type: workflow
lifecycle: active
---

# Pythagorius workflow (code, PRs, CodeRabbit)

This skill is the house style of `Pythagorius-cra` on `makura-games/fish-station`. Prefer it over generic “nice PR” advice when the change sits next to their merged work (`#687`, `#686`, `#654`, `#694`, `#627`, `#318`, and the declined nit on `#655`).

For CI names, fork markers, and the auto-draft label, also read `ss14-pr-workflow`. For the concrete fix shapes, read `ss14-bugfix-patterns`. For `WaitPost` / `WaitAssertion`, read `ss14-tests-authoring`.

### Longevity of this style

The PR examples above are **illustrations**, not a closed catalog. Keep the **shape**: one player failure → one engine lie → one `Can*` / one partial / one event → tests that lock the contract → CodeRabbit agree with a commit or decline with `Disagree — leaving as-is` + `Resolving`. New bugs a year from now should still fit that shape; re-check symbol names in upstream before copying an old API string.

## How a problem is framed

Start from the player-visible failure, then name the engine lie that caused it. Do not start from “add a feature flag”.

| PR | Failure in one line | Engine lie |
| --- | --- | --- |
| `#687` | Alt+LMB could hand off things that must stay put | `TryDrop` on `VirtualItem` returns success and deletes; borg module hands are not `Unremoveable` |
| `#686` | Spent casings carpet the station all round | No single spent-casing owner; execution never called `SetCartridgeSpent` |
| `#654` | Push did not stop self-uncuff; breakout was 15s | `DisarmedEvent` without `Handled`; helper uncuff shared no id |
| `#694` | IPC only had 3 module slots; tool hand still said multitool | Cap and locale/test names drifted from YAML |
| `#627` | Oversight needed cams + session control without breaking AI/TTS | Alert API with `announce: true` starts TTS and fights the custom sound |

Write the PR body in that order. Merged Fish PRs use Russian sections, not an English essay:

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

Shorter PRs (`#694`) use «Краткое описание» plus changelog. Invisible eng work may drop `:cl:`; player-facing tweaks keep the template from `ss14-pr-workflow`.

Changelog lines talk to players. Bad: «добавил CanHandOff». Good: «больше нельзя передать виртуальный предмет или инструмент из модуля борга».

## Design moves that recur

1. **One gate, every entry point.** `CanHandOff` is called from `CanOffer`, `CanTake`, and again inside `DoTake` right before `TryDrop`. `CanInsertModule` is the same idea for IPC. Do not grow a second “can transfer” helper.
2. **`_Fish` partial, vanilla namespace kept.** Cuff interrupt lives in `SharedCuffableSystem.Fish.cs` under `namespace Content.Shared.Cuffs`. Borg offer helper keeps `Content.Shared.Silicons.Borgs` and silences `IDE0130` with a comment. New standalone systems get a `_Fish` namespace (`HandOfferSystem`, `SpentCasingSystem`).
3. **Raise the event the subscriber already listens to.** Execution sets `Spent` itself, then raises `SpentAmmoChangedEvent`, because it never entered `SetCartridgeSpent`.
4. **Subscribe `after:` when order is the bug.** Cuff interrupt uses `after: [typeof(SharedStaminaSystem)]` and bails unless `DisarmedEvent.Handled`.
5. **Pause-safe time.** Lifetimes that must survive admin pause use `[AutoPausedField]` plus current `GetPauseTime` in the age math — same idea as `ExpireIdCardComponent.ExpireTime`. A one-shot snapshot of pause time at mark is wrong: unpause zeroes it and idle time re-enters elapsed.
6. **Server owns mutation.** `_net.IsServer` / bail on `_net.IsClient` for despawn arming and for cancel-with-admin-log. Popups are `PopupEntity`, not obsolete `PopupClient` / `PopupPredicted`.
7. **Split large Fish systems into partials by verb.** ObrNadzor is `ObrNadzorSystem.cs` + `.Blackout` + `.Observe` + `.Takeover`. Do not dump blackout timers into the BUI file.
8. **XML / marker comments in Russian** when explaining *why*. Markers stay `Fish-edit` / `Fish-start` / `Fish-end` with ` - ` and a Russian reason.
9. **Prototype ids `Fish…`, `suffix: Fish`, locale `.suffix = Fish` in en-US and ru-RU together.** If YAML English fallback names change (omnitool), update both locales and the test name in the same push.
10. **Map / station placement is optional.** `#627` ships the console prototype and lets mappers place `FishComputerObrNadzor`. Do not force a map diff for a tool that stations opt into.

## Tests the way these PRs lock contracts

- One method = one contract (`SuccessfulPush_InterruptsSelfBreakoutDoAfter`, not `TestCuffs`).
- Mutations in `WaitPost`, asserts in `WaitAssertion`. Read-only probes like `CanPickupAnyHand` may stay in the assertion.
- Capture bools from mutating calls (`containers.Insert`) into locals inside `WaitPost`, assert those locals later (`#694`).
- Timing asserts compare against the *formula* (`DespawnSeconds - age`), with a tight tick tolerance (`0.15s`), not a wide window around a magic `59f` that still accepts a full reset.
- When CodeRabbit is wrong about house style, decline explicitly (`#655`). Do not “fix” a nit and do not silently resolve.

Filter locally with the class name:

```powershell
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --configuration DebugOpt --no-build --filter "FullyQualifiedName~SpentCasingTest"
```

## CodeRabbit: when to agree, when to refuse

CodeRabbit on this fork is assertive, Russian, and fails the commit status while threads stay open. The label `🍄 автодрафт: нужны исправления` from `makura-auto-draft[bot]` follows open threads / red checks. Closing threads the Pythagorius way is part of unblocking merge. Full CI table: `ss14-pr-workflow`.

### Agree — real bug or real test smell

Reply in Russian (or bilingual if the thread mixed), say what you changed, and paste the commit URL or short sha.

Templates taken from real threads:

**Split WaitPost / WaitAssertion (`#686`):**

```text
Согласен. Спавн, выстрел и TryPickupAnyHand стоят в WaitPost, проверки состояния — в WaitAssertion. CanPickupAnyHand оставлен в проверке: он не меняет состояние.

https://github.com/makura-games/fish-station/pull/686/commits/<sha>
```

**Tighten a timing assert (`#686`):**

```text
Согласен. Within(1.5) от 59 пропускал lifetime == 60. Срок теперь сравнивается с DespawnSeconds минус возраст гильзы, допуск 0.15 с (несколько тиков при 30 Гц). После секунды ожидания возраст больше допуска, полный сброс не проходит.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

**Pause-safe lifetime (`#686`) — teach the bot the model:**

```text
Срок действительно не должен включать паузу. Снимок GetPauseTime для этого не годится: при снятии паузы он обнуляется, и простой снова попадает в elapsed. SpentAt помечен AutoPausedField и сдвигается на EntityUnpausedEvent, текущая пауза вычитается в расчёте — тот же приём, что ExpireTime у ExpireIdCardComponent.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

**Cap / contract test drift (`#694`):**

```text
Поправил в <sha>: при трёх модулях CanInsertModule пускает четвёртый (<proto>), после установки четырёх пятый (<other proto>, не дублирует установленные и не конфликтует по группе) отклоняется. Итоговая проверка — ModuleCount == 4.
```

**Out-of-diff locale / rename caught by CI (`#694` issue comment):**

```text
@coderabbitai замечание вне диффа про <path> поправил в <sha>: <what changed in en-US, ru-RU, and the test>. Это и был единственный упавший тест в shard N.
```

### Decline — nit, style preference, or false positive

Use the exact shape from `#655` when you will not change code:

```text
Disagree — leaving as-is.

This is a Trivial/nitpick style preference, not a correctness issue. <one sentence why the existing pattern is intentional>.

Resolving.
```

Rules for declines:

- Say **Disagree** and **Resolving** in the thread. Do not only click resolve in the UI.
- Name the severity if the bot marked it Trivial.
- Do not invent a micro-refactor to “please” the bot when the pool skill already allows the pattern for that file.
- New tests still follow `WaitPost` / `WaitAssertion`. `#655` is permission to leave an *existing* tightly coupled assert, not a license for new spaghetti.

### Progress notes on long PRs

`#627` used short issue comments while iterating:

```text
Update: зелёный глаз надзора; при takeover только текстовое объявление на всю станцию без TTS и без звука; guard от второй сессии и сброс выбора маяка при закрытии UI.
```

Ping `@coderabbitai review` after a meaningful push. Typo `rewiew` happened once on `#686`; prefer `review`.

## What “done” means before asking a human

- [ ] One gate / one event / one partial — no parallel half-checks.
- [ ] Integration test method names match the contracts in the PR body.
- [ ] Every open CodeRabbit thread has either a commit link or an explicit Disagree + Resolving.
- [ ] Label `🍄 автодрафт: нужны исправления` is gone.
- [ ] Open PRs (`#681` brain, `#683` role IPC grants, …) are not described as shipped in skills or in the new PR text.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-prediction-system` — IGameTiming, obsolete popups, predicted side effects
- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds
- `ss14-localization` — en-US + ru-RU, .suffix = Fish
