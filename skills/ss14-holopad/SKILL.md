---
name: ss14-holopad
description: "HolopadSystem and the Fish remote holopad viewer. Use when a holopad call or a remote viewer window changes."
type: knowledge
lifecycle: active
---

# Holopad

Station holopad calling/UI is `HolopadSystem` (server) with shared helpers on `SharedHolopadSystem`. Fish remote / transmitter viewers are a separate `_Fish/Holopad` path — do not confuse with ObrNadzor eyes (`ss14-obr-nadzor`).

## Timeless rules

1. Refresh UI through `UpdateUIState` / `UpdateAllUIStates` after power, lock, or call state changes.
2. Keep holopad sessions distinct from nadzor eyes and surveillance cameras.
3. Gate Fish remote entry with `CanCall` / `TryEnterView` / `TryExitView`.
4. Honor control-lock and broadcast cooldown helpers on `SharedHolopadSystem`.
5. Prefer `PopupEntity` for call fails.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Server calls / UI | `Content.Server/Holopad/HolopadSystem.cs` |
| Shared lock / cooldown | `Content.Shared/Holopad/SharedHolopadSystem.cs` |
| Comps | `HolopadComponent`, `HolopadUserComponent`, `HolopadHologramComponent`, `HolographicAvatarComponent` under `Content.Shared/Holopad/` |
| Client BUI | `Content.Client/Holopad/` |
| Fish remote viewer | `Content.Server/_Fish/Holopad/RemoteHolopadSystem.cs` |
| Fish comps / freeze | `Content.Shared/_Fish/Holopad/` |
| Fish window | `Content.Client/_Fish/Holopad/RemoteHolopadWindow.cs` |

## Public API (shape — re-read signatures)

```csharp
// HolopadSystem
public void UpdateAllUIStates()
public void UpdateUIState(Entity<HolopadComponent> entity, TelephoneComponent? telephone = null)

// SharedHolopadSystem
public bool IsHolopadControlLocked(Entity<HolopadComponent> entity, EntityUid? user = null)
public TimeSpan GetHolopadControlLockedPeriod(Entity<HolopadComponent> entity)
public bool IsHolopadBroadcastOnCoolDown(Entity<HolopadComponent> entity)
public TimeSpan GetHolopadBroadcastCoolDown(Entity<HolopadComponent> entity)

// RemoteHolopadSystem
public bool CanCall(EntityUid source, EntityUid receiver)
public bool IsListedFor(EntityUid source, EntityUid receiver) // => CanCall
public bool TryEnterView(Entity<RemoteHolopadTransmitterComponent> ent, EntityUid actor)
public bool TryExitView(Entity<RemoteHolopadViewerComponent> ent)
```

## MUST

1. Refresh UI after state changes.
2. Keep holopad ≠ nadzor ≠ surveillance.
3. Gate Fish remote with `CanCall` / enter / exit.

## MUST NOT

1. Parenting a nadzor eye to a holopad.
2. Using holopad as a substitute for surveillance cameras.
3. Skipping control-lock / broadcast cooldown checks.

## Related skills


- `ss14-speech-tts` — voice through holopad calls
- `ss14-verbs` — BUI / XAML windows
- `ss14-device-linking` — linked devices vs telephone
- `ss14-obr-nadzor` — oversight eyes
- `ss14-surveillance` — camera viewers
- `ss14-access` — console access on holopad machines
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent holopad APIs

## Antipatterns

- Leaving stale UI state after power loss.
- Mixing Fish remote viewer exit with deleting the actor mind.
