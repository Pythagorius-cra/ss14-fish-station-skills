---
name: ss14-performance-guardian
description: "Fish Performance Guardian admin tool: classifier, collector, and the admin window. Use when lag diagnostics or the admin tab changes."
type: knowledge
lifecycle: active
---

# Performance Guardian

PR #321 added an admin lag tool. It is not a player HUD.

Server:

- `Content.Server/_Fish/PerformanceGuardian/PerformanceGuardianSystem.cs`
- `PgCollectorSystem.cs`
- `PgDiagnostics.cs`
- `PgIdleMonitor.cs`
- `PgAdminCommand.cs`

Shared:

- `Content.Shared/_Fish/PerformanceGuardian/PgLoadClassifier.cs`
- `PgData.cs`
- `PgNetEvents.cs`
- `FishCCVars.PerformanceGuardian.cs` and `FishCCVars.cs` in that folder

Client:

- `PerformanceGuardianUIController.cs`
- `PerformanceGuardianSystem.cs`
- `PerformanceGuardianWindow.xaml`
- `PerformanceGuardianLauncherTab.xaml` is added to `Content.Client/Administration/UI/AdminMenuWindow.xaml`

The unit test is `Content.Tests/Shared/_Fish/PerformanceGuardian/PgLoadClassifierTests.cs`. Classifier tests do not need `PoolManager`. Docs shipped with the PR: `Resources/Docs/_Fish/PerformanceGuardian.md` and `PerformanceGuardian-Architecture.md`.

Locale: `Resources/Locale/en-US/_fish/performance-guardian.ftl` and `ru-RU`.

The admin command class is `PgAdminCommand`. Do not expose the collector to non-admins. `HTNSystem` checks `AdminFlags.Debug` for its own debug subscription. Follow that pattern for any new network event in `PgNetEvents`.

## Related skills

- `ss14-cvars-system` — FishCVars including fish.casing_despawn_seconds
- `ss14-admin` — admin flags, aghost CVars
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Running `PgCollectorSystem` work inside `AtmosphereSystem.Processing`. The collector is its own system.
- Asserting UI text in `PgLoadClassifierTests`. That test is pure.
- Putting guardian CVars in `FishCVars.cs`. They already have a partial file.
