---
name: ss14-graphics-system
description: "Sprites, Appearance data, Fish bloom, and Fish vision overlays. Use when a prototype needs a sprite or a client-only overlay changes."
type: knowledge
lifecycle: active
---

# Graphics

Sprites are YAML `Sprite` data. Runtime visuals often use `Appearance.SetData` + client visualizers. Fish bloom/vision overlays are client-only under `Content.Client/_Fish/Graphics/`. CRT chrome is UI theme, not a world shader (`ss14-ui-hud`).

## Timeless rules

1. Keep world overlays in `Content.Client` — never reference bloom/vision overlay types from Shared.
2. Pair `Appearance.SetData` with a client visualizer that reads the same key.
3. Put Fish-only textures under `Resources/Textures/_Fish/` with attribution when that folder uses one.
4. CRT theme CVars drive UI widgets — do not fold CRT into `FishBloomOverlay`.
5. Tests assert component/CVar state — not pixels.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Prototype sprites / RSI | `Resources/Textures/` (+ `Resources/Textures/_Fish/`) |
| Appearance call sites | `rg Appearance.SetData Content.Shared Content.Client Content.Server` |
| Fish bloom | `Content.Client/_Fish/Graphics/Bloom/` — `FishBloomOverlay`, `FishBloomSystem` |
| Fish vision | `Content.Client/_Fish/Graphics/Vision/` — thermal/night/natural/light |
| Stock overlays disabled | `BloomOverlayTreeSystem.Disabled`, `LightingOverlaySystem.Disabled` under Bloom |
| CRT UI (≠ bloom) | `Content.Client/_Fish/Options/UI/Tabs/GraphicsTab.Bloom.cs`, CRT under `UserInterface/Crt/` — CVars `fish.crt_*` on `FishCVars` |
| RSI validation | `.github/workflows/validate-rsis.yml` (re-`rg name:` if renamed) |
| Option tests | `rg FishBloom Content.IntegrationTests/Tests/_Fish` |

## Public API (pattern)

```csharp
Appearance.SetData(uid, AmmoVisuals.Spent, spent); // example — re-read enum/key you use
```

Gun spent also raises `SpentAmmoChangedEvent` for despawn subscribers — visual and despawn are different listeners (`ss14-weapons-guns`).

## MUST

1. Keep world overlays client-only.
2. Pair `Appearance.SetData` with a visualizer.
3. Attribute Fish textures under `_Fish` when required by that folder's convention.

## MUST NOT

1. Editing stock lighting overlays in place when Fish already disables/replaces them.
2. Putting world overlays in shared code “so the server has it”.
3. Changing spent visuals without the event despawn subscribers need when despawn matters.

## Related skills

- `ss14-ui-hud` — BUI / CRT
- `ss14-surveillance` — camera view ≠ overlays
- `ss14-ipc-borg-modules` — module RSI states
- `ss14-alerts` — HUD icons ≠ world overlays
- `ss14-weapons-guns` — spent visuals
- `ss14-examine` — visor examine text vs world overlays
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — CRT ≠ bloom

## Antipatterns

- Screenshot-based integration assertions for bloom.
- Mixing CRT scanlines into `FishBloomOverlay`.
- Networking overlay class names to the client as gameplay authority.
