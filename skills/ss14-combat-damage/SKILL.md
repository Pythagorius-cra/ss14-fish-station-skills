---
name: ss14-combat-damage
description: "DamageSpecifier, melee, stamina, and the disarm event that Fish cuff breakout listens to. Use when a weapon, hit, or shove changes damage or control."
type: knowledge
lifecycle: active
---

# Combat and damage

`DamageSpecifier` is the dictionary of damage types. `DamageableSystem.ChangeDamage` applies resistances unless `ignoreResistances` is true, then writes the component. Group damage is split into types inside `DamageSpecifier` before that write. The file is `Content.Shared/Damage/Systems/DamageableSystem.API.cs`.

`Content.Shared/Damage/Systems/DamageableSystem.Events.cs` applies damage from damage events and passes `interruptsDoAfters: false` at least at the call around the event origin path. Check the call you are editing. The default on `TryChangeDamage` is `interruptsDoAfters: true`, and cuff breakout sets `BreakOnDamage = true`, so a normal hit cancels the cuff bar. A push does not. A push is `DisarmedEvent`.

## Melee and guns

`Content.Shared/Weapons/Melee/SharedMeleeWeaponSystem.cs` is the melee swing path. Fish client lunge is `Content.Client/_Fish/Weapons/Melee/MeleeWeaponSystem.Mk2Lunge.cs`. Do not put the lunge in shared code.

Ranged combat is `Content.Shared/Weapons/Ranged/Systems/SharedGunSystem.cs` and its partials, including `SharedGunSystem.Revolver.cs`. Spent ammo is `ss14-weapons-guns`. Projectiles are `Content.Shared/Projectiles/SharedProjectileSystem.cs`. `SharedGunSystem` sets `ProjectileComponent.Weapon`, calls `Projectiles.SetShooter`, and raises `ProjectileShotEvent`.

`Content.Shared/CombatMode/SharedCombatModeSystem.cs` is the combat-mode toggle. It is not the damage applicator.

## Stamina and disarm

`Content.Shared/Damage/Systems/SharedStaminaSystem.cs` handles `DisarmedEvent` and sets `Handled` when the shove lands. `SharedCuffableSystem.Fish` subscribes after `typeof(SharedStaminaSystem)` and returns unless `Handled` is true. Tests:

- `SuccessfulPush_InterruptsSelfBreakoutDoAfter`
- `UnhandledDisarm_DoesNotInterruptBreakout`

`SharedStunSystem` is `Content.Shared/Stunnable/SharedStunSystem.cs`. `HandcuffComponent.StunBonus` (`2f` by default) shortens cuff and uncuff time when the target is stunned. It does not change `BreakoutTime` by itself. The duration math is in `TryUncuff` via `ModifyUncuffDurationEvent`.

## IPC and species modifiers

IPC mechanical and burn repair is `FishWeldingHealable`, not a melee modifier. EMP screen uses modifier set `FishIpcEmpScreen`. Species damage modifiers belong on `DamageModifierSetPrototype` or the species entity, not inside `SharedMeleeWeaponSystem`.

## Related skills

- `ss14-doafter-system` — TryStartDoAfter, Cancel, cuff breakout id
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-physics-system` — PreventCollideEvent, shoves, throwing
- `ss14-status-effects` — StatusEffectsSystem / StatusEffectNew
- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-bugfix-patterns` — merged #687/#686/#654/#694 fix shapes

## Antipatterns

- Calling `ChangeDamage` and ignoring the returned specifier. Resistances mean the returned value can be smaller than the request.
- Setting `DisarmedEvent.Handled` in a new subscriber that runs before stamina, which makes the cuff interrupt see a shove that has not been resolved.
- Cancelling do-afters from stamina. The cuff code cancels one stored id, and only on the server.
- Using `IRobustRandom` for damage spread in shared code. Variance flags exist on `ChangeDamage` (`ignoreVariance`). Predicted rolls use `RandomPredictedSystem`.
