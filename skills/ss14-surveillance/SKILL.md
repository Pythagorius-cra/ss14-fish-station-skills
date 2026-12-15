---
name: ss14-surveillance
description: "SurveillanceCameraSystem and how it differs from ObrNadzor eyes. Use when a camera, monitor, or security eye changes."
type: knowledge
lifecycle: active
---

# Surveillance

Station cameras/monitors are `SurveillanceCameraSystem` (extends shared). ObrNadzor eyes are a different path — mover relay / eye entity, **not** `AddActiveViewer` on cameras (`ss14-obr-nadzor`, `ss14-pvs-system`). Holopad remote viewers are also separate (`ss14-holopad`).

## Timeless rules

1. Register/unregister viewers only through `AddActiveViewer(s)` / `RemoveActiveViewer(s)` / `SwitchActiveViewers`.
2. Activate with `SetActive` and honor `SurveillanceCameraSetActiveAttemptEvent` cancellation.
3. Enforce `CameraNameLimit` (32) before applying names.
4. Never reuse surveillance viewer APIs for ObrNadzor eyes or holopad remote view.
5. Prefer `PopupEntity` for monitor access fails (obsolete `PopupClient` forbidden).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/SurveillanceCamera/Systems/SurveillanceCameraSystem.cs` | Active viewers, activate, name limit |
| `Content.Shared/SurveillanceCamera/SharedSurveillanceCameraSystem.cs` | Shared base / virtual `SetActive` |
| `SurveillanceCameraMonitorSystem.cs` | Monitor UI viewer add/remove/switch |
| ObrNadzor / holopad | ≠ this API |

Re-find: `rg AddActiveViewer\|CameraNameLimit Content.Server/SurveillanceCamera`.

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

Events: `OnSurveillanceCameraViewerAddEvent`, `OnSurveillanceCameraViewerRemoveEvent`, `SurveillanceCameraDeactivateEvent`, `SurveillanceCameraSetActiveAttemptEvent` (cancellable on activate).

## Procedures

1. **Monitor open** — `AddActiveViewer` / `AddActiveViewers` for the active camera; on close/detach always `RemoveActiveViewer(s)`.
2. **Switch camera** — `SwitchActiveViewers` (removes from old, adds to new); do not leave leaked viewer sets.
3. **Power / activate** — `SetActive` raises set-active attempt; honor cancellation.
4. **Naming** — enforce `CameraNameLimit` (32) before applying names.
5. **Fish eyes** — never parent an ObrNadzor eye to a camera; never `AddForceSend` the whole station for camera UI.

## MUST

1. Add/remove viewers through the ActiveViewer APIs.
2. Activate cameras with `SetActive` and honor attempt cancellation.
3. Keep surveillance distinct from nadzor eyes and holopad remote view.

## MUST NOT

1. Using surveillance APIs for ObrNadzor observe sessions.
2. Leaving viewers registered after monitor close / player detach.
3. Exceeding `CameraNameLimit` without validation.
4. Using obsolete `PopupClient` for monitor access fails — prefer `PopupEntity` (`ss14-access`).

## How to re-verify

1. `rg AddActiveViewer\|RemoveActiveViewer\|CameraNameLimit Content.Server/SurveillanceCamera`
2. Confirm monitor close/detach paths still remove viewers (`SurveillanceCameraMonitorSystem`).
3. Confirm ObrNadzor eye code does **not** call `AddActiveViewer` — see `ss14-obr-nadzor`.
4. Name length still capped at `CameraNameLimit` (32) before applying.

## Invariants

- Viewer registration is explicit add/remove — leaks cause stuck camera views.
- Camera name length is capped (`CameraNameLimit`).
- Nadzor/holopad remote view must not reuse surveillance viewer APIs.

## Related skills

- `ss14-obr-nadzor` — eye relay
- `ss14-holopad` — remote holopad view
- `ss14-pvs-system` — visibility
- `ss14-access` — console access
- `ss14-ui-hud` — monitor UI
- `ss14-announcements-system` — nadzor audio/text ≠ cameras
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — nadzor ≠ camera

## Antipatterns

- Switching cameras without `SwitchActiveViewers` and leaking old viewer sets.
- Treating camera monitors as a shortcut for oversight takeover.
