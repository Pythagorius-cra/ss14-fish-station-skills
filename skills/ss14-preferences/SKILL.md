---
name: ss14-preferences
description: "HumanoidCharacterProfile and role loadout selection. Use when the character setup screen or a saved profile field changes."
type: knowledge
lifecycle: active
---

# Preferences

Character profiles (`HumanoidCharacterProfile`) feed spawn and loadouts. Persistence is `ServerPreferencesManager` / DB migrations (`ss14-databases-migrations`). Species random excludes use Fish fields (`ss14-species`). Role gear selection is `ss14-loadouts-system`.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Preferences/Managers/IServerPreferencesManager.cs` | Manager interface |
| `Content.Server/Preferences/Managers/ServerPreferencesManager.cs` | Load/save profiles |
| `Content.Shared/Preferences/PlayerPreferences.cs` | Player prefs container |
| `Content.Shared/Preferences/HumanoidCharacterProfile.cs` | Character profile |
| `Content.Shared/Preferences/GameSettings.cs` | Settings payload |
| `Content.Shared/Preferences/MsgPreferencesAndSettings.cs` | Net message |
| `Content.Shared/Preferences/MsgUpdateCharacter.cs` | Update character |
| `Content.Shared/Preferences/MsgDeleteCharacter.cs` | Delete character |
| `Content.Shared/Preferences/MsgSelectCharacter.cs` | Select slot |
| `Content.Shared/Preferences/MsgUpdateConstructionFavorites.cs` | Construction favorites |
| `Content.Shared/Preferences/JobPriority.cs` | Job priority enum |
| `Content.Shared/Preferences/PreferenceUnavailableMode.cs` | Unavailable mode |
| `Content.Shared/Preferences/SpawnPriorityPreference.cs` | Spawn priority |
| `Content.Shared/Preferences/Loadouts/` | Loadout prototypes/effects |

## Public API

From `ServerPreferencesManager` / `IServerPreferencesManager` (selected):

```csharp
public void Init()
public async Task SetProfile(NetUserId userId, int slot, HumanoidCharacterProfile profile)
public async Task SetConstructionFavorites(NetUserId userId, List<ProtoId<ConstructionPrototype>> favorites)
public async Task LoadData(ICommonSession session, CancellationToken cancel)
public void FinishLoad(ICommonSession session)
public void OnClientDisconnected(ICommonSession session)
public bool HavePreferencesLoaded(ICommonSession session)
public bool TryGetCachedPreferences(NetUserId userId, /* out prefs */)
public PlayerPreferences GetPreferences(NetUserId userId)
public PlayerPreferences? GetPreferencesOrNull(NetUserId? userId)
public IEnumerable<KeyValuePair<NetUserId, HumanoidCharacterProfile>> GetSelectedProfilesForPlayers(/* ... */)
```

Net messages carry `ReadFromBuffer` / `WriteToBuffer` on the msg types — they are serialization, not gameplay mutation APIs.

## Fish-specific notes

`ExcludeFromRandomSpecies` and IPC species Fish fields live on species prototypes (`ss14-species`). Do **not** claim open PRs `#681` / `#683` as merged loadout or preference features — confirm on master before editing those paths. Construction favorites use `SetConstructionFavorites`, not a fictional prefs API.

## MUST

1. Treat `HumanoidCharacterProfile` as the source for appearance/jobs at spawn.
2. Keep preference DB changes paired Sqlite+Postgres (`ss14-databases-migrations`).
3. Gate reads with `HavePreferencesLoaded` / `TryGetCachedPreferences` before spawn.

## MUST NOT

1. Writing production profile rows from a client cheat path.
2. Ignoring `ExcludeFromRandomSpecies` for IPC.
3. Assuming loadout grants from open `#683` exist on master.

## Related skills

- `ss14-loadouts-system` — role loadout prototypes/effects
- `ss14-species` — species fields / random exclude
- `ss14-databases-migrations` — prefs tables
- `ss14-construction` — construction favorites list
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — open PR claims

## Antipatterns

- Hand-editing only one database provider.
- Calling `GetPreferences` before `FinishLoad`.
- Mixing sponsor Sunrise loadouts into vanilla prefs without reading `_Sunrise` systems.
