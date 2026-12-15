---
name: ss14-mind
description: "SharedMindSystem minds, objectives, and visiting. Use when a player body, ghost visit, or objective is attached."
type: knowledge
lifecycle: active
---

# Mind

`SharedMindSystem` owns mind create/transfer/wipe/visit and objectives. Ghost roles, cloning, PAI, game rules, and admin erase all call into this. Physical death checks are not the same as unrevivable checks.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Mind/SharedMindSystem.cs` | Core mind API |
| Mind components under `Content.Shared/Mind/` | `MindComponent`, containers |
| Objective systems under `Content.Server/Objectives/` | Objective entities |
| Callers: ghost roles, cloning, PAI, game rules | Transfer/wipe sites |

## Public API

```csharp
public virtual void WipeAllMinds()
public EntityUid? GetMind(NetUserId user)
public virtual bool TryGetMind(NetUserId user, out EntityUid? mindId, out MindComponent? mind)
public bool TryGetMind(NetUserId user, out Entity<MindComponent>? mind)
public Entity<MindComponent> GetOrCreateMind(NetUserId user)
public void SetExamineInfo(EntityUid uid, bool showInfo)
public EntityUid? GetMind(EntityUid uid, MindContainerComponent? mind = null)
public Entity<MindComponent> CreateMind(NetUserId? userId, string? name = null)
public bool IsCharacterDeadPhysically(MindComponent mind)
public bool IsCharacterUnrevivablePhysically(MindComponent mind)
public virtual void Visit(EntityUid mindId, EntityUid entity, MindComponent? mind = null)
public virtual void UnVisit(EntityUid mindId, MindComponent? mind = null)
public void UnVisit(ICommonSession? player)
public void WipeMind(ICommonSession player)
public void WipeMind(EntityUid? mindId, MindComponent? mind = null)
public virtual void TransferTo(EntityUid mindId, EntityUid? entity, bool ghostCheckOverride = false, bool createGhost = true, MindComponent? mind = null)
public virtual void ControlMob(EntityUid user, EntityUid target)
public virtual void ControlMob(NetUserId user, EntityUid target)
public bool TryAddObjective(EntityUid mindId, MindComponent mind, string proto)
public void AddObjective(EntityUid mindId, MindComponent mind, EntityUid objective)
public bool TryRemoveObjective(EntityUid mindId, MindComponent mind, int index)
public void CopyObjectives(Entity<MindComponent?> source, Entity<MindComponent?> target, EntityWhitelist? whitelist = null, EntityWhitelist? blacklist = null)
public bool TryFindObjective(Entity<MindComponent?> mind, string prototype, out EntityUid? objective)
```

Also: `EnumerateObjectives`, `TryGetLastMind` (present on the shared mind API surface used by callers).

## Fish-specific notes

Ghost role takeover uses `GhostRoleInternalCreateMindAndTransfer` (`ss14-ghost-roles`). PAI wipe should go through `PAITurningOff` then mind wipe (`ss14-pai`). Cloning transfers mind into the clone (`ss14-cloning`). Do not leave a mind on a deleted body after admin `Erase`.

## MUST

1. Create/get via `CreateMind` / `GetOrCreateMind` / `TryGetMind`.
2. Move with `TransferTo` / `Visit` / `UnVisit`; clear with `WipeMind`.
3. Add rule objectives through `TryAddObjective` / `AddObjective`, not by parenting objective entities ad-hoc.

## MUST NOT

1. Deleting a player entity without mind handling.
2. Assuming `IsCharacterDeadPhysically` equals `IsCharacterUnrevivablePhysically`.
3. Double minds on one mob.

## Related skills

- `ss14-game-rules` — antag objectives
- `ss14-ghost-roles` — takeover transfer
- `ss14-cloning` — clone mind move
- `ss14-pai` — device mind wipe
- `ss14-admin` — erase
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent mind APIs

## Antipatterns

- `TransferTo` without updating objectives/roles the rule expects.
- Visiting without a later `UnVisit` on session end.
- Using obsolete `PopupClient` for mind fail messages; prefer `PopupEntity`.
