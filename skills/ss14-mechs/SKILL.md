---
name: ss14-mechs
description: "MechSystem plus Fish and Sunrise partials for entry, brain camera, and mass scanner. Use when a mech pilot, module, or scanner changes."
type: knowledge
lifecycle: active
---

# Mechs

`Content.Server/Mech/Systems/MechSystem.cs` is the base. Sunrise adds `Content.Server/_Sunrise/Mech/Systems/MechSystem.Sunrise.cs` and `SunriseMechSystem.cs`. Fish adds `Content.Server/_Fish/Mech/MechSystem.Fish.cs`.

Tests under `Content.IntegrationTests/Tests/_Fish/Mech/`:

- `MechEntryTest`
- `MechBrainTest`
- `MechBrainCameraTest`
- `MechMassScannerTest`

Pilot entry is not `HandOfferSystem`. A mech brain is not `MindComponent` by itself. `MechBrainTest` and `MechBrainCameraTest` are the checks for moving the pilot mind into the brain and for the camera. Use those instead of `GhostRoleSystem.Takeover`.

PR #319 (combat shuttles and a mech layer) was closed without merge. Do not document a combat-shuttle mech map as master. The tests above are what landed.

Borg chassis code is `ss14-ipc-borg-modules`. A mech is not a `BorgChassisComponent`.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-power-apc` — ApcSystem, ObrNadzor blackout set
- `ss14-weapons-guns` — SetCartridgeSpent, eject, execution raise

## Antipatterns

- Offering the mech pilot's virtual item with Alt-click. `CanHandOff` already rejects `VirtualItemComponent`. Do not special-case mechs there unless a test shows a non-virtual item escaping.
- Writing camera logic into `PvsOverrideSystem`. The brain camera test is the content behavior. PVS follows the eye.
- Editing `MechSystem.cs` for a Fish scanner. Use `MechSystem.Fish.cs`.
