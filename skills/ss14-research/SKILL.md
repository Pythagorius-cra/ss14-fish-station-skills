---
name: ss14-research
description: "TechnologyDatabaseComponent and SharedResearchSystem unlocks, tiers, and lathe recipes. Use when a tech, discipline, or research console changes."
type: knowledge
lifecycle: active
---

# Research

`Content.Shared/Research/Components/TechnologyDatabaseComponent.cs` is `[NetworkedComponent]` with access limited to `SharedResearchSystem` and `SharedLatheSystem`. Networked fields include `MainDiscipline`, `CurrentTechnologyCards`, `SupportedDisciplines`, and the unlocked technology id list.

`Content.Shared/Research/Systems/SharedResearchSystem.cs` methods that exist:

- `UpdateTechnologyCards`
- `IsTechnologyAvailable` takes the database, a `TechnologyPrototype`, and an optional discipline tier dictionary
- `GetHighestDisciplineTier` (component plus discipline id, or plus `TechDisciplinePrototype`)
- `IsTechnologyUnlocked` by prototype or by id
- `TrySetMainDiscipline`
- `TryRemoveTechnology` for a `ProtoId<TechnologyPrototype>` or a prototype
- `ClearTechs`
- `AddLatheRecipe`

The server type is `Content.Server/Research/Systems/ResearchSystem.cs`. Sunrise behavior is `Content.Server/_Sunrise/Research/Systems/ResearchSystem.Sunrise.cs`. Fish UI is `Content.Client/_Fish/Research/UI/FishResearchWindow.xaml`, `FishTechnologyCard.xaml`, and `FishResearchSheetlet.cs`. The test is `Content.IntegrationTests/Tests/_Fish/Research/FishResearchWindowTest.cs`.

`MainDiscipline` locks other disciplines past a tier. `TrySetMainDiscipline` is the write. Do not assign `MainDiscipline` from a UI message handler without that method, or the generated state and the lathe list diverge.

`AddLatheRecipe` is how a tech grants a recipe to this database. `SharedLatheSystem.CanProduce` is what the lathe checks afterward. A recipe that is only on the prototype pack and not added to the database will fail `CanProduce`.

PR #350, the destructive analyzer as a research-point source, was closed without merge. Do not document a Fish analyzer point grant as master behavior. Artifact points that do exist are under xenoarchaeology, not this PR.

## Related skills

- `ss14-xenoarchaeology` — SharedXenoArtifactSystem
- `ss14-lathe` — SharedLatheSystem.CanProduce
- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs

## Antipatterns

- Writing `CurrentTechnologyCards` from the client. The component access attribute is the server and shared research systems.
- Unlocking a tech by adding a string to the list and skipping `IsTechnologyAvailable`. Tier gates are in that method.
- Expecting `ClearTechs` to delete lathe recipe entities already queued. It clears the database. Check the lathe queue separately.
- A Fish window that sends a raw technology id the server does not pass through `IsTechnologyUnlocked` before production.
