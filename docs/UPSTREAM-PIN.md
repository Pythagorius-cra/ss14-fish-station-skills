# Upstream pin (fish-station)

Last verified tip of `makura-games/fish-station` **`master`** used when refreshing this skill pack.

| Field | Value |
| --- | --- |
| Repository | `makura-games/fish-station` |
| Branch | `master` |
| SHA | `646628154ed6f6715919cc36cd2c588133307b3d` |
| Verified (UTC) | `2026-12-15` |
| Commit note | Automatic changelog update [skip ci] (Sunrise-Bot) |

Re-verify before treating skill snapshots as current: open that SHA (or a newer `master` tip), then follow `ss14-skill-changelog`.

```bash
git fetch origin master
git rev-parse origin/master
# or: gh api repos/makura-games/fish-station/commits/master --jq .sha
```

Open drafts historically tracked by the pack (re-check state; do not treat as shipped until merged):

- `#681` FishNpcBrain — draft skill `ss14-fish-npc-brain`
- `#683` ERT/NukeOps IPC role loadouts + sealed battery — draft skill `ss14-fish-ipc-role-modules`

After a refresh, update this file in the same pack PR that bumps Current snapshots.
