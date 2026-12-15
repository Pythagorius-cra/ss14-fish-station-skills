---
name: ss14-clothing
description: "Clothing slots, inventory, and Fish visor overlays. Use when a uniform, hardsuit, or visor sprite changes."
type: knowledge
lifecycle: active
---

# Clothing and inventory

Clothing equip flows through `ClothingSystem` and `InventorySystem` (equip partial). Loadout gear helpers live on `LoadoutSystem` under clothing. Fish visors affect examine (`ss14-examine`). Role loadouts: `ss14-loadouts-system`.

## Timeless rules

1. **Equip/unequip through `InventorySystem.TryEquip` / `TryUnequip` / `CanEquip`**, not by parenting sprites under the mob.
2. **Clothing visuals/slots go through `ClothingSystem` helpers** (`SetEquippedPrefix`, `SetSlots`, `SetVisuals`, …).
3. **Magboots / weightless clothing use their systems** (`MagbootsSystem.UpdateMagbootEffects`, anti-gravity clothing) — do not invent gravity hacks in inventory.
4. **Fish visor examine belongs in `VisorExamineSystem`** (`ss14-examine`), not free-floating HUD text.
5. **Open IPC role-module / sealed-battery work is draft** — re-check `gh pr view 683 -R makura-games/fish-station` before claiming loadout grants.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Clothing visuals | `Content.Shared/Clothing/EntitySystems/ClothingSystem.cs` |
| Equip / unequip | `Content.Shared/Inventory/InventorySystem.Equip.cs` |
| Magboots | `Content.Shared/Clothing/MagbootsSystem.cs` — `UpdateMagbootEffects` |
| Fish visors | `Content.Shared/_Fish/Clothing/Visor*.cs` |
| Loadouts | `ss14-loadouts-system` |
| Open role modules | `gh pr view 683 -R makura-games/fish-station` (**draft** while open) |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Clothing/EntitySystems/ClothingSystem.cs` | Clothing visuals / slots |
| `Content.Shared/Inventory/InventorySystem.Equip.cs` | TryEquip / TryUnequip |
| `Content.Shared/Inventory/InventorySystem.cs` | Inventory root |
| `Content.Shared/Inventory/InventorySystem.Slots.cs` | Slot helpers |
| `Content.Shared/Inventory/InventorySystem.Relay.cs` | Inventory relay |
| `Content.Shared/Clothing/LoadoutSystem.cs` | Gear equip helpers |
| `Content.Shared/Clothing/ClothingSpeedModifierSystem.cs` | Speed modifiers |
| `Content.Shared/Clothing/MagbootsSystem.cs` | Magboots |
| `Content.Shared/Clothing/EntitySystems/FactionClothingSystem.cs` | Faction clothing |
| `Content.Shared/Clothing/EntitySystems/AntiGravityClothingSystem.cs` | Anti-gravity clothing |
| `Content.Shared/Clothing/Components/LoadoutComponent.cs` | Loadout component |

## Public API

From `ClothingSystem`:

```csharp
public bool IsEquipped(Entity<ClothingComponent?> item)
public void SetEquippedPrefix(EntityUid uid, string? prefix, ClothingComponent? clothing = null)
public void SetSlots(EntityUid uid, SlotFlags slots, ClothingComponent? clothing = null)
public void CopyVisuals(EntityUid uid, ClothingComponent otherClothing, ClothingComponent? clothing = null)
public void SetVisuals(EntityUid uid, string rsiPath, ClothingComponent? clothing = null)
public void SetLayerColor(ClothingComponent clothing, string slot, string mapKey, Color? color)
public void SetLayerState(ClothingComponent clothing, string slot, string mapKey, string state)
public void SetStripDelay(Entity<ClothingComponent> clothing, TimeSpan newDelay)
```

From `InventorySystem` equip partial:

```csharp
public bool TryEquip(/* overloads: uid/item/slot or actor/target/item/slot */)
public bool CanAccess(EntityUid actor, EntityUid target, EntityUid itemUid)
public bool CanEquip(/* overloads with out reason */)
public bool TryUnequip(/* overloads */)
public bool CanUnequip(/* overloads with out reason */)
public bool TryGetSlotEntity(EntityUid uid, string slot, out EntityUid? entityUid, /* ... */)
public void TriggerHandContactInteraction(EntityUid uid)
```

`LoadoutSystem` exposes job/profile gear helpers used at spawn (see that file + `ss14-loadouts-system`). `MagbootsSystem` includes `UpdateMagbootEffects`.

## Fish-specific notes

**Draft:** open `#683` IPC role-module / sealed-battery work — re-check `gh pr view 683 -R makura-games/fish-station` before claiming grants as master. Visor overlays that change examine text belong with examine systems, not by parenting sprites under the eye slot. Anti-gravity clothing raises `IsWeightlessEvent` (`ss14-gravity`).

## MUST

1. Equip/unequip through `TryEquip` / `TryUnequip` / clothing setters — not by parenting sprites.
2. Keep slot constraints and magboot updates on the clothing/inventory systems.
3. Respect `CanEquip` failure reasons (locale strings) for player feedback via `PopupEntity`.

## MUST NOT

1. Granting `#683` IPC role modules as if merged.
2. Skipping locale for clothing names.
3. Duplicating slot checks in a one-off verb when `CanEquip` already exists.

## Related skills

- `ss14-storage` — bags / storage slots
- `ss14-species` — species clothing restrictions
- `ss14-loadouts-system` — role loadout prototypes
- `ss14-ipc-borg-modules` — modules vs clothing
- `ss14-gravity` — anti-gravity clothing
- `ss14-examine` — visor examine
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims

## Antipatterns

- Duplicating inventory slot checks in a one-off verb.
- Ignoring species restrictions on clothing.
- Force-equipping with `force: true` in gameplay without an admin/debug reason.
