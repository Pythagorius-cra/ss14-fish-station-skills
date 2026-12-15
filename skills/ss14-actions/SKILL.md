---
name: ss14-actions
description: "SharedActionsSystem AddAction and RemoveAction, including ObrNadzor release and action do-afters. Use when a hotbar action is granted or removed."
type: knowledge
lifecycle: active
---

# Actions

Hotbar actions are `SharedActionsSystem`. Actions are entities with `ActionComponent`. ObrNadzor stores a `ReleaseAction` entity uid and removes that uid on `EndSession` (`ss14-obr-nadzor`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Actions/SharedActionsSystem.cs` | Add/remove/perform/cooldown |
| `Content.Shared/Actions/SharedActionsSystem.DoAfter.cs` | Action-linked do-afters (if present as partial) |
| Action component folder under `Content.Shared/Actions/` | `ActionComponent`, target action comps |
| `Content.Server/_Fish` ObrNadzor systems | Grant/remove release action uid |

## Public API

Selected methods from `SharedActionsSystem`:

```csharp
public Entity<ActionComponent>? GetAction(Entity<ActionComponent?>? action, bool logError = true)
public void SetCooldown(Entity<ActionComponent?>? action, TimeSpan start, TimeSpan end)
public void SetCooldown(Entity<ActionComponent?>? action, TimeSpan cooldown)
public void RemoveCooldown(Entity<ActionComponent?>? action)
public void ClearCooldown(Entity<ActionComponent?>? action)
public void SetIfBiggerCooldown(Entity<ActionComponent?>? action, TimeSpan cooldown)
public void StartUseDelay(Entity<ActionComponent?>? action)
public void SetUseDelay(Entity<ActionComponent?>? action, TimeSpan? delay)
public void ReduceUseDelay(Entity<ActionComponent?>? action, TimeSpan? lowerDelay)
public void SetToggled(Entity<ActionComponent?>? action, bool toggled)
public void SetEnabled(Entity<ActionComponent?>? action, bool enabled)
public bool ValidateEntityTarget(EntityUid user, EntityUid target, Entity<EntityTargetActionComponent> ent)
public bool ValidateWorldTarget(EntityUid user, EntityCoordinates target, Entity<WorldTargetActionComponent> ent)
public void PerformAction(Entity<ActionsComponent?> performer, Entity<ActionComponent> action, BaseActionEvent? actionEvent = null, bool predicted = true)
public EntityUid? AddAction(EntityUid performer, /* prototype / args overloads */)
public bool AddAction(/* several overloads including Entity<ActionsComponent?> */)
public bool AddActionDirect(Entity<ActionsComponent?> performer, /* ... */)
public void GrantActions(Entity<ActionsComponent?> performer, /* ... */)
public void GrantContainedActions(Entity<ActionsComponent?> performer, Entity<ActionsContainerComponent?> container)
public void GrantContainedAction(Entity<ActionsComponent?> performer, Entity<ActionsContainerComponent?> container, EntityUid actionId)
public IEnumerable<Entity<ActionComponent>> GetActions(EntityUid holderId, ActionsComponent? actions = null)
public void RemoveProvidedActions(EntityUid performer, EntityUid container, ActionsComponent? comp = null)
public void RemoveProvidedAction(EntityUid performer, EntityUid container, EntityUid actionId, ActionsComponent? comp = null)
public void RemoveAction(Entity<ActionComponent?>? action)
public void RemoveAction(Entity<ActionsComponent?> performer, Entity<ActionComponent?>? action)
public bool ValidAction(Entity<ActionComponent> ent, bool canReach = true)
public void SetEntityIcon / SetIcon / SetIconColor / SetEvent / GetEvent / SetEventTarget
public bool IsCooldownActive(ActionComponent action, TimeSpan? curTime = null)
public void SetTemporary(Entity<ActionComponent?> ent, bool temporary)
```

## Fish-specific notes

ObrNadzor release must remove the **stored action entity uid**, not every action on the body. Polymorph grants actions via `CreatePolymorphAction` which ultimately uses this system (`ss14-polymorph`). Do not grant nadzor release on the client.

## MUST

1. Add with `AddAction` overloads; remove the stored uid with `RemoveAction`.
2. Cancel action do-afters by DoAfter id (`ss14-doafter-system`), not by wiping all actions.
3. Validate targets with `ValidateEntityTarget` / `ValidateWorldTarget` before custom perform paths.

## MUST NOT

1. Removing every action on the body in `EndSession`.
2. Adding nadzor release action on the client.
3. Storing a prototype id where an action **entity uid** is required for later `RemoveAction`.

## Related skills

- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-doafter-system` — `TryStartDoAfter`, Cancel, cuff breakout id
- `ss14-ui-hud` — action hotbar UI
- `ss14-polymorph` — `CreatePolymorphAction`
- `ss14-ghost-roles` — actions granted on takeover
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent action APIs
- `ss14-bugfix-patterns` — merged fix shapes involving ReleaseAction

## Antipatterns

- Storing prototype id where entity uid is required.
- Starting a do-after inside `AddAction` itself.
- Calling obsolete `PopupClient` from action fail paths; prefer `PopupEntity`.
- Using `GrantContainedActions` when you only meant a single temporary action.
