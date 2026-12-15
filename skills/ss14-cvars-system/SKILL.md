---
name: ss14-cvars-system
description: "CVars (configuration variables) in SS14. Use for tunable numbers, times, feature flags."
type: knowledge
lifecycle: active
---

# CVars System

## Usage

```csharp
[Dependency] private IConfigurationManager _cfg = default!;

var time = _cfg.GetCVar(CCVars.MyCVar);
```

## Best Practices

- Prefer CVars over hardcoded magic numbers for times, ranges, probabilities.
- Register in CVars.cs with proper type and default.
- Document in comments.

## From Real PRs

- fish.casing_despawn_seconds (default 60)
- BreakoutTime raised but overridable
- Many features use CVars for balance

## Rules

- Never hardcode values that admins might want to tune.
- Test with different CVar values.
