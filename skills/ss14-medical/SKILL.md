---
name: ss14-medical
description: "Health analyzer, damage healing, Fish IPC welding heal, and Starlight surgery as Fish uses it. Use when a medical item, scanner UI, or surgery step changes."
type: knowledge
lifecycle: active
---

# Medical

Damage storage is `DamageableComponent`. Healing is negative damage through `DamageableSystem` APIs. Scanners report; they do not heal. Surgery is Starlight with Fish UI partials. IPC mechanical repair uses welding flags — not brute medkits.

## Timeless rules

1. Heal via `TryChangeDamage` / `ChangeDamage` with negative damage; pass `interruptsDoAfters: false` when HoT must not cancel surgery/cuffs.
2. Keep scanner systems reporting-only.
3. Edit Fish surgery UI under Fish client paths — not Starlight step files for window-only bugs.
4. IPC keeps `Respirator` for gear resolution with asphyxiation zeroed + immunity; mechanical repair is `FishWeldingHealable` / weld APIs.
5. Prefer `PopupEntity` for analyzer fails.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Damage API | `Content.Shared/Damage/Systems/DamageableSystem.API.cs` — `TryChangeDamage`, `ChangeDamage` |
| Scanner base | `Content.Server/Medical/HealthAnalyzerSystem.cs` |
| Fish IPC analyzer | `Content.Server/_Fish/Ipc/HealthAnalyzerSystem.Fish.cs` |
| Reagent pane | `Content.Server/_Fish/HealthAnalyzer/HealthAnalyzerSystem.Reagents.cs` |
| IPC healing / weld | `Content.Shared/_Fish/Ipc/HealingSystem.Ipc.cs`, `SharedFishWeldingHealableSystem.cs` — `TryStartWeld` |
| Fish analyzer UI | `Content.Client/_Fish/HealthAnalyzer/UI/` |
| Surgery | `Content.Server/_Starlight/Medical/Surgery/`, shared `SharedSurgerySystem.NuBody.cs` |
| Fish surgery UI | `Content.Client/_Fish/Medical/Surgery/` |
| Defib / cryo | `DefibrillatorSystem.cs`, `CryoPodSystem.cs` under `Content.Server/Medical/` |
| IPC EMP modifiers | `Resources/Prototypes/_Fish/Ipc/Damage/modifier_sets.yml` |
| Tests | `rg FishHealthAnalyzer\|FishSurgery Content.IntegrationTests/Tests/_Fish` |

## Public API (shape — re-read signatures)

```csharp
public bool TryChangeDamage(Entity<DamageableComponent?> ent, DamageSpecifier damage, bool ignoreResistances = false, bool interruptsDoAfters = true, /* ... */)
public void UpdateScannedUser(EntityUid healthAnalyzer, EntityUid target, bool scanMode)
public FishWeldResult TryStartWeld(Entity<FishWeldingHealingComponent> tool, EntityUid user, EntityUid target)
```

`ChangeDamage` may take Starlight `armorPenetration` / `canHeal` — do not drop those when adding overloads (re-read current signature).

## MUST

1. Heal through damage APIs with correct interrupt flags.
2. Scanners report only.
3. Fish window bugs → Fish UI paths.

## MUST NOT

1. Removing `Respirator` from IPC YAML.
2. Treating empty `DamageSpecifier` `false` from `TryChangeDamage` as “immune”.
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
- `ss14-fluids` — reagent spills
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — IPC breathing myths

## Antipatterns

- Editing Starlight `SurgerySystem.Steps.cs` for a Fish window bug.
- Cancelling every do-after on the patient when one surgery step fails.
