---
name: ss14-actions
description: "SharedActionsSystem AddAction and RemoveAction, including ObrNadzor release and action do-afters. Use when a hotbar action is granted or removed."
type: knowledge
lifecycle: active
---

# Actions

`Content.Shared/Actions/SharedActionsSystem.cs` owns the hotbar actions. Overloads that exist:

```csharp
public EntityUid? AddAction(EntityUid performer, ...)
public bool AddAction(EntityUid performer, ...)
public bool AddAction(Entity<ActionsComponent?> performer, ...)
public bool AddActionDirect(Entity<ActionsComponent?> performer, ...)
public void RemoveAction(Entity<ActionComponent?>? action)
public void RemoveAction(Entity<ActionsComponent?> performer, Entity<ActionComponent?>? action)
```

`Content.Shared/Actions/SharedActionsSystem.DoAfter.cs` is the do-after partial. `SharedActionsSystem.Relay.cs` relays actions. Sunrise adds `Content.Shared/_Sunrise/Actions/SharedActionsSystem.Sunrise.cs`.

ObrNadzor stores the id it added:

```csharp
EntityUid? actionUid = null;
_actions.AddAction(actor, ref actionUid, ReleaseAction);
session.ReleaseAction = actionUid;
```

`EndSession` calls `_actions.RemoveAction(body.Value, sessionComp.ReleaseAction)`. If you add an action and store the uid, remove that uid. `RemoveAction` on a null action entity is the overload that takes `Entity<ActionComponent?>?`. Pass the stored id, not a new spawn.

Action prototypes for nadzor are `Resources/Prototypes/_Fish/ObrNadzor/actions.yml`. The field `ReleaseAction` on the session is the entity, not the prototype id.

## Antipatterns

- Adding the release action on the client. `TryStartTakeover` is server code.
- Removing every action on the body. Other jobs and implants also use `ActionsComponent`.
- Starting a do-after inside `AddAction`. The do-after partial runs when the action is used.
