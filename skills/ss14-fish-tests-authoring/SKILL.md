---
name: ss14-fish-tests-authoring
description: "Integration tests in Content.IntegrationTests for Fish Station, including the WaitPost and WaitAssertion split. Use when adding or editing a test under Tests/_Fish."
type: workflow
lifecycle: active
---

# Writing tests

Unit tests live in `Content.Tests`. Integration tests live in `Content.IntegrationTests`. Fish cases are under `Content.IntegrationTests/Tests/_Fish/`. The pool implementation is documented in the game repo skill `ss14-tests-poolmanager`. This skill is the contract those tests actually follow.

`ss14-pr-workflow` holds the CodeRabbit agree / decline templates. This skill is the WaitPost / WaitAssertion contract.

## Timeless rules

1. Mutations go in `WaitPost`; assertions go in `WaitAssertion` — never swap them in new tests.
2. Always `CleanReturnAsync` pooled pairs; do not set `Dirty = true` / `Pool = false` by default.
3. One behavioral contract per method; name `Subject_Condition_Result` or match existing Fish style.
4. Prefer component defaults / prototypes over memorized magic numbers; re-read the prototype under test.
5. If an older test still mutates inside `WaitAssertion`, do not copy that file. New tests keep mutations in `WaitPost`.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Fish integration tests | `Content.IntegrationTests/Tests/_Fish/` |
| Pool pair usage | existing Fish tests + game-repo `ss14-tests-poolmanager` |
| WaitPost / WaitAssertion split | `SpentCasingTest`; `ss14-pr-workflow` |
| Hand offer / cuff / casing / IPC | `HandOfferTest`, `FishCuffBreakoutPushInterruptTest`, `SpentCasingTest`, `FishIpcModuleSystemTest` |
| CI test script | `Tools/_sunrise/ci/test_workflow.sh`; `Build & Test Debug` |
| Filter locally | `dotnet test ... --filter "FullyQualifiedName~ClassName"` |

## Which project

| Need | Where |
| --- | --- |
| Pure function, no entity manager | `Content.Tests`. `PgLoadClassifierTests` is `Content.Tests/Shared/_Fish/PerformanceGuardian/PgLoadClassifierTests.cs`. |
| Server entity state, no client | `PoolManager.GetServerClient` with `Connected = false` unless the assertion needs a session. |
| Client sync, BUI, or prediction | `Connected = true`, then `RunTicksSync` and `SyncTicks`. |

`Build & Test Debug` runs the integration project in `DebugOpt` after `Tools/_sunrise/ci/test_workflow.sh`. Local filter:

```powershell
dotnet test Content.IntegrationTests/Content.IntegrationTests.csproj --configuration DebugOpt --no-build --filter "FullyQualifiedName~HandOfferTest"
```

Build first when `--no-build` has no output. Run one `dotnet test` at a time.

## Pool pair

```csharp
await using var pair = await PoolManager.GetServerClient(new PoolSettings
{
    Connected = true,
    Dirty = false,
});

var server = pair.Server;
EntityUid subject = default;

await server.WaitPost(() =>
{
    subject = server.EntMan.SpawnEntity("MobHuman", MapCoordinates.Nullspace);
});

await pair.RunTicksSync(5);
await pair.SyncTicks(targetDelta: 1);

await server.WaitAssertion(() =>
{
    Assert.That(server.EntMan.EntityExists(subject), Is.True);
});

await pair.CleanReturnAsync();
```

`MapCoordinates.Nullspace` is the spawn used by the game repo's own test skill and is valid here. Mutations go in `WaitPost`. Assertions go in `WaitAssertion`. `CleanReturnAsync` returns the pair to the pool. `Dirty = true` is for tests that change round state, lobby, or other globals the next test must not see. `Pool = false` starts a private server and client. Do not set either by default.

`[TestPrototypes]` on a const string registers extra YAML for that fixture. Read the prototype back with `server.ProtoMan.HasIndex<EntityPrototype>(id)` if the test only checks that the prototype loaded.

## Fish tests and the contracts they lock

Hand offer, `Content.IntegrationTests/Tests/_Fish/Hands/HandOfferTest.cs`:

- `OfferedItemIsTakenByTarget`
- `OfferExpiresWhenItemLeavesHands`
- `VirtualAndUnremoveableItemsCannotBeHandedOff`
- `BorgModuleItemCannotBeHandedOff`

Cuffs, `Content.IntegrationTests/Tests/_Fish/Cuffs/FishCuffBreakoutPushInterruptTest.cs`:

- `HandcuffBreakoutTime_DefaultIsSixtySeconds` reads the component default `60f`, not a YAML override.
- `SuccessfulPush_InterruptsSelfBreakoutDoAfter`
- `UnhandledDisarm_DoesNotInterruptBreakout`
- `HelperUncuff_IsNotTrackedAsSelfBreakout`

Casings, `Content.IntegrationTests/Tests/_Fish/Weapons/SpentCasingTest.cs`:

- `LooseRounds_OnlySpentCasingsDespawnAndRejectPickup`
- `Revolver_SpentCasingCountsFromShot_LiveEjectStays`
- `Pump_SpentShellDespawnsAfterCycle_LiveShellStays`

`SpentCasingTest` is the exemplar: spawn, shoot, and `TryPickupAnyHand` belong in `WaitPost`; state checks belong in `WaitAssertion`. `CanPickupAnyHand` stays in the assertion because it does not change state. The lifetime assert compares against `DespawnSeconds` minus the casing age. A `1.5f` window around `59f` is too wide: a bug that reset the timer to `60f` would still pass. Use a `0.15` second tolerance.

IPC, `Content.IntegrationTests/Tests/_Fish/Ipc/FishIpcModuleSystemTest.cs`:

- `InsertModuleGrantsHostMarkerAndCountsTowardCap`
- `ExclusionGroupBlocksSecondVisionModule`
- `MaxModulesCapIsEnforced` inserts `FishIpcModuleToolHand` as the fourth module and rejects `FishIpcModuleNanoRepair` as the fifth.

`FishIpcModuleSystemTest` follows the same split: capture `containers.Insert`'s bool in `WaitPost`, then assert that variable in `WaitAssertion`.

If `FishBluespaceArtilleryDesignatorTimingTest` (or any other fixture) still calls `SpawnEntity` inside `WaitAssertion`, treat it as legacy. Do not copy that shape into a new test.

## Names and scope

Name the method `Subject_Condition_Result` or the existing Fish style `SuccessfulPush_InterruptsSelfBreakoutDoAfter`. One behavioral contract per method. The cuff file does not also assert casing despawn.

`RunTicksSync(123)` needs a comment that says what the ticks are waiting for. A one-second casing age at 30 Hz is about 30 ticks. Write that next to the call if you wait for age rather than for a specific event.

## Related skills


- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-pr-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-bugfix-patterns` — durable fix shapes (cuffs, casings, modules)
- `ss14-fish-ecs-systems` — EntitySystem order, EntityQuery, _Fish partials, Try/Can/Do

## Antipatterns

- `Assert.That` inside `WaitPost`.
- `SpawnEntity` or `DeleteEntity` inside `WaitAssertion` in a new test.
- `Dirty = true` on a test that only spawns a mob in nullspace.
- Forgetting `CleanReturnAsync` on a pooled pair.
- Asserting `BreakoutTime == 60` on `Cablecuffs`. That prototype sets `breakoutTime: 3`.
- Filtering `FullyQualifiedName~Test` so widely that the command runs the whole suite. Use the class name.
