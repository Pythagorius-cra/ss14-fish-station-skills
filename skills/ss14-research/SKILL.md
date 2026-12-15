---
name: ss14-research
description: "TechnologyDatabaseComponent and SharedResearchSystem unlocks, tiers, and lathe recipes. Use when a tech, discipline, or research console changes."
type: knowledge
lifecycle: active
---

# Research

`TechnologyDatabaseComponent` is `[NetworkedComponent]` with access limited to `SharedResearchSystem` and `SharedLatheSystem`. Networked fields include `MainDiscipline`, `CurrentTechnologyCards`, `SupportedDisciplines`, and the unlocked technology id list. Server runtime is `ResearchSystem` (+ Client/Console/Server/Technology/PointSource partials).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Research/Systems/SharedResearchSystem.cs` | Unlock / tier / lathe recipe API |
| `Content.Shared/Research/Components/TechnologyDatabaseComponent.cs` | Networked database |
| `Content.Shared/Research/Components/ResearchServerComponent.cs` | Server |
| `Content.Shared/Research/Components/ResearchClientComponent.cs` | Client device |
| `Content.Shared/Research/Components/SharedResearchConsoleComponent.cs` | Console |
| `Content.Server/Research/Systems/ResearchSystem.cs` | Server root |
| `ResearchSystem.Technology.cs` / `.Client.cs` / `.Console.cs` / `.Server.cs` / `.PointSource.cs` | Partials |
| `Content.Server/_Sunrise/Research/Systems/ResearchSystem.Sunrise.cs` | Sunrise |
| `Content.Client/_Fish/Research/UI/FishResearchWindow.xaml` | Fish UI |
| `Content.IntegrationTests/Tests/_Fish/Research/FishResearchWindowTest.cs` | Fish UI test |

## Public API

From `SharedResearchSystem`:

```csharp
public void UpdateTechnologyCards(EntityUid uid, TechnologyDatabaseComponent? component = null)
public List<TechnologyPrototype> GetAvailableTechnologies(EntityUid uid, TechnologyDatabaseComponent? component = null)
public bool IsTechnologyAvailable(TechnologyDatabaseComponent component, TechnologyPrototype tech, Dictionary<string, int>? disciplineTiers = null)
public Dictionary<string, int> GetDisciplineTiers(TechnologyDatabaseComponent component)
public int GetHighestDisciplineTier(TechnologyDatabaseComponent component, string disciplineId)
public int GetHighestDisciplineTier(TechnologyDatabaseComponent component, TechDisciplinePrototype techDiscipline)
public FormattedMessage GetTechnologyDescription(/* ... */)
public bool IsTechnologyUnlocked(EntityUid uid, TechnologyPrototype technology, TechnologyDatabaseComponent? component = null)
public bool IsTechnologyUnlocked(EntityUid uid, string technologyId, TechnologyDatabaseComponent? component = null)
public void TrySetMainDiscipline(TechnologyPrototype prototype, EntityUid uid, TechnologyDatabaseComponent? component = null)
public bool TryRemoveTechnology(/* ProtoId or TechnologyPrototype */)
public void ClearTechs(EntityUid uid, TechnologyDatabaseComponent? comp = null)
public void AddLatheRecipe(EntityUid uid, string recipe, TechnologyDatabaseComponent? component = null)
```

From `ResearchSystem`:

```csharp
public bool TryGetServerById(EntityUid client, int id, out EntityUid? serverUid, out ResearchServerComponent? serverComponent)
public string[] GetServerNames(EntityUid client)
public int[] GetServerIds(EntityUid client)
public HashSet<Entity<ResearchServerComponent>> GetServers(EntityUid client)
```

`MainDiscipline` locks other disciplines past a tier — write via `TrySetMainDiscipline`. `AddLatheRecipe` grants a recipe to this database; lathe then uses `SharedLatheSystem.CanProduce`.

## Fish-specific notes

Fish UI: `FishResearchWindow.xaml`, `FishTechnologyCard.xaml`, `FishResearchSheetlet.cs`. PR #350 (destructive analyzer as research-point source) was **closed without merge** — do not document a Fish analyzer point grant as master. Artifact points that exist are under xenoarchaeology.

## MUST

1. Unlock/check techs through `IsTechnologyAvailable` / `IsTechnologyUnlocked` / `TrySetMainDiscipline`.
2. Grant lathe recipes with `AddLatheRecipe`, then verify with `CanProduce`.
3. Keep client UI from writing `CurrentTechnologyCards` directly (component access attribute).

## MUST NOT

1. Assigning `MainDiscipline` from a UI handler without `TrySetMainDiscipline`.
2. Documenting closed PR #350 analyzer points as merged.
3. Expecting `ClearTechs` to delete lathe queue entities already producing.

## Related skills

- `ss14-lathe` — `CanProduce`, recipe packs
- `ss14-xenoarchaeology` — artifact points
- `ss14-yaml-prototypes` — tech / discipline prototypes
- `ss14-ui-hud` — Fish research window
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed PR claims

## Antipatterns

- Writing `CurrentTechnologyCards` from the client.
- Unlocking a tech by appending a string and skipping `IsTechnologyAvailable`.
- A Fish window that sends a raw technology id the server does not verify before production.
