---
name: ss14-jukebox
description: "JukeboxSystem and JukeboxPrototype tracks restored in PR #584. Use when a music track or the jukebox UI changes."
type: knowledge
lifecycle: active
---

# Jukebox

PR #584 put the jukebox back. The types are:

- `Content.Server/Audio/Jukebox/JukeboxSystem.cs`
- `Content.Shared/Audio/Jukebox/JukeboxComponent.cs`
- `Content.Shared/Audio/Jukebox/JukeboxPrototype.cs`
- `Content.Shared/Audio/Jukebox/JukeboxUi.cs`

Tracks are `JukeboxPrototype` entries, not a list inside `ContentAudioSystem`. Lobby music is the other path: `ContentAudioSystem` listens to `CCVars.LobbyMusicCollection` and resolves a `SoundCollectionPrototype`. A missing collection makes the lobby silent. A missing jukebox prototype makes that track unavailable. They fail separately.

Playback for a machine in the world should go through `JukeboxSystem` so one entity owns the stream. `PlayGlobal` is for station-wide stings such as `nadzor.ogg`. A jukebox that calls `PlayGlobal` plays for the whole station filter, which is not a jukebox.

## Related skills

- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text
- `ss14-audio-system` — PlayPvs / PlayPredicted / PlayGlobal, nadzor.ogg
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Adding tracks only as loose files under `Resources/Audio` without a `JukeboxPrototype`.
- Using `IRobustRandom` on the client to pick the next track. The server system owns playback.
- Routing the jukebox through TTS. TTS is speech. The jukebox is music.
