---
name: ss14-alerts
description: "AlertsSystem and alert-level prototypes, including FishNadzor. Use when a HUD alert icon or station alert level changes."
type: knowledge
lifecycle: active
---

# Alerts

**Two different systems share the word “alert”:**

| Kind | Owner | Use |
| --- | --- | --- |
| HUD alert icons | `AlertsSystem` (`ShowAlert` / `ClearAlert` / categories) | Weightless, temperature, status icons on the mob |
| Station alert **levels** | `AlertLevelSystem` (`SetLevel` / `TrySetAdditionalLevel`) | Green/Blue/…, nuke codes, Fish `FishNadzor` |

Do not clear station codes by deleting `AlertsComponent`, and do not draw free-floating HUD widgets that ignore `AlertsComponent`.

## Timeless rules

1. HUD icons and station alert **levels** are different systems — never use one API to clear the other.
2. Additional Fish levels (`FishNadzor`) stay non-selectable flags unless product explicitly changes that.
3. Prefer `PopupEntity` for player-facing alert fails (obsolete `PopupClient` / `PopupPredicted`).
4. Re-read prototypes after YAML renames; do not freeze alert ids from memory.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| HUD alerts | `Content.Shared/Alert/AlertsSystem.cs` — `ShowAlert`, `ClearAlert` |
| Station levels | `Content.Shared/AlertLevel/AlertLevelSystem.cs` — `SetLevel`, `TrySetAdditionalLevel` |
| FishNadzor level | `Resources/Prototypes/_Fish/ObrNadzor/alert_levels.yml` |
| Split cue | `rg ShowAlert Content.Shared/Alert` vs `rg TrySetAdditionalLevel Content.Shared/AlertLevel` |

## Source of truth (HUD)

| Path | Role |
| --- | --- |
| `Content.Shared/Alert/AlertsSystem.cs` | Show / update / clear / severity helpers |
| `Content.Shared/Alert/` prototypes | `AlertPrototype`, `AlertCategoryPrototype`, keys/states |
| Common ids | `"Weightless"` (`ss14-gravity`); category `"Temperature"` (`ss14-temperature`) |

## Source of truth (station levels)

| Path | Role |
| --- | --- |
| `Content.Shared/AlertLevel/AlertLevelSystem.cs` | `SetLevel`, additional-level helpers, optional `DispatchStationAnnouncement` |
| Fish additional level | `Resources/Prototypes/_Fish/ObrNadzor/alert_levels.yml` — id **`FishNadzor`**, `isAdditional: true`, `selectable: false`, sound `nadzor.ogg` |
| Station list wiring | `Resources/Prototypes/Entities/Stations/alert_levels.yml` includes `FishNadzor` |

Re-find: `rg ShowAlert Content.Shared/Alert` vs `rg TrySetAdditionalLevel Content.Shared/AlertLevel`. TTS-off oversight announce procedure: `ss14-announcements-system` / `ss14-obr-nadzor`.

## Public API (HUD `AlertsSystem`)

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

## Procedures

1. **New HUD icon** — alert prototype + `ShowAlert` / `UpdateAlert` / `ClearAlert` from shared/server logic; clamp severity with min/max helpers.
2. **Severity-only change** — prefer `UpdateAlert` over spamming `ShowAlert` every tick.
3. **Station code** — use `AlertLevelSystem`; for non-selectable additional levels (Nadzor) follow announce/sound flags in `ss14-announcements-system`.
4. **Nuke / comms UI** — station level lists and locks live with alert-level + communications UIs (`ss14-nuke`), not `AlertsSystem`.

## MUST

1. Show/clear HUD icons via `ShowAlert` / `ClearAlert` / category clears.
2. Distinguish HUD alerts from station alert levels in PRs and code review.
3. Keep Fish Nadzor affordances on alert-level prototypes + chat/audio paths, not ad-hoc HUD draws.

## MUST NOT

1. Writing alert UI state only on the client without server `ShowAlert`.
2. Reusing `"Weightless"` for unrelated warnings.
3. Clearing all alerts by deleting `AlertsComponent`.
4. Enabling `FishNadzor` with `announce: true` if TTS must stay off.

## Related skills

- `ss14-gravity` — Weightless alert
- `ss14-temperature` — temperature alert category
- `ss14-ui-hud` — HUD presentation
- `ss14-nuke` — station alert levels
- `ss14-obr-nadzor` — Fish nadzor UX
- `ss14-announcements-system` — TTS-off level activate
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — HUD vs station alerts

## Antipatterns

- Spamming `ShowAlert` every tick instead of `UpdateAlert`.
- Using obsolete `PopupClient` where an alert icon is the right signal.
