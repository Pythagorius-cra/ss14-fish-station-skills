---
name: ss14-performance-guardian
description: "Fish Performance Guardian admin tool: classifier, collector, and the admin window. Use when lag diagnostics or the admin tab changes."
type: knowledge
lifecycle: active
---

# Performance Guardian

Admin lag diagnostics tool for Fish Station — **not** a player HUD. Treat layout and CVar defaults as relocatable; keep the ownership and safety invariants.

## Timeless rules

1. **Admin-only.** Collector / net events must not be exposed to non-admins. Pattern elsewhere: `HTNSystem` gates debug subscriptions with `AdminFlags.Debug` — follow that idea for new `PgNetEvents`.
2. **Own systems.** Do not run collector work inside `AtmosphereSystem.Processing` or other hot sim loops; guardian systems tick on their own budget (`pg.diagnose_budget_ms` and friends).
3. **Separate CVar class.** Knobs are **`FishCCVars`** with prefix **`pg.`**, not `FishCVars` / `fish.pg_*`. Full flag table procedure: `ss14-cvars-system`.
4. **Pure classifier tests.** `PgLoadClassifier` unit tests stay data-in / label-out — no `PoolManager`, no UI text asserts.
5. **Launcher tab ≠ player HUD.** Wiring lives on the admin menu window.

## How to re-verify (paths + search)

| Piece | Where to look |
| --- | --- |
| Server systems | `Content.Server/_Fish/PerformanceGuardian/` — `PerformanceGuardianSystem`, `PgCollectorSystem`, `PgDiagnostics`, `PgIdleMonitor`, `PgAdminCommand` |
| Shared | `Content.Shared/_Fish/PerformanceGuardian/` — `PgLoadClassifier`, `PgData`, `PgNetEvents`, `FishCCVars*.cs` |
| Client UI | `Content.Client/_Fish/PerformanceGuardian/` — window, UIController, client system; launcher tab XAML |
| Admin menu host | `rg PerformanceGuardian Content.Client/Administration/UI/AdminMenuWindow.xaml` |
| Unit tests | `Content.Tests/Shared/_Fish/PerformanceGuardian/` |
| Docs (if still shipped) | `Resources/Docs/_Fish/PerformanceGuardian*.md` |
| Locale | `rg performance-guardian Resources/Locale -g '*.ftl'` |
| CVars | `rg 'CVarDef.Create\\(\"pg\\.' Content.Shared/_Fish/PerformanceGuardian/` |

Merged origin: PR `#321` (confirm with `gh pr view 321` if history matters). Do not invent extra workflow names for this feature.

## Mental model

```
Admin opens Performance Guardian tab
  → client requests samples / diagnosis (gated)
  → server PgCollector + classifier produce incidents
  → UI refreshes on pg.ui_refresh_seconds
```

Classifier logic is shared and testable without a full server pool. Collector and diagnostics stay server-side and budgeted.

## MUST

1. Keep CVars on `FishCCVars` / `pg.*`.
2. Gate new network events the same way other admin debug tools gate sessions.
3. Extend classifier coverage in the pure unit test project when changing classification rules.

## MUST NOT

1. Put guardian CVars in `Content.Shared/_Fish/CCVars/FishCVars.cs`.
2. Treat the launcher tab as player-facing HUD.
3. Assert UI strings inside `PgLoadClassifierTests`.
4. Invent method names for the collector — open the server files above.

## Related skills


- `ss14-cvars-system` — FishCVars + separate FishCCVars (pg.*)
- `ss14-admin` — admin flags, aghost CVars
- `ss14-verbs` — BUI, XAML, EUI
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-fish-tests-authoring` — WaitPost / WaitAssertion, Fish integration tests

## Decision procedure when changing guardian

1. Is this classification math? → shared `PgLoadClassifier` + pure unit test.
2. Is this sampling / diagnosis? → server system under `PerformanceGuardian/`, respect diagnose budget CVar.
3. Is this UI? → client window / launcher tab; do not embed player HUD assumptions.
4. New net event? → gate like other admin debug tools (`AdminFlags` pattern); open `PgNetEvents.cs` before inventing payloads.
5. New knob? → `FishCCVars` / `pg.*` only; re-grep Create calls after edit.

## Antipatterns

- Running `PgCollectorSystem` work inside atmosphere processing.
- Asserting UI text in classifier unit tests.
- Naming guardian CVars `fish.pg_*`.
- Shipping collector controls to non-admins.
- Hard-coding incident thresholds in prose without pointing at `FishCCVars.PerformanceGuardian.cs`.
