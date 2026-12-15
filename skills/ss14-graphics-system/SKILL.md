---
name: ss14-graphics-system
description: "Sprites, Appearance data, Fish bloom, and Fish vision overlays. Use when a prototype needs a sprite or a client-only overlay changes."
type: knowledge
lifecycle: active
---

# Graphics

Sprites are YAML `Sprite` data. Runtime visuals often use `Appearance.SetData` + client visualizers. Fish bloom/vision overlays are client-only under `Content.Client/_Fish`. CRT chrome is UI theme, not a world shader (`ss14-ui-hud`).

## Source of truth

| Path | Role |
| --- | --- |
| Prototype `Sprite` / RSI under `Resources/Textures/` | Sprite data |
| `Resources/Textures/_Fish/` (+ attributions) | Fish textures |
| Appearance systems / `Appearance.SetData` call sites | Runtime visuals |
| `Content.Client/_Fish/Graphics/Bloom/*` | Fish bloom |
| `Content.Client/_Fish/*Vision*` / thermal overlays | Fish vision |
| `.github/workflows/validate-rsis.yml` | RSI validation |
| Integration tests under `_Fish/Graphics/` | Option tests |

## Public API

Pattern (not a Fish wrapper type):

```csharp
Appearance.SetData(uid, AmmoVisuals.Spent, spent); // example from SharedGunSystem.SetCartridgeSpent
```

Visualizers read appearance data on the client. Execution paths that skip `SetCartridgeSpent` must still `SetData` if they change spent visuals. Gun spent also raises `SpentAmmoChangedEvent` for despawn subscribers — visual and despawn are different listeners.

## Fish-specific notes

Bloom: `FishBloomOverlay` (+ Batching/Occlusion), `FishBloomSystem`, stock overlays disabled via `BloomOverlayTreeSystem.Disabled` / `LightingOverlaySystem.Disabled`. Vision: thermal/night/natural/light overlays + `FishVisionSystem` / Fish night/thermal systems. Other client partials: item switch visuals, borg Mk2 visuals, melee Mk2 lunge, clothing visor overlay. CRT CVars `fish.crt_theme_enabled` / `fish.crt_effects_enabled` are `CLIENTONLY | ARCHIVE` for UI widgets under `UserInterface/Crt/`. Tests assert component/CVar state — not pixels (`FishBloomOptionsTest` pattern).

## MUST

1. Keep world overlays in `Content.Client` — never reference `FishBloomOverlay` from Shared.
2. Pair `Appearance.SetData` with a client visualizer.
3. Put Fish-only textures under `Textures/_Fish/` with attribution yaml when the folder uses one.

## MUST NOT

1. Editing stock `LightingOverlaySystem` in place (Fish already disables/replaces).
2. Putting world overlays in shared code “so the server has it”.
3. Changing `AmmoVisuals.Spent` without the event `SpentCasingSystem` needs when despawn matters.

## Related skills

- `ss14-ui-hud` — BUI / CRT
- `ss14-surveillance` — camera view ≠ overlays
- `ss14-ipc-borg-modules` — module RSI states
- `ss14-alerts` — HUD icons ≠ world overlays
- `ss14-weapons-guns` — spent visuals
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — CRT ≠ bloom

## Notes for agents

- RSI validation workflows fail PRs with bad RSI metadata — run local checks before claiming sprite-only fixes.
- Thermal/night vision overlays are client; do not network overlay class names.
- Cross-link `ss14-examine` for visor examine text vs world overlays.

## Antipatterns

- Screenshot-based integration assertions for bloom.
- Mixing CRT scanlines into `FishBloomOverlay`.

## Cross-checks

- Route via `ss14-skill-router` when the symptom is ambiguous.
- Refuse invented APIs with `ss14-anti-hallucination`.
- Prefer `PopupEntity` over obsolete `PopupClient` in fail paths.
