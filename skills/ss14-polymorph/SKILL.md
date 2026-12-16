---
name: ss14-polymorph
description: "PolymorphSystem and artifact polymorph. Use when a polymorph, slime transform, or species swap changes."
type: knowledge
lifecycle: active
---

# Polymorph

Server `PolymorphSystem` owns entity swaps driven by `PolymorphPrototype` / `PolymorphConfiguration`. Kitsune and other Sunrise ability transforms are separate paths — do not fold them into `PolymorphEntity` without reading those systems.

## Timeless rules

1. Enter via `PolymorphEntity`; leave via `Revert`.
2. Grant/remove actions with `CreatePolymorphAction` / `RemovePolymorphAction`.
3. Read `PolymorphConfiguration` before changing transfer of inventory, gear, or mind.
4. Mind must survive per configuration + `ss14-mind` rules.
5. Do not document kitsune / Sunrise ability transforms as `PolymorphSystem`.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Core system | `Content.Server/Polymorph/Systems/PolymorphSystem.cs` (+ `.Map.cs`) |
| Active / able comps | `PolymorphedEntityComponent`, `PolymorphableComponent` |
| Prototype / actions / events | `Content.Shared/Polymorph/` |
| Chemistry / trigger / artifact | `PolymorphEntityEffect*`, `PolymorphOnTriggerSystem`, `XAEPolymorphSystem` |
| Admin | `PolymorphCommand`, `AddPolymorphActionCommand` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Polymorph/Systems/PolymorphSystem.cs` | `PolymorphEntity`, `Revert`, actions |
| `PolymorphedEntityComponent` | Active polymorph state (`Reverted` flag) |
| `PolymorphableComponent` | Can receive polymorph actions |
| `Content.Shared/Polymorph/` | Prototypes, configuration, shared events |
| `XAEPolymorphSystem` | Artifact effect → polymorph (`ss14-xenoarchaeology`) |
| Kitsune (≠ this) | `Content.Server/_Fish/Kitsune/KitsuneTransformSystem.cs` |

## Public API (shape — re-read signatures)

```csharp
public EntityUid? PolymorphEntity(EntityUid uid, ProtoId<PolymorphPrototype> protoId)
public EntityUid? PolymorphEntity(EntityUid uid, PolymorphConfiguration configuration)
public EntityUid? Revert(Entity<PolymorphedEntityComponent?> ent)
public void CreatePolymorphAction(ProtoId<PolymorphPrototype> id, Entity<PolymorphableComponent> target)
public void RemovePolymorphAction(ProtoId<PolymorphPrototype> id, Entity<PolymorphableComponent> target)
```

## Procedures

1. **Enter** — resolve prototype / configuration, call `PolymorphEntity`; check nullable result.
2. **Leave** — `Revert` on the polymorphed entity; do not `Spawn` + manual component copy.
3. **Actions** — grant with `CreatePolymorphAction`, remove with `RemovePolymorphAction` (pairs with `ss14-actions`).
4. **Config** — re-read `PolymorphConfiguration` for inventory/gear/mind transfer before changing behavior.
5. **Artifact / chem / trigger** — keep those entry points calling into `PolymorphSystem`; do not fork a second swap path.

## MUST

1. `PolymorphEntity` / `Revert`.
2. Action grant/remove APIs.
3. Read configuration for inventory/mind transfer.

## MUST NOT

1. Calling `Revert` without resolving `PolymorphedEntityComponent`.
2. Documenting kitsune / Sunrise ability transforms as this system.
3. Claiming open loadout/species PRs as merged polymorph features.

## Related skills


- `ss14-species` — SpeciesPrototype, Fish IPC fields
- `ss14-mind` — mind transfer on entity swap
- `ss14-body` — organs after transform
- `ss14-actions` — AddAction / RemoveAction
- `ss14-xenoarchaeology` — XAEPolymorphSystem
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent polymorph APIs

## Antipatterns

- Dropping mind/session on revert.
- Spawning a new mob with `Spawn` and manually copying components instead of `PolymorphEntity`.
- Folding kitsune / Sunrise ability transforms into `PolymorphEntity` without reading those systems first.
