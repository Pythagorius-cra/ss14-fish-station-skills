---
name: ss14-pr-workflow
description: "Fish Station pull requests against master: fork markers, changelog, YAML linter, Build & Test Debug, CodeRabbit, and the auto-draft label. Use when opening a PR, resolving review threads, or rebasing onto makura-games/fish-station."
type: workflow
lifecycle: active
---

# Fish Station PR workflow

Fish Station lives in `makura-games/fish-station`. The default branch is `master`, not `main`. Fork-specific work goes in `_Fish`. Vanilla edits stay minimal and carry the Fish marker text from `.agents/rules/ss14-codebase-prefix-detection.md`.

For how Pythagorius-cra writes the Russian PR body, picks one `Can*` gate, and answers CodeRabbit (agree with commit link, or `Disagree — leaving as-is` + `Resolving`), read `ss14-pythagorius-workflow` first. This file is the CI / markers / changelog contract those replies sit on.

## Fork markers

| Signal | Value |
| --- | --- |
| Repository slug | `fish-station` |
| Project folder | `_Fish` |
| Single-line marker | `Fish-edit` |
| Block markers | `Fish-start` / `Fish-end` |

Comment wrappers: `//` in C#, `#` in YAML and FTL, `<!-- -->` in XAML. The reason after a marker is Russian, separated by ` - `. Example from `Content.Shared/Cuffs/Components/HandcuffComponent.cs`:

```csharp
public float BreakoutTime = 60f; // Fish-edit - самоосвобождение 60 секунд
```

Block form used by merged gun changes in `Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs`:

```csharp
// Fish-start: стреляная гильза исчезает после выстрела и не подбирается
var spentChanged = new SpentAmmoChangedEvent(spent);
RaiseLocalEvent(uid, ref spentChanged);
// Fish-end
```

New Fish prototypes use an id that starts with `Fish` and `suffix: Fish`. `FloorTransparent` in `Resources/Prototypes/_Fish/Tiles/transparent.yml` is an existing tile that does not follow that id rule. Do not copy it as the pattern for new entities.

`.agents/skills` is the source of truth inside the game repo. Bridges in `.agent/skills`, `.claude/skills`, `.cursor/skills`, and `.github/skills` must match. `pwsh ./.agents/skills/check-skill-bridges.ps1` is the check. This skills repository (`ss14-fish-station-skills`) is a separate agent pack. It does not replace those bridges.

## Changelog

The PR template at `.github/PULL_REQUEST_TEMPLATE.md` requires this block when players can see the change:

```
:cl: ВАШЕ_ИМЯ
- add: ТЕКСТ
- remove: ТЕКСТ
- tweak: ТЕКСТ
- fix: ТЕКСТ
:end-cl:
```

`Validate Changelog` (`.github/workflows/sunrise-validate-changelog.yml`) parses that block on PRs into `master`. The player-facing file for this fork is `Resources/Changelog/ChangelogFish.yml`. Entries there look like:

```yaml
- author: Kaiten
  time: '2026-07-25T12:45:00.000000+00:00'
  changes:
  - type: Fix
    message: Исправление КЗ под сроки и статьи рыбы.
  id: 2
```

Write the `:cl:` text for players. Do not put helper methods, CVar names, or class names in it. Delete the changelog section when the change is invisible to players. A technical detail such as "added CanHandOff" is not a changelog line. "You can no longer hand someone a borg tool or a virtual item" is.

## What CI actually runs

These workflow names are the checks on the repository. There is no workflow named "Ss14 Prediction Safety" or "Prototype ↔ FTL Parity".

| Workflow file | Name agents see |
| --- | --- |
| `.github/workflows/build-test-debug.yml` | `Build & Test Debug` |
| `.github/workflows/yaml-linter.yml` | `YAML Linter` |
| `.github/workflows/sunrise-validate-changelog.yml` | `Validate Changelog` |
| `.github/workflows/sunrise-auto-draft-review-threads.yml` | `PR: Automatic Draft Management` |
| `.github/workflows/check-crlf.yml` | CRLF check |
| `.github/workflows/validate_mapfiles.yml` | map files |
| `.github/workflows/validate-rsis.yml` | RSI validation |
| `.github/workflows/heisendetector.yml` | scheduled hunt for flaky tests on `master`, not a per-PR gate |

`Build & Test Debug` uses .NET `10.0.x`, checks out submodules, and builds the integration-test graph through `Tools/_sunrise/ci/test_workflow.sh`. `YAML Linter` restores and builds `Content.YAMLLinter/Content.YAMLLinter.csproj` in Release, then runs `dotnet bin/Content.YAMLLinter/Content.YAMLLinter.dll`.

CodeRabbit is configured in `.coderabbit.yaml` (`language: ru-RU`, `reviews.profile: assertive`, `fail_commit_status: true`). It reads `.agents/rules` and `.agents/skills`. The status context is `CodeRabbit`. The auto-draft bot is `makura-auto-draft[bot]`. Its label, from `Tools/_sunrise/auto_draft/config.toml`, is exactly `🍄 автодрафт: нужны исправления`. The bot applies that label while CodeRabbit threads are open or required checks are red, and it can move the PR back to draft.

## Local checks before pushing

From `.agents/rules/ss14-testing-guidelines.md`:

```powershell
dotnet build Content.Shared/Content.Shared.csproj --configuration Debug
dotnet run --project Content.YAMLLinter/Content.YAMLLinter.csproj --no-build
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --configuration DebugOpt --no-build --filter "FullyQualifiedName~HandOfferTest"
```

Build the YAML linter project first if `--no-build` has nothing to run. Run one test command at a time. Integration tests use `DebugOpt`.

## Review contract that CodeRabbit enforces

From `.coderabbit.yaml` path instructions and the merged review threads:

- C# systems follow `OnEvent -> TryDo -> CanDo -> Do` (`.agents/rules/ss14-interaction-flow.md`).
- `SubscribeLocalEvent` belongs in `Initialize` only.
- Inside an `EntitySystem`, cache `EntityQuery<T>` with `[Dependency]`. Do not put that attribute on commands, HTN operators, or UI controls. Those call `IEntityManager.GetEntityQuery<T>()` or `TryGetComponent`.
- `Update` and hot events do not allocate LINQ queries.
- Integration tests mutate inside `WaitPost` and assert inside `WaitAssertion`, then `CleanReturnAsync()`. PR #686 (`SpentCasingTest`) was changed to that split. PR #655 left spawn-and-assert inside one `WaitAssertion` after the author declined a trivial CodeRabbit note. Follow the skill rule unless you are matching an existing test in the same file and the mutation is not a state change other tests reuse.
- Popups: call `PopupEntity`. `PopupClient` and `PopupPredicted` are `[Obsolete]` in `Content.Shared/Popups/SharedPopupSystem.cs`.
- Predicted side effects use `_timing.IsFirstTimePredicted` or `PlayPredicted`. Do not `QueueDel` a networked entity during prediction.
- New fork logic goes in `Content.Shared/_Fish`, `Content.Server/_Fish`, or `Content.Client/_Fish`. A partial of a vanilla type may live under `_Fish` and keep the original namespace. `Content.Shared/_Fish/Silicons/Borgs/SharedBorgSystem.HandOffer.cs` does this and disables `IDE0130`.

## Rebase and conflicts

```bash
git fetch origin
git rebase origin/master
```

On a conflict in a vanilla file, keep the upstream body and re-apply only the `Fish-start` / `Fish-end` block. On a conflict in `Resources/Prototypes/_Fish` or `Resources/Locale/**/_fish`, keep both prototype ids. Duplicate FTL keys in one file are a review failure. After the rebase:

```bash
git push --force-with-lease
```

Force-push only the feature branch.

## Reply pattern that closed real threads

Full templates (Russian agree + commit URL, `Disagree — leaving as-is` / `Resolving`, out-of-diff `@coderabbitai` notes) live in `ss14-pythagorius-workflow`. Short reminders:

PR #686, casing despawn. CodeRabbit said `WaitPost` contained asserts, that a `Within(1.5)` check of `59f` still accepted a full `60f` reset, and that `CurTime` kept counting while the entity was paused. The fix commits split callbacks, compared remaining lifetime to `DespawnSeconds` minus age with a `0.15s` tolerance, and stored `SpentAt` as `[AutoPausedField]` while subtracting `MetaDataSystem.GetPauseTime`. The reply named the commit.

PR #694, IPC module cap. `maxModules: 4` made `MaxModulesCapIsEnforced` pass a fourth module. The test now inserts `FishIpcModuleToolHand` as the fourth and rejects `FishIpcModuleNanoRepair` as the fifth, then asserts `ModuleCount == 4`. `ToolHand_SpawnsMultitool` was renamed to `ToolHand_SpawnsOmnitool` and expects prototype `Omnitool`.

PR #655 declined a trivial "move spawn out of `WaitAssertion`" note in the review thread and said so. Do not silently resolve a thread you did not change.

## PR body that are not on master

Do not describe these as shipped behavior:

- #681 `FishNpcBrain` is open. Master NPC combat is HTN (`Content.Server/NPC/HTN/HTNSystem.cs`). `ExpeditionMobSystem` did land separately.
- #683 IPC EmpScreen role loadouts and sealed Syndicate battery is open. `FishIpcModuleEmpScreen` itself is already a prototype in `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml`.
- #542 role skill budgets, #546 complex crit, #652 stapler, #336 mining vendor, and #596 xenobiology are open or closed without merge.
- #734 was closed without merge. Its last diff is not an APC behavior change.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes
- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs
- `ss14-localization` — en-US + ru-RU, .suffix = Fish
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do

## Checklist

- [ ] Branch is from current `origin/master`.
- [ ] New files are under `_Fish` or a partial that keeps the vanilla namespace.
- [ ] Vanilla hunks are wrapped in `Fish-edit` or `Fish-start` / `Fish-end`.
- [ ] New entity ids start with `Fish` and YAML `suffix: Fish` matches `.suffix = Fish` in `en-US` and `ru-RU`.
- [ ] `:cl:` matches the template, or the section was removed on purpose.
- [ ] `dotnet build` of the touched project succeeds.
- [ ] YAML linter is clean when YAML or FTL changed.
- [ ] The integration test named in the PR filter passes.
- [ ] Each CodeRabbit thread has a commit link or an explicit decline.
- [ ] Label `🍄 автодрафт: нужны исправления` is gone before asking a human to merge.
