---
name: ss14-graphics-system
description: "Graphics, sprites, animations, overlays, shaders in SS14. Use when adding visuals or fixing appearance."
type: knowledge
lifecycle: active
---

# Graphics System

## Components

- SpriteComponent for static/animated sprites.
- Appearance / GenericVisualizer for state-based visuals.
- Overlays for screen effects.
- AnimationPlayer for complex sequences.

## Rules

- Sprites in /Textures/_Fish/ for fork content.
- Keep client-side only logic in Content.Client.
- Test visual changes in-game; unit tests rarely cover graphics.

## From Fork Skills

Detailed API in ss14-graphics-sprite-system, ss14-graphics-animation-player, etc.
