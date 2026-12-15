---
name: ss14-medical
description: "Health analyzer, damage healing, Fish IPC welding heal, and Starlight surgery as Fish uses it. Use when a medical item, scanner UI, or surgery step changes."
type: knowledge
lifecycle: active
---

# Medical

Damage storage is `DamageableComponent`. Healing is negative damage through `DamageableSystem` APIs. Scanners report; they do not heal. Surgery is Starlight with Fish UI partials. IPC mechanical repair uses welding flags — not brute medkits.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Damage/Systems/DamageableSystem.API.cs` | `TryChangeDamage` / `ChangeDamage` |
| `Content.Server/Medical/HealthAnalyzerSystem.cs` | Scanner base |
| `Content.Server/_Fish/Ipc/HealthAnalyzerSystem.Fish.cs` | Fish IPC analyzer |
| `Content.Server/_Fish/HealthAnalyzer/HealthAnalyzerSystem.Reagents.cs` | Reagent pane |
| `Content.Shared/_Fish/Ipc/HealingSystem.Ipc.cs` | IPC healing |
| `Content.Client/_Fish/HealthAnalyzer/UI/FishHealthAnalyzerControl.xaml` | Fish UI |
| `Content.Server/_Starlight/Medical/Surgery/SurgerySystem.cs` | Surgery |
| `SurgerySystem.Steps.cs` / `OrganSystem.cs` | Steps / organs |
| `Content.Shared/_Starlight/Medical/Surgery/SharedSurgerySystem.NuBody.cs` | Shared surgery |
| `Content.Client/_Fish/Medical/Surgery/FishSurgeryWindow.xaml` | Fish surgery UI |
| `Content.Server/Medical/DefibrillatorSystem.cs` | Defib |
| `Content.Server/Medical/CryoPodSystem.cs` | Cryo |
| `Resources/Prototypes/_Fish/Ipc/Damage/modifier_sets.yml` | `FishIpcEmpScreen` |

## Public API

Damage (shared API file):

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

`TryChangeDamage` returns whether `newDamage` is non-empty. `ChangeDamage` returns the specifier actually applied after resistances (also takes Starlight `armorPenetration` / `canHeal` — do not drop those when adding overloads). `SetDamageModifierSetId` points at a `DamageModifierSetPrototype`.

From `HealthAnalyzerSystem`:

```csharp
public void UpdateScannedUser(EntityUid healthAnalyzer, EntityUid target, bool scanMode)
public HealthAnalyzerUiState GetHealthAnalyzerUiState(EntityUid? target)
```

## Fish-specific notes

IPC does not breathe: `ipc.yml` keeps `Respirator` for gear resolution, zeroes asphyxiation damage/recovery, uses `RespiratorImmunity`. `FishWeldingHealable` is mechanical repair (weld brute-like / cable burns per `ipc.yml` comment) — not `HealingSystem` on a medkit. Analyzer tests: `FishHealthAnalyzerTreatmentUiTest`. Surgery tests: `FishSurgeryRegressionTest`, `FishSurgeryWindowTest`. Cancel surgery step do-afters by id (`ss14-doafter-system`).

## MUST

1. Heal via `TryChangeDamage` / `ChangeDamage` with negative damage; pass `interruptsDoAfters: false` when HoT must not cancel surgery/cuffs.
2. Keep scanner systems reporting-only.
3. Edit Fish surgery UI under `Content.Client/_Fish/Medical/Surgery`, not Starlight step files for window bugs.

## MUST NOT

1. Removing `Respirator` from IPC YAML.
2. Treating empty `DamageSpecifier` `false` from `TryChangeDamage` as “immune” — empty means empty dictionary.
3. Letting a scanner apply healing damage.

## Related skills

- `ss14-body` — organs / surgery body graph
- `ss14-chemistry` — reagents on analyzer
- `ss14-species` — IPC respirator / species
- `ss14-ipc-borg-modules` — modules / EMP modifiers
- `ss14-cloning` — mind + body
- `ss14-status-effects` — medical statuses
- `ss14-doafter-system` — surgery / cuff interrupt
- `ss14-combat-damage` — damage pipeline
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — IPC breathing myths
- `ss14-bugfix-patterns` — merged medical-adjacent fixes

## Antipatterns

- Editing Starlight `SurgerySystem.Steps.cs` for a Fish window bug.
- Cancelling every do-after on the patient when one surgery step fails.
- Using obsolete `PopupClient` on analyzer fail; prefer `PopupEntity`.
