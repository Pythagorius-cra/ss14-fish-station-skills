---
name: ss14-preferences
description: "HumanoidCharacterProfile and role loadout selection. Use when the character setup screen or a saved profile field changes."
type: knowledge
lifecycle: active
---

# Preferences

Character profiles (`HumanoidCharacterProfile`) feed spawn and loadouts. Persistence is `ServerPreferencesManager` / DB migrations (`ss14-databases-migrations`). Species random excludes use Fish fields (`ss14-species`). Role gear selection is `ss14-loadouts-system`.

## Timeless rules

1. Treat `HumanoidCharacterProfile` as the source for appearance/jobs at spawn.
2. Keep preference DB changes paired Sqlite+Postgres.
3. Gate reads with `HavePreferencesLoaded` / `TryGetCachedPreferences` before spawn.
4. Open `#681` / `#683` are not merged preference/loadout features — confirm on master.
5. Construction favorites use `SetConstructionFavorites`, not a fictional prefs API.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Manager interface | `Content.Server/Preferences/Managers/IServerPreferencesManager.cs` |
| Implementation | `ServerPreferencesManager.cs` |
| Profile / prefs types | `Content.Shared/Preferences/HumanoidCharacterProfile.cs`, `PlayerPreferences.cs`, `GameSettings.cs` |
| Net messages | `MsgPreferencesAndSettings`, `MsgUpdateCharacter`, `MsgDeleteCharacter`, `MsgSelectCharacter`, `MsgUpdateConstructionFavorites` |
| Enums | `JobPriority`, `PreferenceUnavailableMode`, `SpawnPriorityPreference` |
| Loadouts | `Content.Shared/Preferences/Loadouts/` — `ss14-loadouts-system` |
| Species exclude | `ExcludeFromRandomSpecies` — `ss14-species` |
| DB | `ss14-databases-migrations` |

## Public API (shape — re-read signatures)

```csharp
void Init()
Task LoadData(ICommonSession session, CancellationToken cancel)
void FinishLoad(ICommonSession session)
void OnClientDisconnected(ICommonSession session)
bool TryGetCachedPreferences(NetUserId userId, out PlayerPreferences? playerPreferences)
PlayerPreferences GetPreferences(NetUserId userId)
PlayerPreferences? GetPreferencesOrNull(NetUserId? userId)
bool HavePreferencesLoaded(ICommonSession session)
Task SetProfile(NetUserId userId, int slot, HumanoidCharacterProfile profile)
Task SetConstructionFavorites(NetUserId userId, List<ProtoId<ConstructionPrototype>> favorites)
```

## MUST

1. Profile-driven spawn appearance/jobs.
2. Paired DB migrations.
3. Loaded-prefs gates before spawn.

## MUST NOT

1. Writing production profile rows from a client cheat path.
2. Ignoring `ExcludeFromRandomSpecies` for IPC.
3. Assuming `#683` role_loadouts exist on master.

## Related skills

- `ss14-loadouts-system` — role loadout prototypes/effects
- `ss14-species` — species fields / random exclude
- `ss14-databases-migrations` — prefs tables
- `ss14-construction` — construction favorites list
- `ss14-fish-ipc-role-modules` — OPEN `#683` draft
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims

## Antipatterns

- Calling `GetPreferences` before `FinishLoad`.
- Hand-editing only one database provider.
