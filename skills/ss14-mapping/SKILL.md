---
name: ss14-mapping
description: "MappingSystem autosave, tile definitions, transparent grid collision, and map validation. Use when a map, tile, or grid fixture changes."
type: knowledge
lifecycle: active
---

# Mapping

Server `Content.Server/Mapping/MappingSystem.cs` owns **autosave** (`ToggleAutosave`, CVars `AutosaveEnabled` / `AutosaveInterval` / `AutosaveDirectory`). Client `Content.Client/Mapping/MappingSystem.cs` is the editor companion — it is **not** the authoritative saver. Map id renames on load go through `Content.Server/Maps/MapMigrationSystem.cs`.

CI: `.github/workflows/validate_mapfiles.yml`, map renderer `.github/workflows/build-map-renderer.yml` / project `Content.MapRenderer`. Do not hand-edit a generated render and treat it as source. Re-`rg name:` under `.github/workflows` if workflow filenames move.

## Timeless rules

1. Authoritative map save is **server** MappingSystem — not the client editor alone.
2. Transparent empty cells may overlap grids; dense `FullTileMask` blockers restore collision.
3. Tile id strings are persisted in map files — renames need `MapMigrationSystem`.
4. Transparent collision is not an FTL or atmos seal mechanic (`PreventFTLComponent` is separate).
5. Grid welding produces a saved layout only after merge — do not ship “two grids + note”.

## Transparent tiles (Fish)

`ContentTileDefinition` (`Content.Shared/Maps/ContentTileDefinition.cs`) exposes `EnableGridCollision` (YAML `enableGridCollision`, default `true`). Fish tile:

`Resources/Prototypes/_Fish/Tiles/transparent.yml` — id `FloorTransparent`, `enableGridCollision: false`, `baseTurf: Space`, `sturdy: true`, `deconstructTools: [ Prying ]`, `itemDrop: SheetGlass1`. Locale key `tiles-transparent-floor` is a loc id (unlike entity `name` English strings).

`Content.Shared/_Fish/Maps/GridTileCollisionSystem.cs` cancels grid-grid `PreventCollideEvent` on those tiles unless a fixture in `CollisionGroup.FullTileMask` occupies the cell. Engine also needs `ITileDefinition.EnableGridCollision` on the RobustToolbox commit Fish pins.

```
Empty FloorTransparent cell → grids may overlap
Wall / closed airlock (FullTileMask) → collision returns
Open airlock → pass-through again
```

Placing the tile does **not** delete the grid. Mappers who want a window to block shuttles need a dense blocker, not only the transparent turf. Test: `Content.IntegrationTests/Tests/_Fish/TransparentTileGridCollisionTest.cs`.

### MUST / MUST NOT (transparent)

1. MUST keep `enableGridCollision: false` only on tiles that should be non-hard for empty cells.
2. MUST rely on Impassable / HighImpassable anchored blockers for walls and closed airlocks.
3. MUST NOT rename `FloorTransparent` without `MapMigrationSystem`.
4. MUST NOT treat this flag as `PreventFTLComponent` (`ss14-shuttles`).

## Grid welding

Not a tile flag. `Content.Server/_Fish/GridWelding/GridWeldingSystem.cs` (+ `.Merge.cs`), atmos side `AtmosphereSystem.GridWelding.cs`, tests under `Content.IntegrationTests/Tests/_Fish/GridWelding/`. Save maps **after** the weld if the shipped layout depends on a single grid.

## Procedures

1. **New tile id** — prototype + textures + locales; if replacing an old id, add a migration entry.
2. **Collision change** — prefer data on `ContentTileDefinition` + `GridTileCollisionSystem` queries; avoid regenerating whole-grid fixtures every tick (`ss14-ecs-systems` hot-path notes).
3. **Autosave** — toggle via server MappingSystem / console; verify `TrySaveMap` path under the configured autosave directory.
4. **Validation** — run mapfile workflow expectations; do not commit renderer output as map source.

## How to re-verify

| Concern | Search |
| --- | --- |
| Tile collision flag | `rg EnableGridCollision Content.Shared/Maps Content.Shared/_Fish/Maps` |
| Transparent prototype | `Resources/Prototypes/_Fish/Tiles/transparent.yml` |
| Autosave | `rg ToggleAutosave\|AutosaveEnabled Content.Server/Mapping` |
| Id renames | `MapMigrationSystem` under `Content.Server/Maps` |
| CI | `.github/workflows/validate_mapfiles.yml` |

## Invariants that should survive renames

- Transparent empty cells may overlap grids; dense `FullTileMask` blockers restore collision.
- Tile id strings are persisted in map files — renames need migration.
- Autosave authority is server-side; client MappingSystem is editor UX only.
- Transparent collision is not an FTL or atmos seal mechanic.
- Grid welding produces a saved layout only after merge; do not ship “two grids + note”.

Integration coverage for transparent tiles: `TransparentTileGridCollisionTest` (empty / wall / airlock open-close / steel). Re-run or extend that test when changing the collide cancel rules.

## Related skills

- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-shuttles` — CanFTL, docking, ObrCallSystem
- `ss14-subfloor` — SubFloorHideSystem
- `ss14-construction` — constructionGraph, flatpacks
- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-doors` — DoorSystem and bolts (closed airlock as dense blocker)
- `ss14-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do
- `ss14-skill-router` — symptom → skill entry map
- `ss14-anti-hallucination` — FloorTransparent naming / FTL myths
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates

## Antipatterns

- `enableGridCollision: false` on a wall tile (walls are the dense blockers).
- Renaming `FloorTransparent` without migration.
- Expecting client MappingSystem to autosave the live map.
- Using transparent tiles as an FTL block.
