---
name: ss14-audio-system
description: "Audio system in SS14: playing sounds, positional audio, music, announcements. Use when adding or modifying sounds."
type: knowledge
lifecycle: active
---

# Audio System

## Basics

- Use SharedAudioSystem / AudioSystem.
- Positional sounds attached to entities.
- Announcements often use special audio + chat messages (see ObrNadzor PR).

## Best Practices

- Store sound paths in prototypes or constants.
- Prefer server-side playback for important events, client for UI.
- For long announcements (e.g. nadzor.ogg) play separately from TTS.

## Example from PR

ObrNadzor used custom OGG without TTS and with blackout timing.
