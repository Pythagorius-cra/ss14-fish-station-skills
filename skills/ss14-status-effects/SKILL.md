---
name: ss14-status-effects
description: "StatusEffectsSystem and the newer StatusEffectNew path. Use when a stun, drunk, or temporary effect is applied."
type: knowledge
lifecycle: active
---

# Status effects

Two stacks exist:

- `Content.Shared/StatusEffect/StatusEffectsSystem.cs`
- `Content.Shared/StatusEffectNew/StatusEffectsSystem.cs` and `PermanentStatusEffectsSystem.cs`

Read the component on the entity before choosing a system. A new effect should use the stack the surrounding code already uses. Do not apply the same stun through both.

`SharedStunSystem` is the stun API (`Content.Shared/Stunnable/SharedStunSystem.cs`). `HandcuffComponent.StunBonus` shortens the cuff do-after when the target is stunned. It does not add a status effect by itself.

Drunk and drowsiness have their own folders (`Content.Shared/Drunk`, `Content.Shared/Drowsiness`). They are not generic status-effect ids unless their systems say they are.

Status effects that deal damage should call `DamageableSystem.TryChangeDamage` and decide `interruptsDoAfters`. Leaving the default `true` cancels `BreakOnDamage` do-afters, including cuff breakout.

## Related skills

- `ss14-combat-damage` — TryChangeDamage, DisarmedEvent
- `ss14-medical` — health analyzer, IPC welding heal
- `ss14-chemistry` — solutions and ReactionPrototype
- `ss14-alerts` — mob alerts vs station alert levels

## Antipatterns

- A permanent effect added through the timed system so it never expires. `PermanentStatusEffectsSystem` is the other type.
- Predicted random duration with `IRobustRandom`. Use `RandomPredictedSystem` or roll on the server only.
- Removing all status effects in `EndSession` of ObrNadzor. That session removes an action, an eye, and virtual items. It does not clear stun.
