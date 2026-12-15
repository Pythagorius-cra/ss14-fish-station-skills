---
name: ss14-audio-system
description: "SharedAudioSystem playback, ContentAudioSystem lobby music, jukebox prototypes, and the ObrNadzor nadzor.ogg path. Use when adding a sound or an announcement sting."
type: knowledge
lifecycle: active
---

# Audio

`SharedAudioSystem` is `Robust.Shared.Audio.Systems.SharedAudioSystem`. Content wraps lobby and round audio in `Content.Server/Audio/ContentAudioSystem.cs`, which extends `SharedContentAudioSystem` and injects the server `AudioSystem` as `_serverAudio`.

`ContentAudioSystem.Initialize` subscribes to `CCVars.LobbyMusicCollection`. If the named `SoundCollectionPrototype` is missing, `_lobbyMusicCollection` becomes null and the lobby stays silent. Do not assume the collection id always resolves.

## Three playback shapes

| Call | Where it is used | Who hears it |
| --- | --- | --- |
| `Audio.PlayPvs` | `SharedGunSystem.EjectCartridge` uses the cartridge `EjectSound`, volume `-1`, and `SharedContentAudioSystem.DefaultVariation` | PVS listeners around the entity |
| `PlayPredicted` | Shared interactions such as the wield example in `.agents/rules/ss14-interaction-flow.md` | Predicted locally for `user`, from the server for everyone else |
| `PlayGlobal(sound, filter, true)` | `ObrNadzorSystem.PlayOversightStartSound` | Recipients of the station filter |

`PlayPvs` inside predicted shared code replays unless the caller gates it with `IsFirstTimePredicted` or uses `PlayPredicted`. Gun ejection is already inside the gun system. Do not add a second unguarded `PlayPvs` for the same action.

## ObrNadzor, PR #627

`Resources/Audio/_Fish/Announcements/nadzor.ogg` is the file. `PlayOversightStartSound` resolves the alert level prototype `OversightAlertLevel` and plays `detail.Sound` with `PlayGlobal` to `_station.GetInOwningStation(station)`.

`TryStartTakeover` calls that method only when the oversight level is not already active and `_blackoutStates` does not already contain the station. `ActivateOversightLevel` then calls `TrySetAdditionalLevel(..., playSound: false, announce: false, force: true)` and sends the text itself through `IChatManager.ChatMessageToManyFiltered` on `ChatChannel.Radio`. The comment in `ObrNadzorSystem.Blackout.cs` says `FishNadzor` is `selectable: false`, so `force: true` is required, and announce is disabled so `AlertLevelSystem` does not also run TTS through `DispatchStationAnnouncement`.

The sound and the text are different steps. The sound plays at takeover. The text is sent when the level is applied, after `BlackoutDuration` / `OversightDelay` if the delay is positive. Do not add a second copy of `nadzor.ogg` on the text path.

## Jukebox

PR #584 restored the jukebox. The types on master are `Content.Server/Audio/Jukebox/JukeboxSystem.cs`, `Content.Shared/Audio/Jukebox/JukeboxComponent.cs`, `JukeboxPrototype.cs`, and `JukeboxUi.cs`. Tracks are prototype data on `JukeboxPrototype`, not hardcoded paths in the system.

## Related skills

- `ss14-obr-nadzor` — oversight console hub (#627)
- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise
- `ss14-prediction-system` — IGameTiming, obsolete popups, predicted side effects
- `ss14-jukebox` — JukeboxSystem / JukeboxPrototype

## Antipatterns

- Playing `nadzor.ogg` from the alert-level announce after `playSound: false` was set specifically to avoid a double sting and TTS.
- Using `IRobustRandom` to pick a lobby track in shared predicted code. `ContentAudioSystem` is server-side and already has `_robustRandom`.
- A new RSI-style path under `/Audio/` outside `_Fish` for a Fish-only sound. `nadzor.ogg` is under `Resources/Audio/_Fish/Announcements/`.
