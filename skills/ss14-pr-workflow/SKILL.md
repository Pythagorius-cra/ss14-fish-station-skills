---
name: ss14-pr-workflow
description: "Fish Station pull requests against master: fork markers, changelog, YAML linter, Build & Test Debug, CodeRabbit, and the auto-draft label. Use when opening a PR, resolving review threads, or rebasing onto makura-games/fish-station."
type: workflow
lifecycle: active
---

# Fish Station PR workflow

Fish Station lives in `makura-games/fish-station`. Default branch is **`master`**, not `main`. Fork-specific work goes in `_Fish`. Vanilla edits stay minimal and carry Fish markers from `.agents/rules/ss14-codebase-prefix-detection.md`.

For Pythagorius PR body shape, single `Can*` gates, and CodeRabbit agree/decline templates, read `ss14-pythagorius-workflow` first. This file is the CI / markers / changelog contract those replies sit on.

## Timeless rules

1. Rebase feature branches onto `origin/master`. On vanilla conflicts: keep upstream body, re-apply only `Fish-start` / `Fish-end` (or `Fish-edit`).
2. New Fish prototypes: id starts with `Fish`, YAML `suffix: Fish`, locale `.suffix = Fish` in **en-US and ru-RU**. Do not copy legacy exceptions (e.g. `FloorTransparent`) as the template.
3. Player-visible changes need a `:cl:` block matching the PR template; invisible eng work may omit it. Changelog text talks to players, not to method names.
4. Every CodeRabbit thread: commit link **or** explicit `Disagree — leaving as-is` + `Resolving`. Never silent resolve after a no-op.
5. Do not invent CI workflow names. If a check is not in `.github/workflows`, it is not a gate.
6. Open / unmerged PRs are not shipped behavior — see draft skills and the list below.

## Fork markers

| Signal | Value |
| --- | --- |
| Repository slug | `fish-station` |
| Project folder | `_Fish` |
| Single-line marker | `Fish-edit` |
| Block markers | `Fish-start` / `Fish-end` |

Comment wrappers: `//` in C#, `#` in YAML and FTL, `<!-- -->` in XAML. Reason after a marker is Russian, separated by ` - `.

`.agents/skills` is the source of truth inside the game repo. Bridges in `.agent/skills`, `.claude/skills`, `.cursor/skills`, and `.github/skills` must match — check script: `pwsh ./.agents/skills/check-skill-bridges.ps1`. This skills repository does not replace those bridges.

## Changelog

Template: `.github/PULL_REQUEST_TEMPLATE.md` (`:cl:` / `:end-cl:`). Validator workflow file historically `sunrise-validate-changelog.yml` — confirm display `name:` in that YAML. Player-facing file for this fork: `Resources/Changelog/ChangelogFish.yml`.

Write `:cl:` for players. Bad: “added CanHandOff”. Good: “you can no longer hand someone a borg tool or a virtual item”.

## How to re-verify CI (do this — do not memorize forever)

```bash
rg '^name:' .github/workflows/*.yml
ls .github/workflows
```

**Current snapshot** (verify before asserting; names and files rotate):

| Workflow file (historical) | Display `name:` (historical) | Role |
| --- | --- | --- |
| `build-test-debug.yml` | `Build & Test Debug` | Primary build/test gate |
| `yaml-linter.yml` | `YAML Linter` | Prototype/FTL lint |
| `sunrise-validate-changelog.yml` | `Validate Changelog` | `:cl:` parse on PRs to master |
| `sunrise-auto-draft-review-threads.yml` | `PR: Automatic Draft Management` | Draft/label when threads/checks fail |
| `check-crlf.yml` | `CRLF Check` | Line endings |
| `validate_mapfiles.yml` | `Map file schema validator` | Maps |
| `validate-rsis.yml` | `RSI Validator` | RSI |
| `heisendetector.yml` | `Hunt for Heisentests` | Flaky-test hunt (not a per-PR gate) |

There is **no** workflow named `Ss14 Prediction Safety` or `Prototype ↔ FTL Parity`.

`Build & Test Debug` historically uses .NET `10.0.x` and `Tools/_sunrise/ci/test_workflow.sh` — re-read the workflow for the pin. CodeRabbit: `.coderabbit.yaml` (`language`, `reviews.profile`, `fail_commit_status`). Status context historically `CodeRabbit`. Auto-draft bot label: exact string in `Tools/_sunrise/auto_draft/config.toml` → `[label] name` (historically `🍄 автодрафт: нужны исправления`).

## Local checks before pushing

From `.agents/rules/ss14-testing-guidelines.md` (adjust if the rule file moves):

```powershell
dotnet build Content.Shared/Content.Shared.csproj --configuration Debug
dotnet run --project Content.YAMLLinter/Content.YAMLLinter.csproj --no-build
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --configuration DebugOpt --no-build --filter "FullyQualifiedName~HandOfferTest"
```

Build the YAML linter project first if `--no-build` has nothing to run. Integration tests use `DebugOpt`.

## Review contract (invariants CodeRabbit enforces)

- Systems: `OnEvent → TryDo → CanDo → Do` (`.agents/rules/ss14-interaction-flow.md`).
- `SubscribeLocalEvent` in `Initialize` only.
- `EntityQuery<T>` via `[Dependency]` only inside `EntitySystem`; commands / HTN / UI use `IEntityManager`.
- No LINQ allocations in `Update` / hot events.
- Integration tests: mutations in `WaitPost`, asserts in `WaitAssertion`, then `CleanReturnAsync()`.
- Popups: `PopupEntity`; obsolete wrappers stay obsolete until the attribute is removed upstream.
- Predicted side effects: first-time / `PlayPredicted`; no client `QueueDel` of networked entities.
- New fork logic under `_Fish` (or a partial keeping the vanilla namespace).

Exact past review anecdotes belong in `ss14-pythagorius-workflow` as **templates**, not as required CI folklore.

## Rebase and conflicts

```bash
git fetch origin
git rebase origin/master
# …resolve…
git push --force-with-lease
```

Force-push only the feature branch. Duplicate FTL keys in one file are a review failure.

## Bodies that are not on master

Re-check with `gh pr view <n> --json state,mergedAt` before describing as shipped:

- **`#681` FishNpcBrain — OPEN / draft.** Master NPC combat remains HTN. Draft skill: `ss14-fish-npc-brain`. (`ExpeditionMobSystem` may already be on master separately — `ss14-salvage`.)
- **`#683` ERT/NukeOps IPC role loadouts + sealed battery — OPEN / draft.** EmpScreen **module** and basic job HUD grants may already exist; do not conflate. Draft: `ss14-fish-ipc-role-modules`.
- Other long-running / closed-unmerged work (`#542`, `#546`, `#652`, `#336`, `#596`, `#734`, …): verify state; never imply merge from title alone. `#734` closed without merge; last files were ghost/suicide — not APC behavior.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-bugfix-patterns` — merged fix shapes
- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs
- `ss14-localization` — en-US + ru-RU, .suffix = Fish
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do

## Checklist

- [ ] Branch is from current `origin/master`.
- [ ] New files are under `_Fish` or a partial that keeps the vanilla namespace.
- [ ] Vanilla hunks are wrapped in `Fish-edit` or `Fish-start` / `Fish-end`.
- [ ] New entity ids start with `Fish` and YAML `suffix: Fish` matches `.suffix = Fish` in both cultures.
- [ ] `:cl:` matches the template, or the section was removed on purpose.
- [ ] `dotnet build` of the touched project succeeds.
- [ ] YAML linter is clean when YAML or FTL changed.
- [ ] The integration test named in the PR filter passes.
- [ ] Each CodeRabbit thread has a commit link or an explicit decline.
- [ ] Auto-draft label from `config.toml` is gone before asking a human to merge.
