---
name: ss14-vending
description: "VendingMachineSystem eject and restock. Use when a vendor inventory or restock box changes."
type: knowledge
lifecycle: active
---

# Vending

Shared inventory helpers live on `SharedVendingMachineSystem`. Server `VendingMachineSystem` handles eject/shooting/contraband flags. Restock from prototypes — do not invent a parallel vendor inventory dictionary in a Fish partial unless extending the system.

## Timeless rules

1. Restock via `RestockInventoryFromPrototype` / `TryRestockInventory` — not by editing component lists by hand.
2. Read stock via `GetAvailableInventory` / `GetAllInventory` (available may differ when locked/contraband).
3. Toggle dangerous eject with `SetShooting` / `SetContraband` intentionally — do not hardcode projectile spam beside the eject path.
4. Access still goes through `AccessReaderSystem` (`ss14-access`); prefer `PopupEntity` for out-of-stock.
5. Do not spawn vendor items with `Spawn` while skipping inventory decrement.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Inventory helpers | `Content.Shared/VendingMachines/SharedVendingMachineSystem.cs` |
| Restock | `SharedVendingMachineSystem.Restock.cs` — `TryRestockInventory` |
| Server eject / flags | `Content.Server/VendingMachines/VendingMachineSystem.cs` — `SetShooting`, `SetContraband`, `EjectRandom` |
| Restock box data | `VendingMachineRestockComponent` |
| Access / emag | `ss14-access`; contraband wire action callers |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/VendingMachines/SharedVendingMachineSystem.cs` | Inventory helpers |
| `Content.Server/VendingMachines/VendingMachineSystem.cs` | Eject / flags |
| Vending components / restock boxes | Data |
| Access / emag paths | Unauthorized eject |

## Public API

From `SharedVendingMachineSystem`:

```csharp
public void RestockInventoryFromPrototype(EntityUid uid, /* ... */)
public List<VendingMachineInventoryEntry> GetAllInventory(EntityUid uid, VendingMachineComponent? component = null)
public List<VendingMachineInventoryEntry> GetAvailableInventory(EntityUid uid, VendingMachineComponent? component = null)
```

From `VendingMachineSystem`:

```csharp
public void SetShooting(Entity<VendingMachineEjectComponent?> entity, bool canShoot)
public void SetContraband(Entity<VendingMachineComponent> entity, bool contraband)
public void EjectRandom(/* ... */)
```

## Fish-specific notes

Vendor access still goes through `AccessReaderSystem` (`ss14-access`). Emagged shooting uses `SetShooting` — do not hardcode projectile spam beside the eject path. Cargo/restock economy is separate (`ss14-cargo`). Prefer `PopupEntity` for “out of stock”.

## MUST

1. Restock via `RestockInventoryFromPrototype`.
2. Read stock via `GetAvailableInventory` / `GetAllInventory`.
3. Toggle dangerous eject with `SetShooting` / `SetContraband` intentionally.

## MUST NOT

1. Spawning vendor items with `Spawn` and skipping inventory decrement.
2. Client-authoritative infinite stock.
3. Ignoring access/emag checks the machine already has.

## Related skills

- `ss14-access` — vendor locks
- `ss14-cargo` — restock economy
- `ss14-stacks` — stacked products
- `ss14-ui-hud` — vendor BUI
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent eject APIs

## Notes for agents

- `GetAvailableInventory` may differ from `GetAllInventory` when items are locked/contraband.
- Emagged shooting is an intentional flag via `SetShooting` — document it, do not surprise-add.
- Cross-link `ss14-access` for vendor ID checks.

## Antipatterns

- Restocking by editing component lists without the restock helper.
- Using obsolete `PopupClient`; prefer `PopupEntity`.
