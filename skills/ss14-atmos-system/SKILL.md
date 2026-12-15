---
name: ss14-atmos-system
description: "Atmospherics system in SS14: gas mixtures, pipes, vents, air alarms, and how to extend them in _Fish. Use when working with atmos, gas, or environmental systems."
type: knowledge
lifecycle: active
---

# Atmos System

## Core Concepts

- Gas mixtures stored on entities via components.
- Pipes, vents, scrubbers, air alarms are entities with specific components.
- Shared logic in Content.Shared, server simulation in Content.Server.

## Extending in _Fish

Prefer new systems or partials in `Content.Shared/_Fish/` and `Content.Server/_Fish/`.
Do not edit vanilla atmos files without markers.

## Common Patterns

- Subscribe to atmos events (pressure, temperature changes).
- Use CVars for tunable thresholds.
- Always test with integration tests that spawn pipes/vents and check gas state after ticks.

## From Existing Skills

See also ss14-atmos-system-core and ss14-atmos-system-api in the original fork for API details.
