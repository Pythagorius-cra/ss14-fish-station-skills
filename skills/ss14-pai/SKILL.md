---
name: ss14-pai
description: "PAISystem and the Fish Syndicate pAI shop. Use when a personal AI or its programs change."
type: knowledge
lifecycle: active
---

# pAI

Personal AI devices are `PAISystem`. Fish Syndicate pAI medical/shop behavior is `SharedSyndicatePaiSystem` / `SyndicatePaiSystem` — check the entity prototype before editing vanilla PAI.

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/PAI/PAISystem.cs` | Vanilla PAI on/off |
| `Content.Shared/PAI/PAIComponent.cs` | PAI component |
| `Content.Shared/_Fish/PAI/SharedSyndicatePaiSystem.cs` | Syndicate medical API |
| `Content.Server/_Fish/PAI/SyndicatePaiSystem.cs` | Server syndicate PAI |
| `Content.Server/_Fish/PAI/SyndicatePaiSystem.AutoDispenser.cs` | Auto dispenser |
| `Content.Shared/_Fish/PAI/SyndicatePaiComponent.cs` | Syndicate state |
| `Content.Shared/_Fish/PAI/SyndicatePaiUi.cs` | BUI messages/state |
| `Content.Shared/_Fish/PAI/SyndicatePaiEvents.cs` | Events |
| `Content.Shared/_Fish/PAI/SyndicatePaiAutoHypoComponent.cs` | Auto hypo |
| `Content.Client/_Fish/PAI/SyndicatePaiBoundUserInterface.cs` | Client BUI |

## Public API

From `PAISystem`:

```csharp
public void PAITurningOff(EntityUid uid)
```

From `SharedSyndicatePaiSystem`:

```csharp
public bool TryInjectOwner(Entity<SyndicatePaiComponent> ent, EntityUid user, bool quiet = false)
public bool CanInjectOwner(/* ... */)
public bool TrySelectReagent(Entity<SyndicatePaiComponent> ent, EntityUid user, int index, bool autoReservoir = false, bool quiet = false)
public bool TrySetTransferAmount(Entity<SyndicatePaiComponent> ent, EntityUid user, FixedPoint2 amount, bool quiet = false)
public bool TryGetManualHypo(Entity<SyndicatePaiComponent> ent, out EntityUid? hypo)
public bool TryGetAutoHypo(Entity<SyndicatePaiComponent> ent, out EntityUid? hypo)
public bool TryGetHypo(Entity<SyndicatePaiComponent> ent, out EntityUid? hypo)
public bool TryGetAnalyzer(Entity<SyndicatePaiComponent> ent, out EntityUid? analyzer)
public bool TryGetOwnerTarget(Entity<SyndicatePaiComponent> ent, out EntityUid? target)
public bool IsHeldByOwner(Entity<SyndicatePaiComponent> ent, EntityUid owner)
public bool TryGetCarrier(EntityUid pai, out EntityUid? carrier)
public void TryImprintMaster(Entity<SyndicatePaiComponent> ent, EntityUid master, EntityUid user)
```

BUI key: `SyndicatePaiUiKey`. Messages include `SyndicatePaiInjectCarrierMessage`, `SyndicatePaiSelectReagentMessage`, `SyndicatePaiSetAutoEnabledMessage`.

## Fish-specific notes

Syndicate PAI unlocks medical inject / auto-dispenser UI fields (`MedicalUnlocked`, `AutoDispenserUnlocked`). Do not expose those unlocks on civilian PAI prototypes. Ghost-role takeover for empty PAIs still goes through `ss14-ghost-roles` / mind transfer (`ss14-mind`).

## MUST

1. Shut down vanilla PAI with `PAITurningOff` when wiping the device.
2. Use syndicate inject/select APIs for Fish medical PAI, not ad-hoc solution dumps.
3. Imprint / carrier checks via `TryImprintMaster` / `TryGetCarrier` / `IsHeldByOwner`.

## MUST NOT

1. Treating PAI as a ghost role grant without `GhostRoleSystem`.
2. Wiping mind without the PAI off path.
3. Copying syndicate reagent unlocks onto non-syndicate prototypes.

## Related skills

- `ss14-mind` — mind transfer / wipe
- `ss14-ghost-roles` — empty PAI roles
- `ss14-chemistry` — reagents in hypo reservoirs
- `ss14-medical` — analyzer / hypo behavior
- `ss14-ipc-borg-modules` — modules ≠ PAI programs
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent PAI APIs

## Antipatterns

- Leaving a player mind in a deleted PAI entity.
- Exposing syndicate PAI unlocks on civilian prototypes.
- Calling `TryInjectOwner` without `CanInjectOwner` / quiet popup discipline (`PopupEntity`, not obsolete `PopupClient`).
