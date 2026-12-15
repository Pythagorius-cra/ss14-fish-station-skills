---
name: ss14-mechs
description: "MechSystem plus Fish and Sunrise partials for entry, brain camera, and mass scanner. Use when a mech pilot, module, or scanner changes."
type: knowledge
lifecycle: active
---

# Mechs

Shared mech equipment/energy APIs live on `SharedMechSystem`. Server `MechSystem` adds battery insert/remove. Fish entry helpers `CanEnterMech` / `TryEnterMech` are on `Content.Server/_Fish/Mech/MechSystem.Fish.cs` — not vanilla shared enter names alone.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Mech/EntitySystems/SharedMechSystem.cs` | Equipment / energy / UI |
| `Content.Server/Mech/Systems/MechSystem.cs` | Server battery / break |
| `Content.Server/_Fish/Mech/MechSystem.Fish.cs` | Fish enter API |
| Fish mech integration tests under `_Fish` | Entry / scanner coverage |

## Public API

From `SharedMechSystem` / server overrides:

```csharp
public virtual void BreakMech(EntityUid uid, MechComponent? component = null)
public void CycleEquipment(EntityUid uid, MechComponent? component = null)
public void InsertEquipment(EntityUid uid, EntityUid toInsert, MechComponent? component = null, /* ... */)
public void RemoveEquipment(EntityUid uid, EntityUid toRemove, MechComponent? component = null, /* ... */)
public virtual bool TryChangeEnergy(EntityUid uid, FixedPoint2 delta, MechComponent? component = null)
public void SetIntegrity(EntityUid uid, FixedPoint2 value, MechComponent? component = null)
public virtual void UpdateUserInterface(EntityUid uid, MechComponent? component = null)
```

From server `MechSystem`: `InsertBattery`, `RemoveBattery`.

From Fish `MechSystem.Fish.cs`:

```csharp
public bool TryEnterMech(Entity<MechComponent?> ent, EntityUid actor, EntityUid pilot)
public bool CanEnterMech(Entity<MechComponent?> ent, EntityUid actor, EntityUid pilot, bool quiet = true)
```

## Fish-specific notes

Mechs are not IPC module hosts (`ss14-ipc-borg-modules`). Brain camera / mass scanner Fish behaviors belong in Fish mech partials/tests. Prefer `PopupEntity` when `quiet: false`.

## MUST

1. Enter via Fish `CanEnterMech` / `TryEnterMech`.
2. Change energy with `TryChangeEnergy`; batteries via `InsertBattery` / `RemoveBattery`.
3. Break with `BreakMech` and refresh UI via `UpdateUserInterface`.

## MUST NOT

1. Piloting without the enter API.
2. Client-only energy changes.
3. Treating mechs as `FishIpcModuleHost`.

## Related skills

- `ss14-interaction-system` — interaction gates
- `ss14-power-apc` — power / blackout interactions
- `ss14-weapons-guns` — mech weapons if any
- `ss14-buckle` — ≠ mech entry
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — enter API lives on Fish partial

## Antipatterns

- Ignoring Fish mech tests under `IntegrationTests/_Fish`.
- Using obsolete `PopupClient`; prefer `PopupEntity`.
