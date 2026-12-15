---
name: ss14-audio-system
description: "SharedAudioSystem playback, ContentAudioSystem lobby music, jukebox prototypes, and the ObrNadzor nadzor.ogg path. Use when adding a sound or an announcement sting."
type: knowledge
lifecycle: active
---

# Audio

Engine playback is Robust `SharedAudioSystem`. Content lobby/round audio is `Content.Server/Audio/ContentAudioSystem.cs` (extends `SharedContentAudioSystem`). Jukebox tracks are prototypes (`ss14-jukebox`). ObrNadzor uses a dedicated announcement sting path (`ss14-obr-nadzor`).

## Timeless rules

1. **Pick the correct playback shape:** `PlayPvs` (local), `PlayPredicted` (shared interaction), or `PlayGlobal` + filter (station-wide).
2. **Predicted paths must not double-fire.** Gate unguarded `PlayPvs` with first-time-predicted, or use `PlayPredicted`.
3. **Custom announcement stings:** play audio yourself; keep alert `playSound: false` / `announce: false` so AlertLevel TTS does not double-sting (`ss14-announcements-system`).
4. **Fish-only sounds live under `Resources/Audio/_Fish/`.**
5. **Jukebox tracks are prototypes**, not hardcoded song lists in the system (`ss14-jukebox`).

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Engine playback | Robust `SharedAudioSystem` — `PlayPvs`, `PlayPredicted`, `PlayGlobal` |
| Content lobby audio | `Content.Server/Audio/ContentAudioSystem.cs` |
| Jukebox | `Content.Server/Audio/Jukebox/JukeboxSystem.cs` + prototypes |
| Nadzor sting file | `Resources/Audio/_Fish/Announcements/nadzor.ogg` |
| Oversight playback | `PlayOversightStartSound` in `Content.Server/_Fish/ObrNadzor/` |
| Predicted audio hygiene | `ss14-prediction-system` |

## Source of truth

| Path | Role |
| --- | --- |
| Robust `SharedAudioSystem` | `PlayPvs` / predicted / global helpers |
| `Content.Shared/Audio/SharedContentAudioSystem.cs` | Content shared audio |
| `Content.Server/Audio/ContentAudioSystem.cs` | Lobby / server audio |
| Client `Content.Client/Audio/ContentAudioSystem*.cs` | Lobby/ambient client |
| `Content.Server/Audio/Jukebox/JukeboxSystem.cs` | Jukebox |
| `Resources/Audio/_Fish/Announcements/nadzor.ogg` | ObrNadzor sting |
| ObrNadzor systems | `PlayOversightStartSound` |

## Public API

Playback shapes used in Content:

| Call | Example | Audience |
| --- | --- | --- |
| `Audio.PlayPvs` | `SharedGunSystem.EjectCartridge` (`EjectSound`) | PVS around entity |
| `PlayPredicted` | Shared interactions (wield examples) | Predicted for user + server others |
| `PlayGlobal(sound, filter, true)` | `ObrNadzorSystem.PlayOversightStartSound` | Station filter recipients |

`ContentAudioSystem.Initialize` subscribes to `CCVars.LobbyMusicCollection`. Missing `SoundCollectionPrototype` → null collection → silent lobby.

## Fish-specific notes

ObrNadzor: `PlayOversightStartSound` resolves the oversight alert level sound and `PlayGlobal`s it to the station filter. Activation uses `TrySetAdditionalLevel(..., playSound: false, announce: false, force: true)` then radio text — announce false avoids AlertLevel TTS double-sting. Sound at takeover; text when the level applies (after any delay). Durations/ids: re-read `ObrNadzorConsoleComponent` (`ss14-obr-nadzor`).

## MUST

1. Pick the correct playback shape (Pvs / Predicted / Global+filter).
2. Gate predicted `PlayPvs` with first-time-predicted or use `PlayPredicted`.
3. Keep Fish-only sounds under `_Fish` audio folders.

## MUST NOT

1. Playing `nadzor.ogg` again on the announce path after `playSound: false`.
2. Using `IRobustRandom` to pick lobby tracks in shared predicted code.
3. Hardcoding jukebox songs in the system instead of `JukeboxPrototype`.

## Related skills

- `ss14-obr-nadzor` — oversight sting / text split
- `ss14-announcements-system` — announce vs TTS-off text
- `ss14-jukebox` — track prototypes
- `ss14-weapons-guns` — eject sounds
- `ss14-prediction-system` — predicted audio
- `ss14-speech-tts` — TTS vs raw audio
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — double-sting myths

## Antipatterns

- A second unguarded `PlayPvs` for the same gun eject.
- Putting Fish-only audio outside `_Fish`.
