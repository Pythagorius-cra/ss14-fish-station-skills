---
name: ss14-mind
description: "SharedMindSystem minds, objectives, and visiting. Use when a player body, ghost visit, or objective is attached."
type: knowledge
lifecycle: active
---

# Mind

`SharedMindSystem` owns mind create/transfer/wipe/visit and objectives. Ghost roles, cloning, PAI, game rules, and admin erase all call into this. Physical death checks are not the same as unrevivable checks.

## Timeless rules

1. Create/get via `CreateMind` / `GetOrCreateMind` / `TryGetMind`.
2. Move with `TransferTo` / `Visit` / `UnVisit`; clear with `WipeMind`.
3. Add rule objectives through `TryAddObjective` / `AddObjective`, not by parenting objective entities ad-hoc.
4. `IsCharacterDeadPhysically` ≠ `IsCharacterUnrevivablePhysically` (also IC variants exist — re-read).
5. Do not leave a mind on a deleted body after admin erase / PAI wipe without the owning system's off path.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Shared API | `Content.Shared/Mind/SharedMindSystem.cs` |
| Server overrides | `Content.Server/Mind/MindSystem.cs` — `TransferTo`, `Visit`, `ControlMob` |
| Comps | `Content.Shared/Mind/` |
| Objectives | `Content.Server/Objectives/` |
| Callers | ghost roles, cloning, PAI, game rules — `rg TransferTo\|WipeMind Content.Server` |

## Public API (shape — re-read signatures)

```csharp
public virtual void WipeAllMinds()
public EntityUid? GetMind(NetUserId user)
public virtual bool TryGetMind(NetUserId user, out EntityUid? mindId, out MindComponent? mind)
public bool TryGetMind(NetUserId user, out Entity<MindComponent>? mind)
public Entity<MindComponent> GetOrCreateMind(NetUserId user)
public EntityUid? GetMind(EntityUid uid, MindContainerComponent? mind = null)
public Entity<MindComponent> CreateMind(NetUserId? userId, string? name = null)
public bool IsCharacterDeadPhysically(MindComponent mind)
public bool IsCharacterUnrevivablePhysically(MindComponent mind)
public virtual void Visit(EntityUid mindId, EntityUid entity, MindComponent? mind = null)
public virtual void UnVisit(EntityUid mindId, MindComponent? mind = null)
public void WipeMind(/* session or mindId overloads */)
public virtual void TransferTo(EntityUid mindId, EntityUid? entity, bool ghostCheckOverride = false, bool createGhost = true, MindComponent? mind = null)
public virtual void ControlMob(/* EntityUid or NetUserId user */, EntityUid target)
public bool TryAddObjective(EntityUid mindId, MindComponent mind, string proto)
public void AddObjective(EntityUid mindId, MindComponent mind, EntityUid objective)
public bool TryRemoveObjective(EntityUid mindId, MindComponent mind, int index)
public void CopyObjectives(/* ... */)
public bool TryFindObjective(/* ... */)
public IEnumerable<EntityUid> EnumerateObjectives(/* ... */)
```

## MUST

1. Use create/get/transfer/wipe APIs.
2. Distinguish physical dead vs unrevivable.
3. Attach objectives through objective APIs.

## MUST NOT

1. Deleting a player entity without mind handling.
2. Assuming dead ≡ unrevivable.
3. Double minds on one mob.

## Related skills


- `ss14-game-rules` — antag objectives
- `ss14-ghost-roles` — takeover transfer
- `ss14-cloning` — clone mind move
- `ss14-pai` — device mind wipe
- `ss14-admin` — erase
- `ss14-polymorph` — mind survival on entity swap
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent mind APIs

## Antipatterns

- `TransferTo` without updating objectives/roles the rule expects.
- Visiting without a later `UnVisit` on session end.
