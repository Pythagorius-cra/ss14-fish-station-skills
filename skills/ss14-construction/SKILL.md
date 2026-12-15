---
name: ss14-construction
description: "Construction graphs, ConstructionSystem partials, and flatpacks. Use when adding a craft recipe or a machine frame."
type: knowledge
lifecycle: active
---

# Construction

Graphs are prototypes. The runtime is `Content.Server/Construction/ConstructionSystem.cs`, a `sealed partial` of `SharedConstructionSystem`. Partials next to it include `ConstructionSystem.Graph.cs`, `ConstructionSystem.Guided.cs`, and `ConstructionSystem.Machine.cs`. Flatpacks are `Content.Server/Construction/FlatpackSystem.cs` and `Content.Shared/Construction/SharedFlatpackSystem.cs`, with `FlatpackComponent` and `FlatpackCreatorComponent`. The Fish test is `Content.IntegrationTests/Tests/_Fish/Construction/FlatpackTest.cs`. Crafting coverage is `Content.IntegrationTests/Tests/_Fish/FishCraftingTests.cs`.

`ConstructionGraphPrototype` is `Content.Shared/Construction/Prototypes/ConstructionGraphPrototype.cs`. `start` defaults to `"start"`. `AfterDeserialization` throws `InvalidDataException` if a node name is null or empty, and the message includes the graph id.

## A graph that is wired to an entity

`Resources/Prototypes/Recipes/Crafting/Graphs/improvised/makeshifthandcuffs.yml`:

```yaml
- type: constructionGraph
  id: makeshifthandcuffs
  start: start
  graph:
    - node: start
      edges:
        - to: cuffscable
          steps:
            - material: Cable
              amount: 15
              doAfter: 5
    - node: cuffscable
      entity: Cablecuffs
```

`Cablecuffs` in `Resources/Prototypes/Entities/Objects/Misc/handcuffs.yml` has:

```yaml
- type: Construction
  graph: makeshifthandcuffs
  node: cuffscable
```

The node string on the entity has to be a key in `Nodes`. Deconstruction walks back along edges. `doAfter: 5` is seconds for that step and uses the construction do-after, not `UnCuffDoAfterEvent`. `Cablecuffs` also sets `breakoutTime: 3`, which is independent of the craft time.

## Fish files

New graphs go under `Resources/Prototypes/_Fish/` with an id that starts with `Fish` when the prototype is new. The makeshift graph is vanilla and keeps the id `makeshifthandcuffs`. Do not rename it.

`FishCraftingTests` is the place to assert a new Fish recipe spawns the entity named by the target node. Follow `ss14-tests-authoring`: spawn materials in `WaitPost`, assert the result in `WaitAssertion`.

## Related skills

- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs
- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-stacks` — SharedStackSystem
- `ss14-lathe` — SharedLatheSystem.CanProduce
- `ss14-interaction-system` — HandOfferSystem.CanHandOff

## Antipatterns

- A graph node with an empty name. Deserialization throws.
- `entity:` on a node pointing at a prototype that does not exist. The linter catches missing parents. A missing entity id on a node fails when the step completes.
- Changing `Cablecuffs` breakout time inside the graph file. That field is on the `Handcuff` component.
- Completing a machine frame by spawning the machine in a system instead of advancing the graph node. `ConstructionSystem.Machine.cs` is the path that already does this.
