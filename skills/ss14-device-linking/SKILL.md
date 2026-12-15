---
name: ss14-device-linking
description: "SharedDeviceLinkSystem ports and signals. Use when a button, door, or machine should link to another device."
type: knowledge
lifecycle: active
---

# Device linking

`Content.Shared/DeviceLinking/SharedDeviceLinkSystem.cs` links ports. Sunrise adds `Content.Shared/_Sunrise/DeviceLinking/SharedDeviceLinkSystem.Sunrise.cs`.

This is not the atmos pipe net and not the power net. Pipes use `NodeContainer` (`Content.Server/NodeContainer/EntitySystems/NodeContainerSystem.cs`, `Content.Shared/NodeContainer/SharedNodeContainerSystem.cs`). Power uses `PowerNetSystem`. A button that should pulse a door uses device linking. A vent that should share gas uses a pipe node.

`AtmosphereSystem` already depends on the node container system. Do not send a device-link signal to move moles.

Wires are `Content.Shared/Wires/SharedWiresSystem.cs`. `FishIpcModuleWireInterface` examines whether a panel is open. It does not create a device-link port. Panel state and link ports are different.

## Related skills

- `ss14-atmos-system` — AtmosphereSystem, vents, grid welding
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-doors` — DoorSystem and bolts
- `ss14-wires` — SharedWiresSystem, IPC wire module

## Antipatterns

- Raising a signal by calling the target system directly from the sender and also linking the port. The device fires twice.
- Linking an IPC module to an APC to get the 0.55 charge multiplier. That multiplier is `FishIpcApcAdapterModule`, not a link.
- Using `PvsOverride` so a linked device receives signals while outside PVS. Signals are server-side. PVS only affects what the client sees.
