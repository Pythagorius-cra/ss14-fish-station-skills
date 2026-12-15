---
name: ss14-cargo
description: "CargoSystem partials for funds, bounties, and telepads, and the Fish CentComm supply console. Use when an order console or cargo account changes."
type: knowledge
lifecycle: active
---

# Cargo

`Content.Server/Cargo/Systems/CargoSystem.cs` is partial:

- `CargoSystem.Funds.cs`
- `CargoSystem.Bounty.cs`
- `CargoSystem.Telepad.cs`

Call the partial that owns the account. Do not spawn a crate in `Funds` and also charge the account in the telepad partial.

Fish central supply is separate: `Content.Server/_Fish/CentCommSupply/CentCommSupplyConsoleSystem.cs`, `Content.Shared/_Fish/CentCommSupply/CentCommSupplyConsoleComponent.cs`, `CentCommSupplyUi.cs`, and `CentCommSupplyProductPrototype.cs`. The client window is `Content.Client/_Fish/CentCommSupply/CentCommSupplyWindow.xaml` with order and product rows. The test is `Content.IntegrationTests/Tests/_Fish/CentCommSupply/CentCommSupplyTest.cs`.

Obr call cryo versus shuttle is `ObrCallSystem`, not cargo. A supply order should not dock a shuttle.

PR #394 and #384 adjusted ERT console prices. Those consoles are the call consoles, not `CargoSystem.Funds`. Read `ObrCallSystem` before changing an ERT price in the cargo account.

## Related skills

- `ss14-lathe` — SharedLatheSystem.CanProduce
- `ss14-access` — AccessReaderSystem.IsAllowed
- `ss14-shuttles` — CanFTL, docking, ObrCallSystem

## Antipatterns

- Paying a CentComm product with the station cargo account. `CentCommSupplyProductPrototype` is the Fish catalog.
- Approving an order on the client. `CentCommSupplyConsoleSystem` is the server system. The BUI sends a message.
- Using `QueueExplosion` as a failed-delivery effect inside cargo. That is not what the telepad partial does.
