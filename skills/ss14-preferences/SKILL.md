---
name: ss14-preferences
description: "HumanoidCharacterProfile and role loadout selection. Use when the character setup screen or a saved profile field changes."
type: knowledge
lifecycle: active
---

# Preferences

`Content.Shared/Preferences/HumanoidCharacterProfile.cs` is the profile. Sunrise adds `HumanoidCharacterProfile.Sunrise.cs`. `RoleLoadout` in `Content.Shared/Preferences/Loadouts/RoleLoadout.cs` is the selected loadout: `Role`, `SelectedLoadouts`, and optional `EntityName`. It is net-serializable data, not a component on the spawned mob.

Species availability in the editor is `SpeciesPrototype.RoundStart`. Random antag and ghost spawns also look at `ExcludeFromRandomSpecies` from `SpeciesPrototype.Fish.cs`. Those are different switches.

Job visibility is `setPreference` on the job and `editorHidden` on the department. Hidden jobs keep `startingGear`. See `ss14-loadouts-system`.

PR #656's test `FishCentcommMedicalDoctorPdaTest` checks a specific job item. A profile change that drops that PDA should update the test.

Database columns for the profile are not `fish_achievement_progress`. Achievements are a separate table. Do not add a profile field by altering that table.

## Related skills

- `ss14-loadouts-system` — roleLoadout; #683 IPC grants not merged
- `ss14-species` — SpeciesPrototype, IPC respirator
- `ss14-databases-migrations` — Sqlite/Postgres pair, fish_achievement_progress

## Antipatterns

- Writing `EntityName` from the client after the round starts and expecting the mob to rename. The profile is applied at spawn.
- Using `roundStart: false` to keep IPC out of ghost roles. That is `ExcludeFromRandomSpecies`.
- Storing the selected loadout only in a UI widget. `RoleLoadout` is the serialized selection.
