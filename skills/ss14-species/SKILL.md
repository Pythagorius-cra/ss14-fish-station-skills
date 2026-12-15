---
name: ss14-species
description: "SpeciesPrototype fields, Fish ExcludeFromRandomSpecies, and the IPC body that is not a humanoid lung. Use when a playable species or random-species spawn changes."
type: knowledge
lifecycle: active
---

# Species

`SpeciesPrototype` defines playable species. `roundStart` controls character editor visibility; `ExcludeFromRandomSpecies` (Fish) blocks random/ghost/antag humanoid picks. Doll prototype ≠ mob prototype. Kitsune transform is a Fish ability system, not `PolymorphSystem`.

## Timeless rules

1. Distinguish `roundStart` (character editor) from Fish `ExcludeFromRandomSpecies` (random/ghost/antag picks) — never treat them as the same flag.
2. Spawn the mob via species `prototype`; appearance via doll / `HumanoidCharacterProfile` (`ss14-preferences`).
3. Keep IPC asphyxiation zeroed via respirator immunity — do not “fix” IPC by adding lungs (`ss14-ipc-borg-modules`).
4. Do not document kitsune as `PolymorphSystem` (`ss14-polymorph`).
5. Do not claim open drafts `#681` / `#683` as merged species/loadout work.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Base species proto | `Content.Shared/Humanoid/Prototypes/SpeciesPrototype.cs` |
| Fish random exclude | `Content.Shared/_Fish/Ipc/SpeciesPrototype.Fish.cs` — `ExcludeFromRandomSpecies` |
| Sunrise last-name partial | `Content.Shared/_Sunrise/Humanoid/SpeciesPrototype.Sunrise.cs` |
| IPC body | `Resources/Prototypes/_Fish/Ipc/ipc.yml` |
| Random / antag gates | `FishRandomHumanoidRestrictions.cs`, `SharedFishAntagRulesSystem.cs` |
| Kitsune (≠ polymorph) | `Content.Server/_Fish/Kitsune/KitsuneTransformSystem.cs` |
| Loadout / job gates | `SpeciesLoadoutEffect`, `SpeciesRequirement` (+ server system) |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Humanoid/Prototypes/SpeciesPrototype.cs` | Base species proto |
| `Content.Shared/_Fish/Ipc/SpeciesPrototype.Fish.cs` | `ExcludeFromRandomSpecies` |
| `Content.Shared/_Sunrise/Humanoid/SpeciesPrototype.Sunrise.cs` | Sunrise last-name partial |
| `Resources/Prototypes/_Fish/Ipc/ipc.yml` | IPC mob |
| `Content.Shared/_Fish/Humanoid/FishRandomHumanoidRestrictions.cs` | Random restrictions |
| `Content.Shared/_Fish/Antag/SharedFishAntagRulesSystem.cs` | Antag species rules |
| `Content.Server/_Fish/Kitsune/KitsuneTransformSystem.cs` | Kitsune transform |
| `Content.Server/_Fish/PlanetWar/` | Planet-war species **rules** |
| `Content.Shared/Preferences/Loadouts/Effects/SpeciesLoadoutEffect.cs` | Loadout gate |
| `Content.Shared/Roles/JobRequirement/SpeciesRequirement.cs` | Job requirement |

## Public API

`SpeciesPrototype` required data fields: `name`, `roundStart`, `prototype` (`EntProtoId` mob), `dollPrototype`, `skinColoration`. Optional: `descriptor` (default `"humanoid"`), `defaultSkinTone`, `defaultHumanSkinTone` (default `20`), `maleFirstNames` / `femaleFirstNames` (defaults `NamesFirstMale` / `NamesFirstFemale`). Sunrise moved last names into a partial — base `LastNames` is commented between Sunrise edit markers; do not restore it in the base file.

Fish partial:

```csharp
[DataField]
public bool ExcludeFromRandomSpecies { get; private set; }
```

Loadout/job gates use `SpeciesLoadoutEffect` and `SpeciesRequirement` (plus server `SpeciesRequirementSystem`). Store buyer gates: `BuyerSpeciesCondition`.

## Fish-specific notes

Set `ExcludeFromRandomSpecies` on IPC if random humanoid code hands out IPC bodies — do not also clear `roundStart` unless IPC should leave the editor. Kitsune: four-minute fox transform so the player is not ejected — read `KitsuneTransformSystem` before changing duration. PR #317 = kitsune tails in EVA (clothing/sprite), not `SpeciesPrototype`. Planet-war species logic is game rules (`ss14-game-rules`), not `roundStart`. PR #581 closed without merge. Do not claim open `#681`/`#683` as merged species/loadout work.

## MUST

1. Distinguish `roundStart` (editor) from `ExcludeFromRandomSpecies` (random/antag).
2. Spawn the mob via species `prototype`, appearance via doll/`HumanoidCharacterProfile` (`ss14-preferences`).
3. Keep IPC asphyxiation zeroed via respirator immunity — do not add lungs by clearing immunity.

## MUST NOT

1. Using `ExcludeFromRandomSpecies` as the editor flag.
2. Copying Sunrise last-name comments back into a required base `LastNames` field.
3. Documenting kitsune as `PolymorphSystem`.

## Related skills

- `ss14-ipc-borg-modules` — IPC battery / modules / respirator
- `ss14-medical` — analyzer / welding heal
- `ss14-body` — body graphs
- `ss14-preferences` — profiles
- `ss14-loadouts-system` — species loadout effects; #683 not merged
- `ss14-polymorph` — ≠ kitsune
- `ss14-game-rules` — planet war / antag
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR / IPC myths

## Antipatterns

- Spawning `prototype` and skipping humanoid appearance (doll vs mob ids).
- Giving IPC a lung by clearing `RespiratorImmunity`.
- Banning antags with `ExcludeFromRandomSpecies` instead of antag prototypes / `SharedFishAntagRulesSystem`.
