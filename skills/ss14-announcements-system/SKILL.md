---
name: ss14-announcements-system
description: "Station announcements, alert-level text, and the ObrNadzor split between nadzor.ogg and radio text. Use when a global message or alert sound is added."
type: knowledge
lifecycle: active
---

# Announcements

There is no single `AnnouncementSystem` on this fork. Station text goes through `IChatManager` and alert levels. The interface `Content.Server/Chat/Managers/IChatManager.cs` exposes `DispatchServerAnnouncement` and `SendAdminAnnouncement`. Filtered station radio uses `ChatMessageToManyFiltered`.

ObrNadzor is the Fish reference implementation for “custom sting + radio text, TTS off”. Start at `ss14-obr-nadzor` for the full session map (observe, blackout, eye, virtual items); this skill owns the announcement half.

## ObrNadzor, PR #627

Files:

- `Content.Server/_Fish/ObrNadzor/ObrNadzorSystem.cs`
- `ObrNadzorSystem.Blackout.cs`
- `ObrNadzorSystem.Observe.cs`
- `ObrNadzorSystem.Takeover.cs`
- `Content.Shared/_Fish/ObrNadzor/ObrNadzorConsoleComponent.cs`
- `ObrNadzorOperatorComponent.cs` is not the session component. The session component written in `TryStartTakeover` is `ObrNadzorSessionComponent` on the actor. The eye gets `ObrNadzorEyeComponent`.
- UI: `Content.Client/_Fish/ObrNadzor/ObrNadzorBoundUserInterface.cs`, `ObrNadzorWindow.xaml`, `ObrNadzorConfirmWindow.xaml`
- Prototypes: `Resources/Prototypes/_Fish/ObrNadzor/`
- Locale: `Resources/Locale/en-US/_strings/_fish/obr_nadzor.ftl` and `ru-RU`
- Audio: `Resources/Audio/_Fish/Announcements/nadzor.ogg`
- Test: `Content.IntegrationTests/Tests/_Fish/ObrNadzor/ObrNadzorIntegrationTests.cs`

`TryStartTakeover` calls `CanStartTakeover`. On failure with `invalidBeacon` it clears targeting and refreshes the UI. When the oversight level is not active and this station is not already in `_blackoutStates`, it calls `PlayOversightStartSound` and `BeginStationBlackout` with `BlackoutDuration`, `OversightAlertLevel`, and `OversightDelay`.

`PlayOversightStartSound` plays the alert prototype's `Sound` with `SharedAudioSystem.PlayGlobal` to the station filter.

`ActivateOversightLevel` runs after the delay. It calls `_alertLevel.TrySetAdditionalLevel(station, oversightLevel, enabled: true, playSound: false, announce: false, force: true)`. `force` is required because the level is not selectable. `announce: false` skips `DispatchStationAnnouncement`, which would start TTS and also cut the sound off the speakers. The method then sends `alert-level-fish-nadzor-code-announcement` itself on `ChatChannel.Radio`, wrapped with `chat-manager-sender-announcement-wrap-message`, and writes an admin log of `LogType.Chat`.

`BeginStationBlackout` records the APC set it disabled. `RestoreBlackout` walks that set, skips deleted APCs, and turns them back on. Overlapping blackouts were a CodeRabbit comment on the PR. The current code cancels a pending oversight activation for the station before starting another delay. Read `CancelPendingOversightActivation` before adding a second timer.

`EndSession` is idempotent. If `OperatorBody`, `RemoteEntity`, `Opener`, and `TargetBeacon` are all null, it returns. It sets `session.Ending`, removes the eye relay, deletes virtual items with `DeleteInHandsMatching`, and removes `ReleaseAction`.

CodeRabbit also required `RemoveRelay` rather than deleting `RelayInputMoverComponent` directly, and required clearing a beacon selection if the operator disconnects before the session starts. `Opener` left set was blocking the console. `TryStartTakeover` sets `Opener = null` once the session body is stored.

## Other speakers

`Content.Server/_Sunrise/AnnouncementSpeaker/AnnouncementSpeakerSystem.cs` is the Sunrise speaker. A Fish console that should not TTS follows the nadzor pattern: play audio yourself, then send chat text with announce disabled on the alert API.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal, nadzor.ogg
- `ss14-speech-tts` — SpeechSystem, radio, Sunrise TTS
- `ss14-alerts` — mob alerts vs station alert levels
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-surveillance` — SurveillanceCameraSystem vs nadzor eye

## Antipatterns

- Calling `DispatchServerAnnouncement` from takeover and also `PlayGlobal`. Players get two messages.
- Leaving `announce: true` on `TrySetAdditionalLevel` for `FishNadzor`. That re-enables TTS.
- Restoring every APC on the station. `RestoreBlackout` only restores the set this blackout disabled.
- Forgetting `force: true` on a non-selectable level. The set call fails and the text never sends.
