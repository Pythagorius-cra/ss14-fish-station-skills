---
name: ss14-subfloor
description: "SubFloorHideSystem and tiles marked as subfloor. Use when pipes, wires, or a tile's subfloor flag change visibility."
type: knowledge
lifecycle: active
---

# Subfloor

Entities under floor tiles use `SubFloorHideComponent` driven by `SharedSubFloorHideSystem`. T-ray scanners use `SharedTrayScannerSystem` / `TrayScannerComponent` to reveal them. Mapping subfloor flags interact with wire/pipe visibility (`ss14-wires`, `ss14-mapping`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/SubFloor/SharedSubFloorHideSystem.cs` | Hide / appearance |
| `Content.Shared/SubFloor/SubFloorHideComponent.cs` | Hide flags |
| `Content.Shared/SubFloor/SharedTrayScannerSystem.cs` | T-ray |
| `TrayScannerComponent` / `TrayScannerUserComponent` / `TrayScanRevealComponent` | Scanner state |
| Tile prototypes / mapping | Subfloor covers |

## Public API

From `SharedSubFloorHideSystem`:

```csharp
public bool HasFloorCover(EntityUid gridUid, MapGridComponent grid, Vector2i position)
public void UpdateAppearance(/* entity + cover state */)
```

Enums: `SubFloorVisuals`, `SubfloorLayers`.

`SubFloorHideComponent` fields: `IsUnderCover`, `BlockInteractions` (default true), `BlockAmbience` (default true), `VisibleLayers`, `OriginalDrawDepth`.

Tray scanner: `SubfloorRevealAlpha = 0.8f`; component `Enabled`, `Mode` (`TrayScannerMode`), `Range` default `4f`.

## Fish-specific notes

Wire panels under floors still use wires systems once revealed (`ss14-wires`). Do not bypass `BlockInteractions` by inventing a second interaction path that ignores cover unless the tray reveal path already allows it.

## MUST

1. Update cover visuals through `UpdateAppearance` / hide system, not by deleting sprites.
2. Reveal via tray scanner systems / components.
3. Check `HasFloorCover` when deciding if something is under a tile.

## MUST NOT

1. Client-only unhide that leaves server interactions blocked inconsistently.
2. Setting `IsUnderCover` without appearance update.
3. Using subfloor hide as a substitute for PVS invisibility (`ss14-pvs-system`).

## Related skills

- `ss14-wires` — underfloor wires
- `ss14-mapping` — tiles / grids
- `ss14-device-linking` — linked underfloor devices
- `ss14-atmos-system` — pipes under floors
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent subfloor APIs

## Notes for agents

- `BlockAmbience` default true — revealing may need ambience re-enable via appearance updates.
- Tray `Range` default `4f`; do not hardcode a different reveal radius in random systems.
- Cross-link `ss14-mapping` for tile subfloor flags.

## Antipatterns

- Treating tray reveal as admin ghost sight.
- Leaving `OriginalDrawDepth` unrestored after reveal/hide cycles.
