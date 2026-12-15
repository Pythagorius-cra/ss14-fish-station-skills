---
name: ss14-surveillance
description: "SurveillanceCameraSystem and how it differs from ObrNadzor eyes. Use when a camera, monitor, or security eye changes."
type: knowledge
lifecycle: active
---

# Surveillance

Station cameras/monitors are `SurveillanceCameraSystem` (extends shared). ObrNadzor eyes are a different path — mover relay / eye entity, **not** `AddActiveViewer` on cameras (`ss14-obr-nadzor`, `ss14-pvs-system`). Holopad remote viewers are also separate (`ss14-holopad`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/SurveillanceCamera/Systems/SurveillanceCameraSystem.cs` | Camera viewers |
| Shared surveillance camera systems/comps | Shared base |
| Monitors / camera consoles | UI consumers |
| ObrNadzor eye systems | ≠ cameras |

## Public API

```csharp
public const int CameraNameLimit = 32;
public bool IsGettingViewed(Entity<SurveillanceCameraComponent?> ent)
public override void SetActive(EntityUid camera, bool setting, SurveillanceCameraComponent? component = null)
public void AddActiveViewer(EntityUid camera, EntityUid player, EntityUid? monitor = null, SurveillanceCameraComponent? component = null, ActorComponent? actor = null)
public void AddActiveViewers(EntityUid camera, HashSet<EntityUid> players, EntityUid? monitor = null, SurveillanceCameraComponent? component = null)
public void SwitchActiveViewers(EntityUid oldCamera, EntityUid newCamera, HashSet<EntityUid> players, EntityUid? monitor = null, /* comps */)
public void RemoveActiveViewer(EntityUid camera, EntityUid player, EntityUid? monitor = null, /* ... */)
public void RemoveActiveViewers(EntityUid camera, HashSet<EntityUid> players, EntityUid? monitor = null, SurveillanceCameraComponent? component = null)
```

Events: `OnSurveillanceCameraViewerAddEvent`, `OnSurveillanceCameraViewerRemoveEvent`, `SurveillanceCameraDeactivateEvent`, `SurveillanceCameraSetActiveAttemptEvent`.

## Fish-specific notes

Never parent an ObrNadzor eye to a camera as a shortcut. Do not `AddForceSend` the whole station for camera UI (`ss14-pvs-system`). Prefer `PopupEntity` for monitor access fails (`ss14-access`).

## MUST

1. Add/remove viewers through the ActiveViewer APIs.
2. Activate cameras with `SetActive` and honor set-active attempt cancellation.
3. Keep surveillance distinct from nadzor eyes and holopad remote view.

## MUST NOT

1. Using surveillance APIs for ObrNadzor observe sessions.
2. Leaving viewers registered after monitor close / player detach.
3. Exceeding `CameraNameLimit` without validation.

## Related skills

- `ss14-obr-nadzor` — eye relay
- `ss14-holopad` — remote holopad view
- `ss14-pvs-system` — visibility
- `ss14-access` — console access
- `ss14-ui-hud` — monitor UI
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — nadzor ≠ camera

## Notes for agents

- Always remove viewers on monitor close / player detach to avoid leaked view subscriptions.
- Camera names are limited to `CameraNameLimit` (32).
- Cross-link `ss14-obr-nadzor` and `ss14-holopad` when eyes/viewers are confused.

## Antipatterns

- Switching cameras without `SwitchActiveViewers` and leaking old viewer sets.
- Using obsolete `PopupClient`; prefer `PopupEntity`.
