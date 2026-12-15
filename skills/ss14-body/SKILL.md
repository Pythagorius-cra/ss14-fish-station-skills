---
name: ss14-body
description: "BodySystem organ relay and Starlight surgery organs. Use when a limb, organ, or body prototype changes."
type: knowledge
lifecycle: active
---

# Body

`Content.Shared/Body/BodySystem.cs` is the body, with `BodySystem.Relay.cs` and `BodySystem.Compatibility.cs`. Visuals are `SharedVisualBodySystem`. Sunrise extends this in `Content.Shared/_Sunrise/Body/BodySystem.Sunrise.cs` and `Content.Shared/_Sunrise/Humanoid/SunriseHumanoidBodySystem.cs`.

Surgery organs are `Content.Server/_Starlight/Medical/Surgery/OrganSystem.cs` and `SharedSurgerySystem.NuBody.cs`. Fish surgery UI reads that body. It does not replace `BodySystem`.

IPC `ipc.yml` says the chassis has no limbs in the module comment (`без суставов — лимбов нет` on `modules.yml`). Do not attach a humanoid organ set to the IPC and also install `FishIpcModule` boards. Modules are the upgrade path. Organs are the surgery path.

`FishWeldingHealable` repairs mechanical damage on that chassis. It is not an organ.

## Related skills

- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-species` — SpeciesPrototype, IPC respirator
- `ss14-chemistry` — solutions and ReactionPrototype
- `ss14-implants` — SharedImplanterSystem

## Antipatterns

- Spawning organs into `FishIpcModuleHost`. The host whitelist is tag `FishIpcModule`.
- Editing `BodySystem.cs` for a Fish window refresh. The refresh partial is `Content.Client/_Fish/Medical/Surgery/SurgeryBui.Refresh.cs`.
- Assuming every species has a lung because `Respirator` is on the IPC. The damage values are zero.
