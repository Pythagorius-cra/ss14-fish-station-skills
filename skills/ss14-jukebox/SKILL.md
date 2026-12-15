---
name: ss14-jukebox
description: "JukeboxSystem, JukeboxPrototype tracks, and BUI playback messages. Use when a music track or the jukebox UI changes."
type: knowledge
lifecycle: active
---

# Jukebox

Station jukebox playback is server `JukeboxSystem` with shared `SharedJukeboxSystem`, `JukeboxComponent`, `JukeboxPrototype`, and BUI messages. Tracks are prototypes — restore/add songs via prototypes + audio resources, not hardcoded client playlists. Raw `PlayPvs` / global helpers: `ss14-audio-system`.

## Timeless rules

1. Track list is prototype-driven (`type: jukebox`); UI only selects ids.
2. Server owns `AudioStream` / selection (`SetSelectedTrack`); power loss must stop playback.
3. Do not invent playback method names — use BUI messages + `SetSelectedTrack`.
4. Announcement sting files are not jukebox catalog entries.
5. Prefer `PopupEntity` for machine fails.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Audio/Jukebox/JukeboxSystem.cs` | Selection / play / pause / stop / seek; power handling |
| `Content.Shared/Audio/Jukebox/SharedJukeboxSystem.cs` | Shared helpers (`IsPlaying` via `AudioStream`) |
| `Content.Shared/Audio/Jukebox/JukeboxComponent.cs` | Component + BUI message types |
| `Content.Shared/Audio/Jukebox/JukeboxPrototype.cs` | Track prototype (`ID`, `Name`, `Path`) |
| `Content.Shared/Audio/Jukebox/JukeboxUi.cs` | `JukeboxUiKey` |
| `Content.Client/Audio/Jukebox/` | Client system, BUI, `JukeboxMenu.xaml` |
| Catalog | `Resources/Prototypes/Catalog/Jukebox/Standard.yml` (`type: jukebox`) |
| Machine entity | `Resources/Prototypes/Entities/Structures/Machines/jukebox.yml` |
| Audio | `Resources/Audio/Jukebox/` (Fish extras under `Resources/Audio/_Fish/Jukebox/` if present) |

Re-find handlers: `rg JukeboxSelectedMessage\|OnJukeboxPlay Content.Server/Audio/Jukebox`.

## Public message API (BUI)

Defined on `JukeboxComponent.cs` (not invented method names):

- `JukeboxSelectedMessage(ProtoId<JukeboxPrototype> songId)`
- `JukeboxPlayingMessage`, `JukeboxPauseMessage`, `JukeboxStopMessage`
- `JukeboxSetTimeMessage(float songTime)`

Server subscribes to those messages. Selection lands in `SetSelectedTrack(Entity<JukeboxComponent?> ent, ProtoId<JukeboxPrototype> track)` (re-read signature). Play path resolves the prototype and uses `Audio.PlayPvs(jukeboxProto.Path, …)` with a limited max distance; stream handle lives on `JukeboxComponent.AudioStream`. Power loss stops playback (`PowerChangedEvent`).

`JukeboxPrototype` fields: required `Name`, required `SoundPathSpecifier Path`.

## Procedures

1. **Add a song** — new `- type: jukebox` row in the catalog YAML + OGG under `Resources/Audio/…` + locales if the UI string is localized separately.
2. **Change playback rules** — edit server `JukeboxSystem` message handlers; keep authority on the server stream, not a client-only playlist.
3. **Power / access** — follow existing machine power receiver + access patterns (`ss14-access`, `ss14-ui-hud`); refresh or close BUI on power loss like other activatable machines.
4. **Verify “missing song” reports** — check `Standard.yml` / audio folders on current `master` before claiming songs are missing in code (historical restore work is not a substitute for re-reading the catalog).

## MUST

1. Add/change songs via `JukeboxPrototype` + audio paths.
2. Drive playback through jukebox BUI messages / server system.
3. Keep announcement stings off this path (`ss14-announcements-system`, `nadzor.ogg`).

## MUST NOT

1. Hardcoding a client playlist that ignores prototypes.
2. Using jukebox APIs for CC announcement stings or admin global music.
3. Inventing a `PlayJukeboxTrack` helper name — use the real message handlers.
4. Claiming unrestored tracks without checking current prototypes.

## How to re-verify

| Concern | Search |
| --- | --- |
| BUI messages | `rg JukeboxSelectedMessage\|JukeboxPlayingMessage Content.Shared/Audio/Jukebox` |
| Server handlers / `SetSelectedTrack` | `Content.Server/Audio/Jukebox/JukeboxSystem.cs` |
| Track catalog | `Resources/Prototypes/Catalog/Jukebox/*.yml` (`type: jukebox`) |
| Audio assets | `Resources/Audio/Jukebox/` and `Resources/Audio/_Fish/Jukebox/` |

Power-loss path: confirm `PowerChangedEvent` still stops `AudioStream`. Do not document announcement OGGs as jukebox tracks.

## Invariants

- Track list is prototype-driven (`type: jukebox`); UI only selects ids.
- Server owns `AudioStream`; power loss must stop playback.
- Announcement sting files are not jukebox catalog entries.

## Related skills

- `ss14-audio-system` — SharedAudioSystem playback
- `ss14-ui-hud` — BUI/XAML
- `ss14-access` — machine access
- `ss14-announcements-system` — station announcements ≠ jukebox
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent jukebox APIs / missing-track myths
- `ss14-obr-nadzor` — oversight stings ≠ jukebox

## Antipatterns

- Playing global admin music through the jukebox entity API.
- Leaving BUI open/stale after power loss without refresh.
- Using obsolete `PopupClient`; prefer `PopupEntity`.
