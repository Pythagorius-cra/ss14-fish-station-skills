---
name: ss14-speech-tts
description: "Speech, radio chat, and Sunrise TTS, including why ObrNadzor disables alert announce. Use when a spoken line or TTS voice changes."
type: knowledge
lifecycle: active
---

# Speech, radio, and TTS

`Content.Shared/Speech/SpeechSystem.cs` is general speech. `Content.Server/Radio/EntitySystems/RadioSystem.cs` and `Content.Shared/Radio/EntitySystems/SharedRadioSystem.cs` are radio. Fish IPC radio is `Content.Server/_Fish/Ipc/FishIpcRadioSystem.cs` and `FishIpcJobRadioSystem.cs`. The vocal module `FishIpcModuleVocalMod` keeps the built-in radio working after the battery dies. That behavior belongs in the IPC radio system, not in a new headset prototype.

Chat announcements use `IChatManager` (`Content.Server/Chat/Managers/IChatManager.cs`): `DispatchServerAnnouncement`, `SendAdminAnnouncement`, and `ChatMessageToManyFiltered`.

TTS is Sunrise: `Content.Server/_Sunrise/TTS/TTSSystem.cs` and `Content.Client/_Sunrise/TTS/TTSSystem.cs`. `VoiceMaskSystem` is `Content.Server/VoiceMask/VoiceMaskSystem.cs` with `VoiceMaskSystem.Sunrise.cs`. ObrNadzor's `ActivateOversightLevel` sets `announce: false` on `TrySetAdditionalLevel` because announce calls `DispatchStationAnnouncement`, which starts TTS and also cuts the sound on speakers. The nadzor text is then sent as `ChatChannel.Radio` without that path. `PlayOversightStartSound` has already played `nadzor.ogg`.

`HandOfferSystem` does not use TTS. It sends an emote with `SharedChatSystem.TrySendInGameICMessage` and `InGameICChatType.Emote`.

## Related skills

- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal, nadzor.ogg

## Antipatterns

- Enabling alert announce and also sending the radio line. Players hear TTS plus the typed line, and the ogg is cut.
- Playing TTS from the client `TTSSystem` for a server announcement. The server system speaks.
- Translating emote loc keys only in `en-US`. `hand-offer-give-emote` needs `ru-RU` too.
