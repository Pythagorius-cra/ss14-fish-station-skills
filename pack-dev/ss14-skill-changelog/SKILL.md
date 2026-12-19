---
name: ss14-skill-changelog
description: "How maintainers and agents refresh this skill pack after makura-games/fish-station merges: pin upstream SHA, re-verify CVars / open PRs / CI names / Popup APIs, and when to bump Timeless vs Current snapshot. Use after a game-repo merge lands or before claiming the pack is current."
type: workflow
lifecycle: active
---

# Skill pack changelog / refresh

This repository tracks **agent instructions**, not game binaries. After meaningful merges on `makura-games/fish-station` `master` (or before asserting “the pack is up to date”), run the checklist below and record the pin.

First-time users: `ss14-onboarding`. Longevity rules: `ss14-anti-hallucination` → Longevity.

## Timeless rules

1. **Pin, then verify.** Note the upstream `master` SHA (and date) in `docs/UPSTREAM-PIN.md` *before* editing skill bodies that cite symbols.
2. Change **Timeless** only when an invariant dies or a decision procedure changes (gate shape, draft-vs-shipped rule, obsolete API policy).
3. Change **Current snapshot** when defaults, display names, field lists, or historical exemplars rotate but the rule stays the same.
4. Open / unmerged game PRs are not shipped. Do not keep draft skills in this pack for unmerged work — note OPEN status in anti-hallucination / plans, and re-verify after merge.
5. Do not invent CI workflow names. Always re-list with `rg` (below).
6. Prefer re-verify paths and search cues over line numbers and temporary CodeRabbit wording.

## Pin upstream

From a checkout of `makura-games/fish-station` (or GitHub API / `gh`):

```bash
git fetch origin master
git rev-parse origin/master
# record full SHA + UTC date in docs/UPSTREAM-PIN.md
```

Optional: `gh api repos/makura-games/fish-station/commits/master --jq .sha`.

## Refresh checklist

Run against that SHA. Mark each item done in the pack PR body.

### CVars

- [ ] Open `Content.Shared/_Fish/CCVars/FishCVars.cs` — `fish.*` still on **`FishCVars`**.
- [ ] Open `Content.Shared/_Fish/PerformanceGuardian/FishCCVars*.cs` — `pg.*` still on **`FishCCVars`** (never `fish.pg_*`).
- [ ] If Create calls / defaults / flags changed: update **Current snapshot** in `ss14-cvars-system` (and consumers such as casing despawn). Leave Timeless class-split rules alone unless the split itself changed.
- [ ] Grep new names before citing them in skills: `rg 'CVarDef.Create\("fish\.'` / `rg 'CVarDef.Create\("pg\.'`

### Open / unmerged game work

- [ ] `gh pr list --repo makura-games/fish-station --state open --limit 30` (or view specific numbers you care about)
- [ ] Confirm paths that skills cite still exist on `master` (`gh api` / checkout)
- [ ] Still open → keep “OPEN / not shipped” wording in `ss14-anti-hallucination` where needed; do **not** add draft skill folders for unmerged work
- [ ] Merged → update anti-hallucination / router / domain skills to shipped wording and re-verify symbol names on the new tree (especially do not conflate adjacent master features with a different PR’s acceptance criteria)


### CI workflow names

```bash
rg '^name:' .github/workflows/*.yml
ls .github/workflows
```

- [ ] Refresh the **Current snapshot** table in `ss14-pr-workflow` if display `name:` or filenames moved.
- [ ] Confirm invented names are still absent (`Ss14 Prediction Safety`, `Prototype ↔ FTL Parity`, `Fish Integration Gate`).
- [ ] Auto-draft label string: re-read `Tools/_sunrise/auto_draft/config.toml` → `[label] name`.

### Popup APIs

- [ ] Confirm `[Obsolete]` still on `PopupClient` / `PopupPredicted*` in `Content.Shared/Popups/SharedPopupSystem.cs`.
- [ ] New player popups remain **`PopupEntity`** (and non-obsolete coordinate/cursor variants) until upstream removes the obsolete attribute — then update Timeless in prediction / anti-hallucination / evals together.

### Draft flip procedure (game PRs, then pack)

When a **game** PR is ready to leave draft / auto-draft:

1. Every CodeRabbit thread has a commit link **or** `Disagree — leaving as-is` + `Resolving` (`ss14-pr-workflow`).
2. Required checks green; re-list workflow names if unsure (`ss14-pr-workflow`).
3. Remove the auto-draft label (exact string from `config.toml`).
4. Mark the PR ready for review / undraft in the GitHub UI (or API).
5. After **merge to `master`**: return here, pin SHA, run this checklist, update any skills that cited the formerly-open work.

When only the **skill pack** needs a refresh (no game draft): pin SHA → checklist → bump snapshots → open a pack PR. No auto-draft label on this repo unless you add one later.

## When to bump Timeless vs Current snapshot

| Signal | Edit |
| --- | --- |
| Invariant wrong (e.g. new popup API is no longer obsolete; `CanHandOff` replaced by a different gate shape; formerly-open work became shipped) | **Timeless** (+ Related evals / anti-hallucination rows) |
| Defaults, workflow display names, CVar field lists, historical PR exemplars, “historically N” numbers | **Current snapshot** only |
| Symbol renamed but same rule | Update re-verify path / search cue; keep Timeless prose |
| Unsure | Prefer snapshot + re-verify path; do not invent a Timeless replacement name |

## After the refresh

- [ ] `docs/UPSTREAM-PIN.md` SHA + date match what you verified.
- [ ] Router still routes durable **problem classes** (not dead ticket titles).
- [ ] Spot-check `ss14-skill-evals` must-say / must-not against the new tree.
- [ ] Pack PR mentions which checklist rows changed.

## Related skills


- `ss14-anti-hallucination` — false claims + Longevity (Timeless vs snapshot)
- `ss14-cvars-system` — FishCVars / FishCCVars re-verify
- `ss14-pr-workflow` — CI listing, changelog, auto-draft, open-PR list
- `ss14-skill-evals` — scenarios to re-score after a refresh
- `ss14-onboarding` — first five minutes for new installers
- `ss14-skill-router` — entry map; update rows when formerly-open work merges
