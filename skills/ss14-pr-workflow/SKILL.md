---
name: ss14-pr-workflow
description: "Fish Station pull requests against master: fork markers, changelog, CI gates, CodeRabbit agree/decline templates, WaitPost/WaitAssertion expectations. Use when opening a PR, resolving review threads, or rebasing onto makura-games/fish-station."
type: workflow
lifecycle: active
---

# Fish Station PR workflow

Fish Station lives in `makura-games/fish-station`. Default branch is **`master`**, not `main`. Fork-specific work goes in `_Fish`. Vanilla edits stay minimal and carry Fish markers from `.agents/rules/ss14-codebase-prefix-detection.md`.

## Timeless rules

1. Rebase feature branches onto `origin/master`. On vanilla conflicts: keep upstream body, re-apply only `Fish-start` / `Fish-end` (or `Fish-edit`).
2. New Fish prototypes: id starts with `Fish`, YAML `suffix: Fish`, locale `.suffix = Fish` in **en-US and ru-RU**. Do not copy legacy exceptions (e.g. `FloorTransparent`) as the template.
3. Player-visible changes need a `:cl:` block matching the PR template; invisible eng work may omit it. Changelog text talks to players, not to method names.
4. Every CodeRabbit thread: commit link **or** explicit `Disagree — leaving as-is` + `Resolving`. Never silent resolve after a no-op.
5. Do not invent CI workflow names. If a check is not in `.github/workflows`, it is not a gate.
6. Open / unmerged PRs are not shipped behavior — verify with `gh pr view <n> --json state,mergedAt` and path existence on `master`.
7. Prefer one player failure → one engine lie → one `Can*` / one partial / one event → tests that lock the contract (`ss14-bugfix-patterns`).

## Fork markers

| Signal | Value |
| --- | --- |
| Repository slug | `fish-station` |
| Project folder | `_Fish` |
| Single-line marker | `Fish-edit` |
| Block markers | `Fish-start` / `Fish-end` |

Comment wrappers: `//` in C#, `#` in YAML and FTL, `<!-- -->` in XAML. Reason after a marker is Russian, separated by ` - `.

`.agents/skills` is the source of truth inside the game repo. Bridges in `.agent/skills`, `.claude/skills`, `.cursor/skills`, and `.github/skills` must match — check script: `pwsh ./.agents/skills/check-skill-bridges.ps1`. **This skills pack must not be copied over those bridges** (name collisions would overwrite engine skills such as `ss14-ecs-systems` / `ss14-tests-authoring`). This pack uses `ss14-fish-ecs-systems` and `ss14-fish-tests-authoring` instead.

## Changelog

Template: `.github/PULL_REQUEST_TEMPLATE.md` (`:cl:` / `:end-cl:`). Validator workflow file historically `sunrise-validate-changelog.yml` — confirm display `name:` in that YAML. Player-facing file for this fork: `Resources/Changelog/ChangelogFish.yml`.

Write `:cl:` for players. Bad: “added CanHandOff”. Good: “you can no longer hand someone a borg tool or a virtual item”.

Official PR body is short description + player changelog. Optional longer Russian sections (Коротко / Что было / Что сделал / Тесты) are fine when they help reviewers — they do not replace `:cl:`.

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

There is **no** workflow named `Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, or `Fish Integration Gate`.

`Build & Test Debug` historically uses .NET `10.0.x` and `Tools/_sunrise/ci/test_workflow.sh` — re-read the workflow for the pin. CodeRabbit: `.coderabbit.yaml`. Auto-draft bot label: exact string in `Tools/_sunrise/auto_draft/config.toml` → `[label] name`.

## Local checks before pushing

```powershell
dotnet build Content.Shared/Content.Shared.csproj --configuration Debug
dotnet run --project Content.YAMLLinter/Content.YAMLLinter.csproj --no-build
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --configuration DebugOpt --no-build --filter "FullyQualifiedName~HandOfferTest"
```

Integration tests use `DebugOpt`. Mutations in `WaitPost`, asserts in `WaitAssertion` (`ss14-fish-tests-authoring`).

## Review contract (invariants)

- Systems: `OnEvent → TryDo → CanDo → Do` (`.agents/rules/ss14-interaction-flow.md`).
- `SubscribeLocalEvent` in `Initialize` only.
- `EntityQuery<T>` via `[Dependency]` only inside `EntitySystem`; commands / HTN / UI use `IEntityManager`.
- No LINQ allocations in `Update` / hot events.
- Popups: `PopupEntity`; obsolete wrappers stay obsolete until the attribute is removed upstream.
- Predicted side effects: first-time / `PlayPredicted`; no client `QueueDel` of networked entities.
- New fork logic under `_Fish` (or a partial keeping the vanilla namespace).

## CodeRabbit: when to agree, when to refuse

CodeRabbit on this fork is assertive, Russian-oriented, and fails the commit status while threads stay open. Closing threads unblocks merge.

### Agree — real bug or real test smell

Reply, say what changed, paste commit URL or short sha.

**Split WaitPost / WaitAssertion:**

```text
Согласен. Спавн и мутации — в WaitPost, проверки состояния — в WaitAssertion. Read-only Can* оставлен в проверке: он не меняет состояние.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

**Tighten a timing assert:**

```text
Согласен. Широкий Within вокруг «почти полного» lifetime пропускал полный сброс. Срок сравнивается с формулой (lifetime минус возраст), допуск в несколько тиков. После ожидания полный сброс не проходит.

https://github.com/makura-games/fish-station/pull/<n>/commits/<sha>
```

### Decline — nit, style preference, or false positive

```text
Disagree — leaving as-is.

This is a Trivial/nitpick style preference, not a correctness issue. <one sentence why the existing pattern is intentional>.

Resolving.
```

Rules:

- Say **Disagree** and **Resolving** in the thread. Do not only click resolve in the UI.
- Do not invent a micro-refactor to please the bot when the existing pattern is intentional.
- New tests still follow `WaitPost` / `WaitAssertion`. Declining a nit on an old tightly coupled assert is not a license for new spaghetti.

## Rebase and conflicts

```bash
git fetch origin
git rebase origin/master
# …resolve…
git push --force-with-lease
```

Force-push only the feature branch. Duplicate FTL keys in one file are a review failure.

## Bodies that are not on master

Re-check with `gh pr view <n> --json state,mergedAt` and path existence before describing as shipped. Do not keep draft skills in this pack for unmerged work — note OPEN status in PRs/plans instead.

## Related skills


- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-fish-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests
- `ss14-bugfix-patterns` — durable fix shapes
- `ss14-fish-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-onboarding` — install without overwriting game bridges
- `ss14-skill-changelog` — refresh pack after fish-station merges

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
