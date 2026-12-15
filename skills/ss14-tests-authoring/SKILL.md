---
name: ss14-tests-authoring
description: "Practical guide to writing stable unit and integration tests in SS14. Use when adding tests for new features or bugfixes."
type: workflow
lifecycle: active
---

# Writing Tests in SS14

## Decision Tree

- Pure logic, no network/tick → unit test
- Needs server state → server-only integration
- Needs client sync / UI / prediction → server+client integration

## Standard Integration Test Pattern

```csharp
[Test]
public async Task MyScenario_Works()
{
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
}
```

## Rules

- Mutations only inside `WaitPost`
- Assertions only inside `WaitAssertion`
- Always `CleanReturnAsync`
- One behavioral contract per test
- Name: `X_WhenY_ShouldZ`
- Use `Dirty = true` only when the test changes global/round state

## Real Examples

- `HandOfferTest` — virtual item and borg module cannot be offered, normal item can.
- `FishCuffBreakoutPushInterruptTest` — push cancels escape.
- Casing tests for different ammo types and despawn timing.

See PoolManager skill for advanced pool settings.
