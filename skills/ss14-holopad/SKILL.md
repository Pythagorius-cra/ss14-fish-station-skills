---
name: ss14-holopad
description: "HolopadSystem and the Fish remote holopad viewer. Use when a holopad call or a remote viewer window changes."
type: knowledge
lifecycle: active
---

# Holopad

Station holopad calling/UI is `HolopadSystem` (server) with shared helpers on `SharedHolopadSystem`. Fish remote / transmitter viewers are a separate `_Fish/Holopad` path — do not confuse with ObrNadzor eyes (`ss14-obr-nadzor`).

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Holopad/HolopadSystem.cs` | Calls, UI state |
| `Content.Shared/Holopad/SharedHolopadSystem.cs` | Lock / broadcast cooldown |
| `Content.Shared/Holopad/HolopadComponent.cs` | Holopad data |
| `Content.Shared/Holopad/HolopadUserComponent.cs` | Active user |
| `Content.Shared/Holopad/HolopadHologramComponent.cs` | Hologram |
| `Content.Shared/Holopad/HolographicAvatarComponent.cs` | Avatar |
| `Content.Client/Holopad/HolopadSystem.cs` | Client |
| `Content.Client/Holopad/HolopadBoundUserInterface.cs` | BUI |
| `Content.Server/_Fish/Holopad/RemoteHolopadSystem.cs` | Fish remote viewer |
| `Content.Shared/_Fish/Holopad/RemoteHolopadComponent.cs` | Fish remote comps |
| `Content.Shared/_Fish/Holopad/RemoteViewerFrozenSystem.cs` | Frozen viewer |
| `Content.Client/_Fish/Holopad/RemoteHolopadWindow.cs` | Fish window |

## Public API

From `HolopadSystem`:

```csharp
public void UpdateAllUIStates()
public void UpdateUIState(Entity<HolopadComponent> entity, TelephoneComponent? telephone = null)
```

From `SharedHolopadSystem`:

```csharp
public bool IsHolopadControlLocked(Entity<HolopadComponent> entity, EntityUid? user = null)
public TimeSpan GetHolopadControlLockedPeriod(Entity<HolopadComponent> entity)
public bool IsHolopadBroadcastOnCoolDown(Entity<HolopadComponent> entity)
public TimeSpan GetHolopadBroadcastCoolDown(Entity<HolopadComponent> entity)
```

From Fish `RemoteHolopadSystem`:

```csharp
public bool CanCall(EntityUid source, EntityUid receiver)
public bool IsListedFor(EntityUid source, EntityUid receiver) // => CanCall
public bool TryEnterView(Entity<RemoteHolopadTransmitterComponent> ent, EntityUid actor)
public bool TryExitView(Entity<RemoteHolopadViewerComponent> ent)
```

## Fish-specific notes

Remote holopad viewing uses `RemoteHolopadViewerComponent` / transmitter components and `RemoteViewerFrozenComponent`. ObrNadzor uses `ObrNadzorEyeComponent` — never parent a nadzor eye to a holopad as a shortcut for cameras (`ss14-surveillance`).

## MUST

1. Refresh UI through `UpdateUIState` / `UpdateAllUIStates` after power, lock, or call state changes.
2. Keep holopad sessions distinct from nadzor eyes and surveillance cameras.
3. Gate Fish remote entry with `CanCall` / `TryEnterView` / `TryExitView`.

## MUST NOT

1. Parenting a nadzor eye to a holopad.
2. Using holopad as a substitute for surveillance cameras.
3. Skipping control-lock / broadcast cooldown checks from `SharedHolopadSystem`.

## Related skills

- `ss14-speech-tts` — voice through holopad calls
- `ss14-ui-hud` — BUI / XAML windows
- `ss14-device-linking` — linked devices vs telephone
- `ss14-obr-nadzor` — oversight eyes (#627)
- `ss14-surveillance` — camera viewers
- `ss14-access` — console access on holopad machines
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent holopad APIs

## Antipatterns

- Leaving stale UI state after power loss — refresh via `UpdateUIState`.
- Granting holopad control without the lock helpers the machine already uses.
- Mixing Fish remote viewer exit with deleting the actor mind.
- Using `PopupClient`; prefer `PopupEntity`.
