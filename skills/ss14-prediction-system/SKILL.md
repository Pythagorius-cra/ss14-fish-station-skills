---
name: ss14-prediction-system
description: "Client-side prediction, state application, and prediction safety rules in SS14. Critical for any system that runs on both sides."
type: knowledge
lifecycle: active
---

# Prediction System

## Key Checks

```csharp
if (!_timing.IsFirstTimePredicted) return;
if (_timing.ApplyingState) return;
if (IsClientSide(uid)) return;
```

## Rules from CI

- Ss14 Prediction Safety check runs on every PR.
- Never mutate server-only state from client without proper prediction.
- Use Dirty() only when needed.
- For DoAfters and interactions, respect prediction timing.

## Common Mistakes Fixed in PRs

- Running logic during ApplyingState.
- Missing FirstTimePredicted checks in Update or event handlers.
- Client-side only components not guarded.

## Best Practices

- Put shared logic in Content.Shared.
- Server authority for important state.
- Test with PoolSettings { Connected = true } and SyncTicks.
