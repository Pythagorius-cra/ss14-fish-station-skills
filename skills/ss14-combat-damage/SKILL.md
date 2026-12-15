---
name: ss14-combat-damage
description: "DamageSpecifier, melee, stamina, and the disarm event that Fish cuff breakout listens to. Use when a weapon, hit, or shove changes damage or control."
type: knowledge
lifecycle: active
---

# Combat and damage

`DamageSpecifier` is the dictionary of damage types. Writes go through `DamageableSystem` APIs. Melee/guns/projectiles feed that pipeline. A push is `DisarmedEvent` (stamina) — not `TryChangeDamage` — and Fish cuff breakout listens after stamina when `Handled` is true.

## Timeless rules

1. **Write damage through `TryChangeDamage` / `ChangeDamage`**, not by mutating `DamageSpecifier` dictionaries on components alone.
2. **A shove is `DisarmedEvent` after `SharedStaminaSystem`**, not a damage write — cuff interrupt requires `Handled` true (`ss14-doafter-system`).
3. **Default `interruptsDoAfters: true`** cancels do-afters that set `BreakOnDamage`; pass `false` only when damage must not cancel.
4. **Keep Starlight extras** (`armorPenetration`, `canHeal` on `ChangeDamage`) when calling through — do not drop them.
5. **Prefer `PopupEntity`** on fail paths; obsolete `PopupClient` is forbidden.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Damage API | `Content.Shared/Damage/Systems/DamageableSystem.API.cs` |
| Starlight params | `ChangeDamage` — `armorPenetration`, `canHeal` |
| Disarm / stamina | `SharedStaminaSystem` — `DisarmedEvent` |
| Fish cuff interrupt | `Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` |
| Fish client lunge | `Content.Client/_Fish/Weapons/Melee/MeleeWeaponSystem.Mk2Lunge.cs` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Damage/Systems/DamageableSystem.API.cs` | `TryChangeDamage` / `ChangeDamage` |
| `Content.Shared/Damage/Systems/DamageableSystem.Events.cs` | Event apply path |
| `Content.Shared/Weapons/Melee/SharedMeleeWeaponSystem.cs` | Melee |
| `Content.Client/_Fish/Weapons/Melee/MeleeWeaponSystem.Mk2Lunge.cs` | Fish client lunge |
| `Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` | Guns |
| `Content.Shared/Projectiles/SharedProjectileSystem.cs` | Projectiles |
| `Content.Shared/CombatMode/SharedCombatModeSystem.cs` | Combat mode toggle |
| `Content.Shared/Damage/Systems/SharedStaminaSystem.cs` | Disarm / stamina |
| `Content.Shared/Stunnable/SharedStunSystem.cs` | Stun |
| `Content.Shared/_Fish/Cuffs/SharedCuffableSystem.Fish.cs` | Breakout interrupt on handled disarm |

## Public API

```csharp
public bool TryChangeDamage(
    Entity<DamageableComponent?> ent,
    DamageSpecifier damage,
    bool ignoreResistances = false,
    bool interruptsDoAfters = true,
    EntityUid? origin = null,
    bool ignoreGlobalModifiers = false,
    bool ignoreVariance = false)
```

`ChangeDamage` returns the specifier actually applied (Starlight also has `armorPenetration` / `canHeal` — do not drop them). Default `interruptsDoAfters: true` cancels cuff bars that set `BreakOnDamage`. Gun shot path sets `ProjectileComponent.Weapon`, `SetShooter`, raises `ProjectileShotEvent`.

## Fish-specific notes

Tests: `SuccessfulPush_InterruptsSelfBreakoutDoAfter`, `UnhandledDisarm_DoesNotInterruptBreakout`. `HandcuffComponent.StunBonus` (`2f`) shortens cuff/uncuff via `ModifyUncuffDurationEvent` — does not change `BreakoutTime` alone. IPC welding heal is `FishWeldingHealable`, not a melee modifier; EMP uses `FishIpcEmpScreen` (`ss14-medical`). Prefer `PopupEntity`.

## MUST

1. Apply damage through `TryChangeDamage` / `ChangeDamage` and use the returned specifier.
2. Subscribe cuff interrupt `after: typeof(SharedStaminaSystem)` and require `Handled`.
3. Keep Fish lunge client-only.

## MUST NOT

1. Setting `DisarmedEvent.Handled` before stamina resolves the shove.
2. Cancelling every do-after from stamina — cancel the stored cuff id on the server only.
3. Using `IRobustRandom` for damage variance in shared code (`ignoreVariance` / predicted random systems).

## Related skills

- `ss14-doafter-system` — breakout cancel
- `ss14-weapons-guns` — spent ammo
- `ss14-physics-system` — shove / throw
- `ss14-status-effects` — stun effects
- `ss14-medical` — healing / IPC
- `ss14-projectiles` — hit events
- `ss14-bugfix-patterns` — merged cuff/combat fixes
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — push ≠ damage

## Antipatterns

- Ignoring resistances by assuming request == applied.
- Putting species modifiers inside `SharedMeleeWeaponSystem`.
