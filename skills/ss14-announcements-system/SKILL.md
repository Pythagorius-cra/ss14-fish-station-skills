---
name: ss14-announcements-system
description: "Announcements, global messages, blackouts, audio announcements. Used in ObrNadzor and similar features."
type: knowledge
lifecycle: active
---

# Announcements System

## Patterns

- Chat messages + audio.
- Temporary effects (blackout, AI core).
- Server-side authority for global events.

## From ObrNadzor PR

- Custom OGG announcement without TTS.
- Station blackout.
- Temporary AI core creation.
- Specific timing and conditions.

## Best Practices

- Separate audio from text.
- Use CVars for duration if tunable.
- Test multi-client to ensure all players hear it.
