---
name: ss14-polymorph
description: "PolymorphSystem and artifact polymorph. Use when a polymorph, slime transform, or species swap changes."
type: knowledge
lifecycle: active
---

# Polymorph

Server `PolymorphSystem` owns entity swaps driven by `PolymorphPrototype` / `PolymorphConfiguration`. Kitsune and other Sunrise ability transforms are separate paths — do not fold them into `PolymorphEntity` without reading those systems.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Polymorph/Systems/PolymorphSystem.cs` | Polymorph / revert / actions |
| `Content.Server/Polymorph/Systems/PolymorphSystem.Map.cs` | Map-related partial |
| `Content.Server/Polymorph/Components/PolymorphedEntityComponent.cs` | Active polymorph state |
| `Content.Server/Polymorph/Components/PolymorphableComponent.cs` | Can receive polymorph actions |
| `Content.Shared/Polymorph/PolymorphPrototype.cs` | Prototype + configuration |
| `Content.Shared/Polymorph/PolymorphActions.cs` | Action types |
| `Content.Shared/Polymorph/PolymorphEvents.cs` | Shared events |
| `Content.Shared/EntityEffects/Effects/PolymorphEntityEffect.cs` | Chemistry/effect entry |
| `Content.Server/EntityEffects/Effects/PolymorphEntityEffectSystem.cs` | Effect system |
| `Content.Server/Trigger/Systems/PolymorphOnTriggerSystem.cs` | Trigger path |
| `Content.Server/Xenoarchaeology/Artifact/XAE/XAEPolymorphSystem.cs` | Artifact effect |
| `Content.Server/Polymorph/Toolshed/PolymorphCommand.cs` | Admin toolshed |
| `Content.Server/Administration/Commands/AddPolymorphActionCommand.cs` | Admin action grant |

## Public API

From `PolymorphSystem`:

```csharp
public EntityUid? PolymorphEntity(EntityUid uid, ProtoId<PolymorphPrototype> protoId)
public EntityUid? PolymorphEntity(EntityUid uid, PolymorphConfiguration configuration)
public EntityUid? Revert(Entity<PolymorphedEntityComponent?> ent)
public void CreatePolymorphAction(ProtoId<PolymorphPrototype> id, Entity<PolymorphableComponent> target)
public void RemovePolymorphAction(ProtoId<PolymorphPrototype> id, Entity<PolymorphableComponent> target)
```

`PolymorphEntity` returns the new entity uid (or null on failure). `Revert` returns the restored original. Actions are granted on `PolymorphableComponent`, not by inventing hotbar entries outside `SharedActionsSystem`.

## Fish-specific notes

No Fish-named polymorph system replaces upstream. Species swaps that are preference/spawn related belong in `ss14-species` / `ss14-preferences`. Mind must survive through `ss14-mind` transfer rules when the configuration moves the player.

## MUST

1. Enter via `PolymorphEntity`; leave via `Revert`.
2. Grant/remove actions with `CreatePolymorphAction` / `RemovePolymorphAction`.
3. Read `PolymorphConfiguration` on the prototype before changing transfer of inventory, gear, or mind.

## MUST NOT

1. Calling `Revert` without resolving `PolymorphedEntityComponent`.
2. Documenting kitsune / Sunrise ability transforms as `PolymorphSystem`.
3. Claiming open loadout/species PRs (#681/#683) as merged polymorph features.

## Related skills

- `ss14-species` — `SpeciesPrototype`, Fish IPC fields
- `ss14-mind` — mind transfer on entity swap
- `ss14-body` — organs after transform
- `ss14-actions` — `AddAction` / `RemoveAction`
- `ss14-xenoarchaeology` — `XAEPolymorphSystem`
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent polymorph APIs

## Antipatterns

- Dropping mind/session on revert.
- Polymorphing into a prototype missing required mob comps.
- Spawning a new mob with `Spawn` and manually copying components instead of `PolymorphEntity`.
- Using `PopupClient` for fail reasons; prefer `PopupEntity`.
