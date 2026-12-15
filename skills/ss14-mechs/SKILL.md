---
name: ss14-mechs
description: "MechSystem plus Fish and Sunrise partials for entry, brain camera, and mass scanner. Use when a mech pilot, module, or scanner changes."
type: knowledge
lifecycle: active
---

# Mechs

Shared mech equipment/energy APIs live on `SharedMechSystem`. Server `MechSystem` adds battery insert/remove. Fish entry helpers `CanEnterMech` / `TryEnterMech` are on the Fish partial — not vanilla shared enter names alone.

## Timeless rules

1. Enter via Fish `CanEnterMech` / `TryEnterMech`.
2. Change energy with `TryChangeEnergy`; batteries via `InsertBattery` / `RemoveBattery`.
3. Break with `BreakMech` and refresh UI via `UpdateUserInterface`.
4. Mechs are not `FishIpcModuleHost`.
5. Prefer `PopupEntity` when `quiet: false`.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Shared equipment / energy / UI | `Content.Shared/Mech/EntitySystems/SharedMechSystem.cs` |
| Server battery / break | `Content.Server/Mech/Systems/MechSystem.cs` |
| Fish enter API | `Content.Server/_Fish/Mech/MechSystem.Fish.cs` — `CanEnterMech`, `TryEnterMech` |
| Tests | `Content.IntegrationTests/Tests/_Fish/Mech/` — entry / brain / camera / mass scanner |

## Public API (shape — re-read signatures)

```csharp
public virtual void BreakMech(EntityUid uid, MechComponent? component = null)
public void CycleEquipment(/* ... */)
public void InsertEquipment(/* ... */)
public void RemoveEquipment(/* ... */)
public virtual bool TryChangeEnergy(EntityUid uid, FixedPoint2 delta, MechComponent? component = null)
public void SetIntegrity(/* ... */)
public virtual void UpdateUserInterface(/* ... */)
// server
public void InsertBattery(/* ... */)
public void RemoveBattery(/* ... */)
// Fish
public bool TryEnterMech(Entity<MechComponent?> ent, EntityUid actor, EntityUid pilot)
public bool CanEnterMech(Entity<MechComponent?> ent, EntityUid actor, EntityUid pilot, bool quiet = true)
```

## MUST

1. Enter via Fish enter APIs.
2. Mutate energy/batteries through mech APIs.
3. Refresh UI after break/equipment changes.

## MUST NOT

1. Piloting without the enter API.
2. Client-only energy changes.
3. Treating mechs as IPC module hosts.

## Related skills

- `ss14-interaction-system` — interaction gates
- `ss14-power-apc` — power / blackout interactions
- `ss14-weapons-guns` — mech weapons if any
- `ss14-buckle` — ≠ mech entry
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — enter API lives on Fish partial

## Antipatterns

- Ignoring Fish mech tests under `IntegrationTests/Tests/_Fish/Mech`.
