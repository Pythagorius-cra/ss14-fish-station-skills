---
name: ss14-pr-workflow
description: "Complete PR workflow for SS14/Fish Station: create, merge, resolve conflicts, address reviewer comments, CodeRabbit, checklists. Use when opening PRs, fixing review feedback, or resolving merge conflicts."
type: workflow
lifecycle: active
---

# SS14 PR Workflow — Create, Merge, Conflicts, Reviewer Fixes

Use this skill for any pull request work in Space Station 14 / Fish Station / RobustToolbox forks.

## Core Rules from Analysis

- Always work in `_Fish/` (or project prefix) for fork-specific changes. Never edit vanilla files without markers (`Fish-edit`, `Fish-start`/`Fish-end`).
- Changelog format: `:cl: Author` then `- add/tweak/fix: description` then `:end-cl:`.
- Run local checks before PR: `dotnet build`, YAMLLinter, relevant integration tests.
- Bridges for skills/rules must stay in sync (`.agents/` is source of truth).

## Creating a PR

1. Branch from latest master: `git checkout -b feature/short-name`.
2. Make changes only in allowed folders.
3. Add tests for new behavior (see ss14-tests-authoring).
4. Write clear PR body:
   - Short summary
   - What was broken / why
   - What changed
   - Test plan (checkboxes)
   - Changelog block
5. Open PR against master. Request review from code owners.

## Handling Merge Conflicts

1. Fetch upstream: `git fetch origin`.
2. Prefer rebase for clean history: `git rebase origin/master`.
3. On conflict:
   - Prefer keeping `_Fish/` logic.
   - Resolve YAML carefully (prototype IDs, localization keys).
   - After resolve: build + run affected tests.
4. Force-push only your feature branch (`git push --force-with-lease`).
5. If conflict is large, open a new PR after rebase.

## Addressing Reviewer Comments / CodeRabbit

- CodeRabbit auto-summaries and labels (`🍄 автодрафт: нужны исправления`) appear often. Fix them.
- Reply to each comment with what you changed.
- Common fixes from past PRs:
  - Prediction safety (check `_timing.IsFirstTimePredicted`, `_timing.ApplyingState`).
  - Naming conventions (System suffix, private fields with `_`).
  - Event flow: Try → Can → Do.
  - No LINQ in hot paths.
  - English-only logs with prototype + name.
- After fixes push and re-request review.
- CI checks to watch: Ss14 Bridge Sync, Ss14 C# Rules, Ss14 Yaml/Ftl Rules, Ss14 Prediction Safety, Prototype ↔ Ftl Parity.

## Checklist Before Merge

- [ ] Builds (Shared/Server/Client)
- [ ] YAMLLinter clean
- [ ] Integration tests pass
- [ ] No vanilla files edited without markers
- [ ] Changelog present
- [ ] Localization keys added for new strings
- [ ] Reviewer comments addressed

## Examples from Real PRs

- #687 HandOffer: added `CanHandOff` that blocks VirtualItem, Unremoveable, borg module contents.
- #686 Casings: TimedDespawn on Spent, CVar for time.
- #654 Handcuffs: push interrupts breakout, increased time.
- Large features (ObrNadzor #627) required blackout, announcement, temporary AI core.

See references/ for full patterns.
