---
name: ss14-species
description: "SpeciesPrototype fields, Fish ExcludeFromRandomSpecies, and the IPC body that is not a humanoid lung. Use when a playable species or random-species spawn changes."
type: knowledge
lifecycle: active
---

# Species

`Content.Shared/Humanoid/Prototypes/SpeciesPrototype.cs` is the prototype. Required data:

- `name`
- `roundStart`
- `prototype` (`EntProtoId` of the mob)
- `dollPrototype`
- `skinColoration`

Optional: `descriptor` (default `"humanoid"`), `defaultSkinTone`, `defaultHumanSkinTone` (default `20`), `maleFirstNames` (default `NamesFirstMale`), `femaleFirstNames` (default `NamesFirstFemale`). Sunrise moved last names into a partial. The base file's single `LastNames` field is commented out between `Sunrise edit start` and `Sunrise edit end`. Do not restore that field in the base file.

`roundStart` is whether the species appears in the character editor. It is not the same as `ExcludeFromRandomSpecies`.

## Fish partial

`Content.Shared/_Fish/Ipc/SpeciesPrototype.Fish.cs` adds:

```csharp
[DataField]
public bool ExcludeFromRandomSpecies { get; private set; }
```

The comment says this blocks `RandomSpecies` and ghost-role or antag spawns. Set it on IPC if random humanoid code is handing out IPC bodies. Do not also remove `roundStart` unless IPC should leave the editor.

The IPC mob YAML is `Resources/Prototypes/_Fish/Ipc/ipc.yml`. Battery, module host, and the zeroed respirator are documented in `ss14-ipc-borg-modules`. `Content.Shared/_Fish/Humanoid/FishRandomHumanoidRestrictions.cs` and `RandomHumanoidSettingsPrototype.Fish.cs` are the random-spawn restrictions. Antag profile loading has `Content.Shared/_Fish/Antag/SharedFishAntagRulesSystem.cs`.

## Other Fish species code that is on master

Kitsune is `Content.Server/_Fish/Kitsune/KitsuneTransformSystem.cs`, `KitsuneFireSystem.cs`, and `KitsuneFoxLightsSystem.cs`, with shared events in `Content.Shared/_Fish/Kitsune/`. Changelog entries describe a four-minute fox transform so the player is not ejected. Read the transform system before changing the duration. Do not invent a second timer.

PR #317 made kitsune tails visible in EVA and hardsuits. That is a clothing/sprite change, not `SpeciesPrototype`.

Planet-war species rules are `Content.Server/_Fish/PlanetWar/`. They are game rules, not `roundStart` flags. PR #581 (free species plus a Discord bug batch) was closed without merge.

## Related skills

- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-body` — BodySystem, surgery organs
- `ss14-preferences` — HumanoidCharacterProfile
- `ss14-loadouts-system` — roleLoadout; #683 IPC grants not merged

## Antipatterns

- Spawning `prototype` from the species proto with `SpawnEntity` and skipping humanoid appearance. The doll and the mob are different ids (`DollPrototype` versus `Prototype`).
- Using `ExcludeFromRandomSpecies` as the editor flag. Editors read `roundStart`.
- Copying the Sunrise last-name comment back into a required `LastNames` field.
- Giving IPC a lung by clearing `RespiratorImmunity`.
