---
name: ss14-alerts
description: "AlertsSystem and alert-level prototypes, including FishNadzor. Use when a HUD alert icon or station alert level changes."
type: knowledge
lifecycle: active
---

# Alerts

HUD alert icons are `AlertsSystem` (`ShowAlert` / `ClearAlert`). Station alert **levels** (green/blue/…) are a different alert-level system used by nuke arming etc. — do not confuse icon alerts with station codes. Weightless uses alert prototype id `"Weightless"` (`ss14-gravity`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/Alert/AlertsSystem.cs` | HUD alerts API |
| Alert prototypes under `Content.Shared/Alert/` | `AlertPrototype`, categories |
| Station alert-level systems | Station codes (nuke, etc.) |
| Fish Nadzor-related alert prototypes | FishNadzor icons if present |

## Public API

```csharp
public IReadOnlyDictionary<AlertKey, AlertState>? GetActiveAlerts(Entity<AlertsComponent?> entity)
public short GetSeverityRange(ProtoId<AlertPrototype> alertType)
public short GetMaxSeverity(ProtoId<AlertPrototype> alertType)
public short GetMinSeverity(ProtoId<AlertPrototype> alertType)
public bool IsShowingAlert(Entity<AlertsComponent?> entity, ProtoId<AlertPrototype> alertType)
public bool IsShowingAlertCategory(Entity<AlertsComponent?> entity, ProtoId<AlertCategoryPrototype> alertCategory)
public bool TryGetAlertState(Entity<AlertsComponent?> entity, AlertKey key, out AlertState alertState)
public void ShowAlert(Entity<AlertsComponent?> entity, /* alert + severity overloads */)
public void ShowAlert(Entity<AlertsComponent?> entity, AlertState state)
public void UpdateAlert(Entity<AlertsComponent?> entity, /* ... */)
public void ClearAlertCategory(Entity<AlertsComponent?> entity, ProtoId<AlertCategoryPrototype> category)
public void ClearAlert(Entity<AlertsComponent?> entity, ProtoId<AlertPrototype> alertType)
public bool TryGet(ProtoId<AlertPrototype> alertType, out AlertPrototype? alert)
public bool ActivateAlert(EntityUid user, AlertPrototype alert)
```

Temperature damage uses category `"Temperature"` (`ss14-temperature`).

## Fish-specific notes

ObrNadzor may show Fish-specific HUD/alert affordances — keep them on alert prototypes + `ShowAlert`, not by drawing free-floating HUD widgets that ignore `AlertsComponent`. Station level changes on nuke arm use alert-level APIs (`ss14-nuke`).

## MUST

1. Show/clear HUD icons via `ShowAlert` / `ClearAlert` / category clears.
2. Clamp severity with min/max helpers.
3. Distinguish HUD alerts from station alert levels.

## MUST NOT

1. Writing alert UI state only on the client without server `ShowAlert`.
2. Reusing weightless alert ids for unrelated warnings.
3. Clearing all alerts by deleting `AlertsComponent`.

## Related skills

- `ss14-gravity` — Weightless alert
- `ss14-temperature` — temperature alert category
- `ss14-ui-hud` — HUD presentation
- `ss14-nuke` — station alert levels
- `ss14-obr-nadzor` — Fish nadzor UX
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — HUD vs station alerts

## Antipatterns

- Spamming `ShowAlert` every tick instead of `UpdateAlert` when only severity changes.
- Using obsolete `PopupClient` where an alert icon is the right signal.
