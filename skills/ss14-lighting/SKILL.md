---
name: ss14-lighting
description: "Powered lights, handheld lights, bulbs, emergency lights, and Sunrise sparks/alert colors. Use when station lamps, flashlights, or light bulbs change."
type: knowledge
lifecycle: active
---

# Lighting

Station fixtures use `SharedPoweredLightSystem` (bulb container, toggle, damage). Handheld lights use `SharedHandheldLightSystem` / server `HandheldLightSystem`. This skill is **fixture/handheld lighting**, not engine light rendering overlays and not electrical **Lightning** bolts (`LightningSystem`).

## Timeless rules

1. Insert/eject/replace bulbs through `InsertBulb` / `EjectBulb` / `ReplaceBulb` / `TryDestroyBulb` — not by deleting container entities blindly.
2. Toggle fixtures with `ToggleLight` / `SetState`; handheld with `TurnOn` / `TurnOff` / `SetActivated`.
3. Powered lights need power receivers — a “dark room” bug may be APC/net (`ss14-power-apc`), not the bulb API.
4. Sunrise: emergency lights follow alert-level colors (`EmergencyLightSystem.AlertLevels`); sparks use `SunrisePoweredLightSparksSystem` — re-read before changing visuals.
5. Prefer `PopupEntity` for missing/dead cells on handhelds (already in server `HandheldLightSystem`).
6. Do not confuse `Content.Server/Lightning` (bolts) with `Content.Server/Light` (lamps).

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Powered light API | `Content.Shared/Light/EntitySystems/SharedPoweredLightSystem.cs` |
| Server powered | `Content.Server/Light/EntitySystems/PoweredLightSystem.cs` |
| Handheld | `SharedHandheldLightSystem.cs`, `Content.Server/Light/EntitySystems/HandheldLightSystem.cs` |
| Replacer / RGB / slim | `LightReplacerSystem`, `SharedRgbLightControllerSystem`, `SlimPoweredLightSystem` |
| Emergency | `SharedEmergencyLightSystem`, Sunrise `EmergencyLightSystem.AlertLevels.cs` |
| Sparks | `Content.Server/_Sunrise/Light/EntitySystems/SunrisePoweredLightSparksSystem.cs` |
| Components | `PoweredLightComponent`, `HandheldLightComponent`, `LightReplacerComponent` |
| ≠ bolts | `Content.Server/Lightning/LightningSystem.cs` |
| Cue | `rg InsertBulb\|ToggleLight\|TurnOn Content.Shared/Light Content.Server/Light` |

## Source of truth

| Path | Role |
| --- | --- |
| `SharedPoweredLightSystem.cs` | Bulb container, toggle, damage, destroy |
| `PoweredLightComponent.cs` | Fixture state |
| `SharedHandheldLightSystem.cs` / server handheld | Flashlights / lanterns |
| `LightReplacerSystem.cs` | Multi-bulb replacer tool |
| `ItemTogglePointLightSystem.cs` | Item-toggle point lights |
| `SharedRgbLightControllerSystem.cs` | RGB controllers |
| `EmergencyLightSystem.AlertLevels.cs` (Sunrise) | Alert-driven color / force-on |
| `SunrisePoweredLightSparksSystem.cs` | Spark visuals on fixtures |
| Client `PoweredLightVisualizerSystem` | Appearance only |

## Public API (shape — re-read signatures)

```csharp
// SharedPoweredLightSystem
public bool InsertBulb(EntityUid uid, EntityUid bulbUid, PoweredLightComponent? light = null, EntityUid? user = null, bool playAnimation = false)
public EntityUid? EjectBulb(EntityUid uid, EntityUid? userUid = null, PoweredLightComponent? light = null)
public bool ReplaceBulb(EntityUid uid, EntityUid bulb, PoweredLightComponent? light = null)
public bool TryDestroyBulb(EntityUid uid, PoweredLightComponent? light = null, EntityUid? user = null)
public void ToggleLight(EntityUid uid, PoweredLightComponent? light = null)
public void SetState(EntityUid uid, bool state, PoweredLightComponent? light = null)
public const string LightBulbContainer = "light_bulb";

// SharedHandheldLightSystem
public void SetActivated(EntityUid uid, bool activated, HandheldLightComponent? component = null, bool makeNoise = true)
public abstract bool TurnOff(Entity<HandheldLightComponent> ent, bool makeNoise = true)
public abstract bool TurnOn(EntityUid user, Entity<HandheldLightComponent> uid)
```

## Procedures

1. **Replace bulb** — `EjectBulb` / `InsertBulb` or `ReplaceBulb`; use replacer system for bulk tools.
2. **Break light** — damage path / `TryDestroyBulb`; then fix via insert.
3. **Handheld cell** — follow server handheld cell checks; `PopupEntity` on missing/dead cell.
4. **Alert emergency lights** — change alert visual details, not per-light hardcoded colors in map YAML alone.
5. **Dark area** — verify APC / power receiver before rewriting light systems (`ss14-power-apc`).

## MUST

1. Change bulbs through powered-light bulb APIs.
2. Prefer `PopupEntity` for handheld cell fails.
3. Separate fixture lighting from `LightningSystem` bolts.

## MUST NOT

1. Client-only visualizer edits as a fix for server light state.
2. Hardcoding emergency colors that alert-level system already drives.
3. Inventing lighting CI job names.

## Related skills

- `ss14-power-apc` — unpowered fixtures / blackout
- `ss14-device-linking` — signal-toggled lights if linked
- `ss14-wires` — some light machines
- `ss14-graphics-system` — overlays ≠ gameplay light state
- `ss14-construction` — building fixtures
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent light APIs

## Antipatterns

- Fixing station blackout by spawning always-on point lights.
- Editing `LightningSystem` when the bug is a broken bulb container.
