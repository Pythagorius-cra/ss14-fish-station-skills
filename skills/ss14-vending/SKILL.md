---
name: ss14-vending
description: "VendingMachineSystem eject and restock. Use when a vendor inventory or restock box changes."
type: knowledge
lifecycle: active
---

# Vending machines

`Content.Server/VendingMachines/VendingMachineSystem.cs` is the server machine. Shared partials are `Content.Shared/VendingMachines/SharedVendingMachineSystem.cs`, `SharedVendingMachineSystem.Eject.cs`, and `SharedVendingMachineSystem.Restock.cs`. Sunrise random restock is `Content.Shared/_Sunrise/VendingMachines/SharedVendingMachineSystem.RandomRestock.cs`. The client is `Content.Client/VendingMachines/VendingMachineSystem.cs`.

Eject is the eject partial. Restock is the restock partial. Do not spawn the item in the server `Update` and also call eject.

PR #336 (SS13-like ore redemption and a mining vendor) is not merged. Do not add mining points to `VendingMachineSystem` from that draft.

A vendor that needs power uses the APC receiver. `ActivatableUIRequiresPowerSystem` closes the UI when power is lost. The eject should not run while the machine is unpowered if the existing system already checks that. Read the eject partial before adding a second power check that disagrees.

## Related skills

- `ss14-access` — AccessReaderSystem.IsAllowed
- `ss14-stacks` — SharedStackSystem
- `ss14-cargo` — funds, bounties, telepad

## Antipatterns

- Charging cargo in `CargoSystem.Funds` from the vendor. Vendors have their own inventory.
- Putting IPC modules in a vendor and expecting them to install. Installation is `CanInsertModule` after the item is in a hand or a module container.
- Client-side eject. The client system displays. The server ejects.
