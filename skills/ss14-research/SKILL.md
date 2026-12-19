---
name: ss14-research
description: "TechnologyDatabaseComponent and SharedResearchSystem unlocks, tiers, and lathe recipes. Use when a tech, discipline, or research console changes."
type: knowledge
lifecycle: active
---

# Research

`TechnologyDatabaseComponent` is `[NetworkedComponent]` with access limited to research/lathe systems. Server runtime is `ResearchSystem` (+ Client/Console/Server/Technology/PointSource partials). Lathe production still gates with `CanProduce` after `AddLatheRecipe`.

## Timeless rules

1. Unlock/check techs through `IsTechnologyAvailable` / `IsTechnologyUnlocked` / `TrySetMainDiscipline`.
2. Grant lathe recipes with `AddLatheRecipe`, then verify with `CanProduce` (`ss14-lathe`).
3. Keep client UI from writing `CurrentTechnologyCards` directly (component access attribute).
4. `MainDiscipline` locks other disciplines past a tier — write via `TrySetMainDiscipline`.
5. Do not document closed/unmerged “analyzer as point source” claims without re-checking master.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Shared API | `Content.Shared/Research/Systems/SharedResearchSystem.cs` |
| Database comp | `Content.Shared/Research/Components/TechnologyDatabaseComponent.cs` |
| Server / client / console comps | sibling components under `Content.Shared/Research/Components/` |
| Server root + partials | `Content.Server/Research/Systems/ResearchSystem*.cs` |
| Sunrise partial | `Content.Server/_Sunrise/Research/Systems/ResearchSystem.Sunrise.cs` |
| Fish UI | `Content.Client/_Fish/Research/UI/` — `FishResearchWindow.xaml` |
| Fish UI test | `Content.IntegrationTests/Tests/_Fish/Research/FishResearchWindowTest.cs` |
| Lathe link | `AddLatheRecipe` → `SharedLatheSystem.CanProduce` |

## Source of truth

| Path | Role |
| --- | --- |
| `SharedResearchSystem.cs` | Availability, unlock, discipline, lathe grant |
| `TechnologyDatabaseComponent.cs` | Networked tech state (access-limited) |
| `ResearchSystem*.cs` | Server runtime partials |
| Fish research window | Client BUI under `_Fish/Research/UI/` |
| Artifact points | `ss14-xenoarchaeology` — not closed `#350` |

## Public API (shape — re-read signatures)

```csharp
public List<TechnologyPrototype> GetAvailableTechnologies(/* ... */)
public bool IsTechnologyAvailable(TechnologyDatabaseComponent component, TechnologyPrototype tech, Dictionary<string, int>? disciplineTiers = null)
public Dictionary<string, int> GetDisciplineTiers(TechnologyDatabaseComponent component)
public bool IsTechnologyUnlocked(/* uid + proto or string */)
public void TrySetMainDiscipline(TechnologyPrototype prototype, EntityUid uid, TechnologyDatabaseComponent? component = null)
public void AddLatheRecipe(EntityUid uid, string recipe, TechnologyDatabaseComponent? component = null)
public void ClearTechs(EntityUid uid, TechnologyDatabaseComponent? comp = null)
```

## Procedures

1. **List / gate** — `GetAvailableTechnologies` / `IsTechnologyAvailable` with discipline tiers from `GetDisciplineTiers`.
2. **Unlock** — server research paths only; then `IsTechnologyUnlocked` for checks.
3. **Discipline** — `TrySetMainDiscipline` when locking a main path; never assign `MainDiscipline` from raw UI.
4. **Lathe** — `AddLatheRecipe` then lathe `CanProduce` (`ss14-lathe`).
5. **UI** — Fish window sends verified messages; assert UI in `WaitAssertion` after ticks (`ss14-fish-tests-authoring`, `ss14-verbs`).

## MUST

1. Availability/unlock/discipline APIs for tech changes.
2. `AddLatheRecipe` then lathe `CanProduce`.
3. Respect component access — no raw client writes to networked tech cards.

## MUST NOT

1. Assigning `MainDiscipline` from a UI handler without `TrySetMainDiscipline`.
2. Documenting unmerged analyzer point grants as master.
3. Expecting `ClearTechs` to delete lathe queue entities already producing.

## Related skills


- `ss14-lathe` — `CanProduce`, recipe packs
- `ss14-xenoarchaeology` — artifact points
- `ss14-pr-workflow` — tech / discipline prototypes
- `ss14-verbs` — Fish research window
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — closed PR claims

## Antipatterns

- Unlocking a tech by appending a string and skipping `IsTechnologyAvailable`.
- A Fish window that sends a raw technology id the server does not verify.
