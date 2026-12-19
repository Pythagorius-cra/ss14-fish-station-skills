# Upstream pin (fish-station)

Last verified tip of `makura-games/fish-station` **`master`** used when refreshing this skill pack.

| Field | Value |
| --- | --- |
| Repository | `makura-games/fish-station` |
| Branch | `master` |
| SHA | `646628154ed6f6715919cc36cd2c588133307b3d` |
| Verified (UTC) | `2026-12-15` |
| Commit note | Automatic changelog update [skip ci] (Sunrise-Bot) |

Re-checked `master` on `2026-12-15`: the tip was still this SHA, so the pin was not advanced.

Re-verify before treating skill snapshots as current: open that SHA (or a newer `master` tip), then follow `pack-dev/ss14-skill-changelog`.

```bash
git fetch origin master
git rev-parse origin/master
# or: gh api repos/makura-games/fish-station/commits/master --jq .sha
```

Open / unmerged game work historically watched by the pack (re-check state; do not treat as shipped until merged). This pack does **not** keep draft skill folders for them — note OPEN status in `ss14-anti-hallucination` / plans instead:

- `#681` FishNpcBrain / CombatBrain — confirm with `rg FishCombatBrain` on `master` + `gh pr view 681`
- `#683` ERT/NukeOps IPC role loadouts + sealed battery — confirm paths on `master` + `gh pr view 683`

After a refresh, update this file in the same pack PR that bumps Current snapshots. Include the RobustToolbox gitlink at the new fish SHA (table below). Who runs that refresh: `docs/PACK-MAINTENANCE.md`.

## RobustToolbox submodule

Gitlink recorded **at the fish-station pin above**. This pack does not vendor the engine. Re-checked `2026-12-15` with the GitHub contents API (`type: submodule`) and `.gitmodules` at that fish SHA.

| Field | Value |
| --- | --- |
| Repository | `space-wizards/RobustToolbox` |
| Path in fish-station | `RobustToolbox` |
| URL (`.gitmodules`) | `https://github.com/space-wizards/RobustToolbox.git` |
| SHA | `36905986f6809420dbc78168fc494f91723d356b` |
| At fish-station SHA | `646628154ed6f6715919cc36cd2c588133307b3d` |
| Verified (UTC) | `2026-12-15` |

Do not copy `master` of RobustToolbox on its own. The pin is whatever the fish commit's gitlink says.

Re-verify the submodule (no full game clone required):

```bash
git ls-tree <fish-sha> RobustToolbox
# 160000 commit 36905986f6809420dbc78168fc494f91723d356b	RobustToolbox
```

Or the GitHub contents API (`sha` plus `type: submodule`):

```bash
gh api "repos/makura-games/fish-station/contents/RobustToolbox?ref=<fish-sha>" \
  --jq '{sha,type,html_url}'
```

## Sunrise lineage (soft upstream)

Fish Station takes Sunrise changes as upstream (changelog lines such as «Апстрим санрайз»), then this pack follows **fish-station**, not Sunrise directly.

| Role | Repository | Notes |
| --- | --- | --- |
| Hard pin | `makura-games/fish-station` | Table at the top of this file. |
| Soft upstream | `makura-games/sunrise-station` | Current Sunrise repo. Older public URLs used the `space-sunrise/…` prefix. |
| Engine | `space-wizards/RobustToolbox` | Gitlink table above. |

On `2026-12-15`, GitHub reported `fork: false` for both `makura-games/sunrise-station` and `makura-games/fish-station`. Neither is a GitHub fork of `space-wizards/space-station-14`. Code lineage still descends from Space Station 14; that is not a fork-network relationship and not a license grant. Do not refresh this pack from a sunrise SHA. Wait until the change is on fish-station `master`, then run `ss14-skill-changelog` and bump the fish pin (and its RobustToolbox gitlink) in the same PR.

The game tree is not MIT. This pack's MIT license does not relicense it. See [`NOTICE.md`](../NOTICE.md).
