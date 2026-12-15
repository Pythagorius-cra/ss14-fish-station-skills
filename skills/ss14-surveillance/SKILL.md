---
name: ss14-surveillance
description: "SurveillanceCameraSystem and how it differs from ObrNadzor eyes. Use when a camera, monitor, or security eye changes."
type: knowledge
lifecycle: active
---

# Surveillance cameras

`Content.Server/SurveillanceCamera/Systems/SurveillanceCameraSystem.cs` and `SurveillanceCameraSystem.Collide.cs` are the camera. Shared types are `Content.Shared/SurveillanceCamera/SharedSurveillanceCameraSystem.cs`. The client is `Content.Client/SurveillanceCamera/SurveillanceCameraSystem.cs`.

For the Fish oversight console eye (observe + takeover), read `ss14-obr-nadzor` — it deliberately does **not** ride this camera network. ObrNadzor does not use this system for the takeover eye. `TryStartTakeover` spawns `RemoteEntityProto`, adds `ObrNadzorEyeComponent`, and calls `SetEye` with the mover relay. `EndSession` calls `RemoveEye`. CodeRabbit asked that relay teardown use `RemoveRelay` rather than deleting `RelayInputMoverComponent` by itself. The observe partial is `ObrNadzorSystem.Observe.cs`.

A security camera that should appear on the camera monitor stays on `SurveillanceCameraSystem`. A one-session admin eye stays on the nadzor eye. Mixing them leaves a camera network entity in the operator's eye.

PVS still applies to whichever eye is active. Do not `AddForceSend` the whole station.

## Related skills

- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-pvs-system` — PvsSystem, ExpandPvsEvent, AddForceSend
- `ss14-graphics-system` — Appearance, Fish bloom/vision overlays
- `ss14-virtual-items` — VirtualItem / Unremoveable vs borg hands

## Antipatterns

- Parenting the nadzor eye to the camera router.
- Leaving `RelayInputMoverComponent` after `EndSession`.
- Subscribing the camera system to `DisarmedEvent`. That event is the shove used by cuffs.
