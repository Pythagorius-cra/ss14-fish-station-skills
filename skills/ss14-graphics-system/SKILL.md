---
name: ss14-graphics-system
description: "Sprites, Appearance data, Fish bloom, and Fish vision overlays. Use when a prototype needs a sprite or a client-only overlay changes."
type: knowledge
lifecycle: active
---

# Graphics

Sprites are data on `Sprite` in YAML. `FishIpcModuleToolHand` points at `Objects/Specific/Robotics/borgmodule.rsi` state `generic`. Fish-only textures go under `Resources/Textures/_Fish/`. `FloorTransparent` uses `/Textures/_Fish/Tiles/transparent.png` and has `Resources/Textures/_Fish/Tiles/attributions.yml`. RSI changes are checked by `.github/workflows/validate-rsis.yml` and commented on by `sunrise-rsi-diff-comment.yml`.

Runtime appearance is not a second sprite component. `SharedGunSystem.SetCartridgeSpent` calls `Appearance.SetData(uid, AmmoVisuals.Spent, spent)` after it writes `CartridgeAmmoComponent.Spent`. Visualizers read that data on the client. Execution also calls `_appearanceSystem.SetData` because it does not go through `SetCartridgeSpent`.

## Fish client visuals that exist

Bloom:

- `Content.Client/_Fish/Graphics/Bloom/FishBloomOverlay.cs`
- `FishBloomOverlay.Batching.cs`, `FishBloomOverlay.Occlusion.cs`
- `FishBloomSystem.cs`
- `BloomOverlayTreeSystem.Disabled.cs` and `LightingOverlaySystem.Disabled.cs` disable the stock overlays when the Fish path replaces them.
- Tests: `FishBloomOptionsTest`, `FishBloomVisibilityTest` under `Content.IntegrationTests/Tests/_Fish/Graphics/`.

Vision:

- `FishThermalWorldOverlay.cs`, `FishThermalContactOverlay.cs`, `FishNightVisionOverlay.cs`, `FishNaturalNightVisionOverlay.cs`, `FishVisionLightOverlay.cs`
- `NightVisionSystem.Fish.cs`, `ThermalVisionSystem.Fish.cs`, `FishVisionSystem.cs`
- Tests: `FishVisionTest`, `FishThermalImplantTest`, `FishNaturalNightVisionTest`, `FishVisionEyeProtectionTest`.

Other client partials: `Content.Client/_Fish/ItemSwitch/ItemSwitchVisualsSystem.cs`, `Content.Client/_Fish/Silicons/Borgs/BorgSwitchableTypeSystem.Mk2Visuals.cs`, `Content.Client/_Fish/Weapons/Melee/MeleeWeaponSystem.Mk2Lunge.cs`, `Content.Client/_Fish/Clothing/VisorOverlay.cs`.

CRT is not a world shader. `fish.crt_theme_enabled` and `fish.crt_effects_enabled` are `CLIENTONLY | ARCHIVE` and apply to Fish UI such as the achievement window. The widgets are under `Content.Client/_Fish/UserInterface/Crt/`.

## Rules

- Client-only overlays stay in `Content.Client`. Do not reference `FishBloomOverlay` from `Content.Shared`.
- A state enum written with `Appearance.SetData` needs a client visualizer or the sprite never changes. Setting the data on the server is not enough.
- Integration tests can assert component data and CVars. They do not assert pixels. `FishBloomOptionsTest` is the pattern for a graphics option, not a screenshot test.
- New RSI files need an attribution yaml next to them when the folder already uses one, as `_Fish/Tiles/attributions.yml` does.

## Related skills

- `ss14-ui-hud` — BUI, XAML, EUI
- `ss14-surveillance` — SurveillanceCameraSystem vs nadzor eye
- `ss14-ipc-borg-modules` — FishIpcModuleHost maxModules:4 vs BorgModule
- `ss14-alerts` — mob alerts vs station alert levels

## Antipatterns

- Editing `LightingOverlaySystem` in place. Fish already has `LightingOverlaySystem.Disabled.cs`.
- Putting a world overlay in shared code so it "works on the server".
- Changing `AmmoVisuals.Spent` without the `SpentAmmoChangedEvent` that `SpentCasingSystem` listens to. The visual and the despawn are different subscribers.
