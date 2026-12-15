---
name: ss14-implants
description: "SharedImplanterSystem and Fish IPC implant tests. Use when an implant, implanter, or thermal implant changes."
type: knowledge
lifecycle: active
---

# Implants

`Content.Shared/Implants/SharedImplanterSystem.cs` is the implanter. `SharedFishIpcSystem` already imports `Content.Shared.Implants`. IPC implant coverage is `Content.IntegrationTests/Tests/_Fish/Ipc/FishIpcImplantTest.cs`.

Thermal implants that Fish tests separately are `Content.IntegrationTests/Tests/_Fish/Graphics/FishThermalImplantTest.cs`. The overlay is `FishThermalWorldOverlay`. An implant that adds vision should drive that client system, not spawn a second overlay.

`FishIpcModuleNightVision` is a chassis module, not an implant. It uses `exclusionGroup: vision` and loses to a second vision module. An implant in the implant slot does not consume `maxModules`.

Redspace survive objectives showed up as `Content.IntegrationTests/Tests/_Fish/Objectives/RedspaceImplantSurviveTest.cs`. That test is the contract for that implant's objective. Do not encode the survive rule only in the implanter.

## Related skills

- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-body` — BodySystem, surgery organs
- `ss14-mind` — SharedMindSystem, objectives

## Antipatterns

- Inserting an implant with `CanInsertModule`. Wrong container.
- Drawing `FishIpc.drainPerSecond` for an implant that has its own power cell. Read the implant component before sharing the chassis drain.
- Adding a vision implant and a vision module and expecting both overlays. The module exclusion group does not see implants. Check `FishVisionTest` before stacking overlays.
