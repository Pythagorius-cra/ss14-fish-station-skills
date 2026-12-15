---
name: ss14-medical
description: "Health analyzer, damage healing, Fish IPC welding heal, and Starlight surgery as Fish uses it. Use when a medical item, scanner UI, or surgery step changes."
type: knowledge
lifecycle: active
---

# Medical

Damage storage is `DamageableComponent`. The write API is `Content.Shared/Damage/Systems/DamageableSystem.API.cs`. Healing is negative damage through the same methods. `TryChangeDamage` returns whether `newDamage` is non-empty. `ChangeDamage` returns the specifier that was actually applied after resistances.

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

`interruptsDoAfters` defaults to true. A heal-over-time that must not cancel surgery or cuff breakout passes `false`. `ignoreVariance` is a Sunrise parameter. `ChangeDamage` also takes `armorPenetration` and `canHeal` from Starlight. Do not drop those parameters when you add an overload. Call the existing method.

`SetDamageModifierSetId` points the entity at a `DamageModifierSetPrototype`. IPC EMP screen data includes the set `FishIpcEmpScreen` in `Resources/Prototypes/_Fish/Ipc/Damage/modifier_sets.yml`.

## Analyzer

`Content.Server/Medical/HealthAnalyzerSystem.cs` is the base scanner. Fish partials:

- `Content.Server/_Fish/Ipc/HealthAnalyzerSystem.Fish.cs`
- `Content.Server/_Fish/HealthAnalyzer/HealthAnalyzerSystem.Reagents.cs`
- `Content.Shared/_Fish/Ipc/HealingSystem.Ipc.cs`

The client window is `Content.Client/_Fish/HealthAnalyzer/UI/FishHealthAnalyzerControl.xaml` plus `FishHealthAnalyzerControl.Treatment.cs`, `Comparison.cs`, and `Medication.cs`. The test is `Content.IntegrationTests/Tests/_Fish/HealthAnalyzer/FishHealthAnalyzerTreatmentUiTest.cs`.

IPC does not breathe. `ipc.yml` keeps `Respirator` because `BaseSpeciesMob` resolves it when gear is equipped, and sets asphyxiation damage and recovery to `0` with `RespiratorImmunity`. A medical UI that lists asphyxiation on an IPC is reading that component, not a lung.

`FishWeldingHealable` on the IPC body is the mechanical-repair flag. The comment in `ipc.yml` says welding fixes mechanical damage and cable fixes burns. That is not `HealingSystem` on a brute medkit.

## Surgery

Surgery is Starlight, not a small Fish system:

- `Content.Server/_Starlight/Medical/Surgery/SurgerySystem.cs`
- `SurgerySystem.Steps.cs`
- `Content.Shared/_Starlight/Medical/Surgery/SharedSurgerySystem.NuBody.cs`
- `SharedSurgerySystem.Conditions.cs`
- `OrganSystem.cs` in the same server folder

Fish UI on top: `Content.Client/_Fish/Medical/Surgery/FishSurgeryWindow.xaml`, `SurgeryBui.BodyDiagram.cs`, `SurgeryBui.Refresh.cs`, `SurgerySystem.Invalidation.cs`. Tests: `FishSurgeryRegressionTest` and `FishSurgeryWindowTest`.

A surgery step do-after is still a `DoAfter`. Cancelling it follows `ss14-doafter-system`. Do not cancel every do-after on the patient when one step fails.

## Related skills

- `ss14-body` — BodySystem, surgery organs
- `ss14-chemistry` — solutions and ReactionPrototype
- `ss14-species` — SpeciesPrototype, IPC respirator
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-cloning` — CloningSystem and mind transfer
- `ss14-status-effects` — StatusEffectsSystem / StatusEffectNew

## Antipatterns

- Using `TryChangeDamage` with an empty `DamageSpecifier` and treating `false` as "the entity is immune". The API comment says `Empty` means the dictionary is empty. A zero amount of a real type is not empty.
- Removing `Respirator` from IPC.
- Editing Starlight `SurgerySystem.Steps.cs` for a Fish window bug. The Fish partials are under `Content.Client/_Fish/Medical/Surgery`.
- Letting a scanner heal. `HealthAnalyzerSystem` reports. Healing systems apply damage.
