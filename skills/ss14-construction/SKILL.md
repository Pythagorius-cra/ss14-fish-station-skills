---
name: ss14-construction
description: "Construction graphs, ConstructionSystem partials, and flatpacks. Use when adding a craft recipe or a machine frame."
type: knowledge
lifecycle: active
---

# Construction

Graphs are prototypes (`ConstructionGraphPrototype`). Runtime is server `ConstructionSystem` (`sealed partial` of `SharedConstructionSystem`) with Graph/Guided/Machine partials. Flatpacks are `FlatpackSystem` / `SharedFlatpackSystem`. Step `doAfter` seconds use the construction do-after path, not cuff `UnCuffDoAfterEvent`.

## Timeless rules

1. **Advance graphs through `ChangeNode` / `ChangeGraph` helpers**, not by writing `ConstructionComponent` node strings alone.
2. **Step `doAfter` is construction-owned**, not cuff `UnCuffDoAfterEvent` (`ss14-doafter-system`).
3. **Flatpacks use Flatpack systems** — do not invent a second unpack pipeline.
4. **Fish craft/flatpack tests** live under `Content.IntegrationTests/Tests/_Fish/` — extend them rather than inventing parallel suites.
5. **Prototype graphs need YAML + locales** (`ss14-yaml-prototypes`, `ss14-localization`).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Graph API | `ConstructionSystem.Graph.cs` — `ChangeNode`, `GetCurrentGraph` |
| Flatpacks | `FlatpackSystem.cs` / `SharedFlatpackSystem.cs` |
| Fish tests | `Content.IntegrationTests/Tests/_Fish/Construction/`, `FishCraftingTests.cs` |
| Example improvised graph | `Resources/Prototypes/Recipes/Crafting/Graphs/improvised/makeshifthandcuffs.yml` |
| Fish graphs | `Resources/Prototypes/_Fish/` — construction / craft |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Construction/ConstructionSystem.cs` | Root |
| `ConstructionSystem.Graph.cs` | Node/edge/change API |
| `ConstructionSystem.Guided.cs` | Guided construction |
| `ConstructionSystem.Machine.cs` | Machine frames |
| `Content.Shared/Construction/SharedConstructionSystem.cs` | Shared helpers |
| `Content.Shared/Construction/Prototypes/ConstructionGraphPrototype.cs` | Graph proto |
| `Content.Shared/Construction/Prototypes/ConstructionPrototype.cs` | Construction proto |
| `Content.Shared/Construction/Steps/*.cs` | Step types (material/tool/tag/…) |
| `Content.Server/Construction/FlatpackSystem.cs` | Flatpacks |
| `Content.Shared/Construction/SharedFlatpackSystem.cs` | Shared flatpack |
| `Content.IntegrationTests/Tests/_Fish/Construction/FlatpackTest.cs` | Flatpack test |
| `Content.IntegrationTests/Tests/_Fish/FishCraftingTests.cs` | Crafting tests |

## Public API

From `ConstructionSystem.Graph`:

```csharp
public bool AddContainer(EntityUid uid, string container, ConstructionComponent? construction = null)
public ConstructionGraphPrototype? GetCurrentGraph(EntityUid uid, ConstructionComponent? construction = null)
public ConstructionGraphNode? GetCurrentNode / GetCurrentEdge / GetCurrentStep / GetTargetNode / GetTargetEdge
public (ConstructionGraphNode?, ConstructionGraphEdge?) GetCurrentNodeAndEdge(...)
public (ConstructionGraphEdge? edge, ConstructionGraphStep? step) GetCurrentEdgeAndStep(...)
public ConstructionGraphNode? GetNodeFromGraph(ConstructionGraphPrototype graph, string id)
public ConstructionGraphEdge? GetEdgeFromNode(ConstructionGraphNode node, int index)
public ConstructionGraphStep? GetStepFromEdge(ConstructionGraphEdge edge, int index)
public bool ChangeNode(EntityUid uid, EntityUid? userUid, string id, bool performActions = true, ConstructionComponent? construction = null)
public bool ChangeGraph(EntityUid uid, EntityUid? userUid, string graphId, string nodeId, bool performActions = true, ConstructionComponent? construction = null)
```

Events: `ConstructionChangeEntityEvent(New, Old)`, `AfterConstructionChangeEntityEvent(Graph, CurrentNode, PreviousNode)`.

Shared: `GetPredicate`, `GetExamineName`. Graph `start` defaults to `"start"`; empty node names throw `InvalidDataException` including the graph id.

## Fish-specific notes

Example graph `makeshifthandcuffs` (vanilla id — do not rename): Cable×15 `doAfter: 5` → node `cuffscable` entity `Cablecuffs`. Entity `Construction` component must set `graph` + `node` matching a key in `Nodes`. `Cablecuffs` `breakoutTime: 3` is independent of craft time. New Fish graphs under `Resources/Prototypes/_Fish/` with Fish id prefix. Preferences store construction favorites via `SetConstructionFavorites` (`ss14-preferences`).

## MUST

1. Advance machines/crafts with `ChangeNode` / `ChangeGraph`, not by spawning the finished machine ad-hoc.
2. Keep entity `Construction.node` equal to a real graph node key.
3. Assert new Fish recipes in `FishCraftingTests` (spawn materials in `WaitPost`, assert in `WaitAssertion`).

## MUST NOT

1. Empty graph node names.
2. Changing `Handcuff.breakoutTime` inside the graph YAML.
3. Completing a machine frame by spawning the machine outside `ConstructionSystem.Machine`.

## Related skills

- `ss14-yaml-prototypes` — graph YAML / Fish ids
- `ss14-doafter-system` — step timers vs cuff do-after
- `ss14-stacks` — material stacks
- `ss14-lathe` — machine recipes vs craft graphs
- `ss14-preferences` — construction favorites
- `ss14-interaction-system` — interaction gates
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent graph APIs

## Antipatterns

- `entity:` on a node pointing at a missing prototype.
- Treating construction `doAfter` as `UnCuffDoAfterEvent`.
- Skipping `performActions: true` when node actions must run, then wondering why the entity did not swap.
