---
name: ss14-cargo
description: "CargoSystem partials for funds, bounties, and telepads, and the Fish CentComm supply console. Use when an order console or cargo account changes."
type: knowledge
lifecycle: active
---

# Cargo

Cargo funds, orders, bounties, and telepads are `CargoSystem` partials. Shared bank APIs live on `SharedCargoSystem`. Shuttle FTL for cargo is still `ss14-shuttles`. Pricing is `PricingSystem` / `PriceGunSystem`.

## Timeless rules

1. **Mutate station bank balances through `TryAdjustBankAccount` / related SharedCargoSystem helpers**, not by writing bank component fields alone.
2. **Orders go through approve/add helpers** (`AddAndApproveOrder` and siblings) so logging and account checks stay consistent.
3. **Bounty DB fill/complete** uses `FillBountyDatabase` / bounty helpers — do not invent a parallel bounty ledger.
4. **Pricing is `PricingSystem` / `PriceGunSystem`**, not a hardcoded float in the console UI.
5. **Cargo shuttle FTL is still `ss14-shuttles`** — do not reimplement FTL inside cargo partials.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Bank accounts | `Content.Shared/Cargo/SharedCargoSystem.cs` — `TryAdjustBankAccount` |
| Orders | `CargoSystem.Orders.cs` — `AddAndApproveOrder` |
| Bounties | `CargoSystem.Bounty.cs` — `FillBountyDatabase` |
| Pricing | `PricingSystem.cs` / `PriceGunSystem.cs` |
| Fish CentComm / Obr supply | `_Fish` computer access prototypes + `ss14-obr-nadzor` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Cargo/Systems/CargoSystem.cs` | Server partial root |
| `Content.Server/Cargo/Systems/CargoSystem.Orders.cs` | Orders / approve |
| `Content.Server/Cargo/Systems/CargoSystem.Bounty.cs` | Bounties |
| `Content.Server/Cargo/Systems/CargoSystem.Funds.cs` | Funds init |
| `Content.Server/Cargo/Systems/CargoSystem.Telepad.cs` | Telepad |
| `Content.Server/Cargo/Systems/CargoSystem.TradeStation.cs` | Trade station / sold |
| `Content.Shared/Cargo/SharedCargoSystem.cs` | Bank accounts |
| `Content.Server/Cargo/Systems/PricingSystem.cs` | Entity/grid pricing |
| `Content.Server/Cargo/Systems/PriceGunSystem.cs` | Price gun |
| `Content.Shared/Cargo/Components/CargoOrderConsoleComponent.cs` | Order console |
| `Content.Shared/CCVar/CCVars.Cargo.cs` | Cargo CVars |

## Public API

From `SharedCargoSystem`:

```csharp
public int GetBalanceFromAccount(Entity<StationBankAccountComponent?> station, ProtoId<CargoAccountPrototype> account)
public Dictionary<ProtoId<CargoAccountPrototype>, double> CreateAccountDistribution(Entity<StationBankAccountComponent> stationBank)
public bool TryGetAccount(Entity<StationBankAccountComponent?> station, ProtoId<CargoAccountPrototype> accountPrototypeId, out int money)
public IReadOnlyDictionary<ProtoId<CargoAccountPrototype>, int> GetAccounts(Entity<StationBankAccountComponent?> station)
public bool TryAdjustBankAccount(/* station, account, amount, ... */)
public bool TrySetBankAccount(/* ... */)
public void UpdateBankAccount(/* overloads */)
```

From `CargoSystem` orders/bounty partials (selected):

```csharp
public int GetOutstandingOrderCount(Entity<StationCargoOrderDatabaseComponent> station, ProtoId<CargoAccountPrototype> account)
public bool AddAndApproveOrder(/* ... */)
public void RemoveOrder(EntityUid dbUid, ProtoId<CargoAccountPrototype> account, int index, StationCargoOrderDatabaseComponent orderDB)
public void ClearOrders(StationCargoOrderDatabaseComponent component)
public List<ProtoId<CargoProductPrototype>> GetAvailableProducts(Entity<CargoOrderConsoleComponent> ent)
public void FillBountyDatabase(EntityUid uid, StationCargoBountyDatabaseComponent? component = null)
public void RerollBountyDatabase(Entity<StationCargoBountyDatabaseComponent?> entity)
public bool IsBountyComplete(/* many overloads */)
public bool TryAddBounty(/* overloads */)
public bool TryRemoveBounty(/* overloads */)
public bool TryGetBountyFromId(/* ... */)
public void UpdateBountyConsoles()
public void SetupBountyLabel(/* ... */)
```

`PricingSystem`: `GetPrice`, `GetEstimatedPrice`, `GetLatheRecipePrice`, `AppraiseGrid`. Sold event: `EntitySoldEvent`.

## Fish-specific notes

Fish CentComm / Obr supply consoles use access prototypes under `_Fish` computers (`ss14-access`, `ss14-obr-nadzor`). Do not mix criminal-records status with cargo account ids.

## MUST

1. Change orders/bounties/funds through `CargoSystem` / `SharedCargoSystem` APIs.
2. Price sellables with `PricingSystem`, not hardcoded crate values in the order console.
3. Keep telepad delivery debugging on the telepad partial.

## MUST NOT

1. Spawning ordered crates by map edit mid-round without the order pipeline.
2. Mixing cargo console access with criminal records.
3. Client-authoritative bank adjustments.

## Related skills


- `ss14-lathe` — recipe pricing / manufacturing
- `ss14-access` — `AccessReaderSystem.IsAllowed`
- `ss14-shuttles` — cargo shuttle FTL
- `ss14-obr-nadzor` — CentComm supply / oversight consoles
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent cargo APIs

## Antipatterns

- Client-authoritative funds.
- Ignoring telepad partial when debugging delivery.
- Calling `TryAdjustBankAccount` without the station bank entity.
- Using `PopupClient` on consoles; prefer `PopupEntity`.
