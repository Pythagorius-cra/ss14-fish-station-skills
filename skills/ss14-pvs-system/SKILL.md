---
name: ss14-pvs-system
description: "Potential Visibility Set (PVS) system in SS14. Controls which entities are sent to clients. Use when optimizing network traffic or debugging visibility issues."
type: knowledge
lifecycle: active
---

# PVS System

## What is PVS

PVS determines which entities a client can see and receive updates for. Reduces bandwidth by not sending irrelevant entities.

## Key Points

- Server calculates PVS based on position, range, and subscriptions.
- Entities outside PVS are not networked to that client.
- Important for large stations and performance.

## When Working with PVS

- New components that affect visibility should be careful with network fields.
- Test multi-client scenarios with PoolManager.
- See ss14-pvs-system in original fork for deep API.

## Best Practices

- Avoid forcing all entities to always be in PVS.
- Use for large maps / expeditions.
- From analysis: expedition vision boosts in FishNpcBrain interact with range.
