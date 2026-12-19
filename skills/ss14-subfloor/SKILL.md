---
name: ss14-subfloor
description: "SubFloorHideSystem and tiles marked as subfloor. Use when pipes, wires, or a tile's subfloor flag change visibility."
type: knowledge
lifecycle: active
---

# Subfloor

Entities under floor tiles use `SubFloorHideComponent` driven by `SharedSubFloorHideSystem`. T-ray scanners use `SharedTrayScannerSystem` / `TrayScannerComponent` to reveal them. Tile flag `isSubfloor` on `ContentTileDefinition` decides whether a cell counts as cover.

## Timeless rules

1. Cover comes from tile `isSubfloor` / `HasFloorCover` — not from deleting sprites or inventing a second cover flag.
2. Visibility updates go through `UpdateAppearance` / hide system; restore `OriginalDrawDepth` across hide/reveal.
3. Reveal via tray scanner systems/components — do not client-only unhide while leaving server `BlockInteractions` stuck.
4. Subfloor hide is not PVS invisibility and not admin ghost sight (`ss14-surveillance`).
5. Prefer `PopupEntity` for player-facing tray/tool fails.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/SubFloor/SharedSubFloorHideSystem.cs` | Cover detection + appearance |
| `SubFloorHideComponent.cs` | Hide flags |
| `SharedTrayScannerSystem.cs` | T-ray reveal |
| `TrayScannerComponent` / `TrayScannerUserComponent` / `TrayScanRevealComponent` | Scanner state |
| `Content.Shared/Maps/ContentTileDefinition.cs` | `IsSubFloor` (`isSubfloor` YAML) |

Re-find: `rg HasFloorCover\|IsSubFloor Content.Shared/SubFloor Content.Shared/Maps`.

## Public API

```csharp
public bool HasFloorCover(EntityUid gridUid, MapGridComponent grid, Vector2i position)
public void UpdateAppearance(EntityUid uid, SubFloorHideComponent? hideComp = null, AppearanceComponent? appearance = null)
```

`HasFloorCover` returns true when the tile definition is **not** subfloor (`!tileDef.IsSubFloor`). Enums: `SubFloorVisuals`, `SubfloorLayers`.

`SubFloorHideComponent` fields: `IsUnderCover`, `BlockInteractions` (default true), `BlockAmbience` (default true), `VisibleLayers`, `OriginalDrawDepth`.

Tray scanner: `SubfloorRevealAlpha = 0.8f`; component `Enabled`, `Mode` (`TrayScannerMode`: All → Wiring → Piping cycle), `Range` default `4f`.

## Procedures

1. **Tile cover** — set `isSubfloor` on tile prototypes that should hide underfloor entities; do not invent a second cover flag in random systems.
2. **Visibility updates** — always go through `UpdateAppearance` / hide system after cover changes; restore `OriginalDrawDepth` across hide/reveal cycles.
3. **Reveal** — enable tray scanner components/modes; do not client-only unhide while leaving server `BlockInteractions` stuck.
4. **Interactions under cover** — honor `BlockInteractions` unless the tray reveal path already allows the interaction.
5. **Wires / pipes** — once revealed, use `ss14-wires` / atmos device systems; subfloor hide is not PVS invisibility (`ss14-surveillance`).

## MUST

1. Update cover visuals through `UpdateAppearance` / hide system.
2. Reveal via tray scanner systems / components.
3. Check `HasFloorCover` when deciding if something is under a tile.

## MUST NOT

1. Client-only unhide that leaves server interactions blocked inconsistently.
2. Setting `IsUnderCover` without appearance update.
3. Using subfloor hide as a substitute for PVS invisibility.
4. Hardcoding a reveal radius instead of `TrayScannerComponent.Range`.

## How to re-verify

| Concern | Search |
| --- | --- |
| Cover test | `HasFloorCover` + `ContentTileDefinition.IsSubFloor` |
| Appearance | `UpdateAppearance` on `SharedSubFloorHideSystem` |
| Tray | `SharedTrayScannerSystem`, `SubfloorRevealAlpha`, `TrayScannerMode` |
| Defaults | `BlockInteractions` / `BlockAmbience` true; tray `Range` 4f |

Subfloor hide is not admin sight and not PVS invisibility.

## Invariants

- Cover comes from tile `isSubfloor`, not from deleting sprites.
- Under cover, interactions/ambience stay blocked by component defaults until properly revealed.
- Tray modes cycle All/Wiring/Piping; range defaults to 4 tiles unless the component says otherwise.

## Related skills


- `ss14-wires` — underfloor wires
- `ss14-mapping` — tiles / grids
- `ss14-device-linking` — linked underfloor devices
- `ss14-power-apc` — pipes under floors
- `ss14-surveillance` — visibility ≠ subfloor hide
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent subfloor APIs

## Antipatterns

- Treating tray reveal as admin ghost sight.
- Leaving `OriginalDrawDepth` unrestored after reveal/hide cycles.
- Bypassing `BlockInteractions` with a second interaction path that ignores cover.
