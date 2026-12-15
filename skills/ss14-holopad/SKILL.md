---
name: ss14-holopad
description: "HolopadSystem and the Fish remote holopad viewer. Use when a holopad call or a remote viewer window changes."
type: knowledge
lifecycle: active
---

# Holopad

`Content.Server/Holopad/HolopadSystem.cs`, `Content.Shared/Holopad/SharedHolopadSystem.cs`, and `Content.Client/Holopad/HolopadSystem.cs` are the base pad.

Fish remote viewing is `Content.Server/_Fish/Holopad/RemoteHolopadSystem.cs` and `RemoteHolopadViewerComponent.cs`. The client window is `Content.Client/_Fish/Holopad/RemoteHolopadWindow.cs`.

This is not ObrNadzor. Nadzor spawns an eye and a blackout. The remote holopad viewer is a window on a pad. Do not call `BeginStationBlackout` from the holopad system.

AI eye code that nadzor touches is `Content.Shared/Silicons/StationAi/SharedStationAiSystem.cs` and `SharedStationAiSystem.Held.cs`, which PR #627 modified. A holopad change should not repeat those edits unless the pad is actually driving the AI eye.

## Related skills

- `ss14-speech-tts` — SpeechSystem, radio, Sunrise TTS
- `ss14-ui-hud` — BUI, XAML, EUI
- `ss14-device-linking` — signals vs pipes and power

## Antipatterns

- Playing `nadzor.ogg` when a holopad connects.
- Using `PlayGlobal` for a holopad ring. A pad is positional. `PlayPvs` or the holopad system's own sound is the local ring.
- Storing the remote viewer as `HandOfferComponent.Target`. Offers are item transfers.
