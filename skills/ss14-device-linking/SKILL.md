---
name: ss14-device-linking
description: "SharedDeviceLinkSystem ports and signals. Use when a button, door, or machine should link to another device."
type: knowledge
lifecycle: active
---

# Device linking

Device link connects source ports to sink ports via `SharedDeviceLinkSystem`. Signals are not atmos pipes and not power cables. Overload / invoke counters protect sinks from spam.

## Timeless rules

1. **Register ports with `EnsureSourcePorts` / `EnsureSinkPorts`** before linking or invoking.
2. **Invoke with `InvokePort`** (typed payload overload when needed) — do not invent a parallel signal bus.
3. **Signals ≠ atmos pipes ≠ power cables** (`ss14-atmos-system`, `ss14-power-apc`).
4. **Respect invoke counters** (`GetEffectiveInvokeCounter`) — do not spam sinks unboundedly.
5. **`GetSinkPortIds` takes `Entity<DeviceLinkSinkComponent>`** — the parameter is named `source` in upstream; that is the sink entity wrapper, not a copy-paste error to “fix” inventively.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Link / invoke API | `Content.Shared/DeviceLinking/SharedDeviceLinkSystem.cs` |
| Source / sink comps | `DeviceLinkSourceComponent`, `DeviceLinkSinkComponent` |
| Events | `Content.Shared/DeviceLinking/Events/` |
| Sunrise partial | `Content.Shared/_Sunrise/DeviceLinking/SharedDeviceLinkSystem.Sunrise.cs` |
| Example devices | `TwoWayLeverSystem`, door signal systems |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Shared/DeviceLinking/SharedDeviceLinkSystem.cs` | Link / invoke API |
| `DeviceLinkSourceComponent` / `DeviceLinkSinkComponent` | Ports + links |
| `Content.Shared/DeviceLinking/Events/` | `NewLinkEvent`, `SignalReceivedEvent`, … |
| `Systems/TwoWayLeverSystem.cs` / `SharedRandomGateSystem.cs` | Example devices |
| `Content.Shared/_Sunrise/DeviceLinking/SharedDeviceLinkSystem.Sunrise.cs` | Sunrise |

## Public API

```csharp
public void EnsureSourcePorts(EntityUid uid, params ProtoId<SourcePortPrototype>[] ports)
public void EnsureSinkPorts(EntityUid uid, params ProtoId<SinkPortPrototype>[] ports)
public ProtoId<SourcePortPrototype>[] GetSourcePortIds(Entity<DeviceLinkSourceComponent> source)
public List<SourcePortPrototype> GetSourcePorts(EntityUid sourceUid, DeviceLinkSourceComponent? sourceComponent = null)
public ProtoId<SinkPortPrototype>[] GetSinkPortIds(Entity<DeviceLinkSinkComponent> source)
public List<SinkPortPrototype> GetSinkPorts(EntityUid sinkUid, DeviceLinkSinkComponent? sinkComponent = null)
public string PortName<TPort>(string port) where TPort : DevicePortPrototype, IPrototype
public HashSet<(ProtoId<SourcePortPrototype> source, ProtoId<SinkPortPrototype> sink)> GetLinks(/* ... */)
public HashSet<EntityUid> GetLinkedSinks(Entity<DeviceLinkSourceComponent?> source, ProtoId<SourcePortPrototype> port)
public List<(string source, string sink)> GetDefaults(List<SourcePortPrototype> sources)
public void LinkDefaults(/* ... */)
public void SaveLinks(/* ... */)
public void RemoveAllFromSink(EntityUid sinkUid, DeviceLinkSinkComponent? sinkComponent = null)
public void RemoveSinkFromSource(/* ... */)
public bool ToggleLink(/* ... */)
public virtual void InvokePort(Entity<DeviceLinkSourceComponent?> ent, string port)
public virtual void InvokePort<T>(Entity<DeviceLinkSourceComponent?> ent, string port, ref T data) where T : ISignalNetworkPayload
public int GetEffectiveInvokeCounter(DeviceLinkSinkComponent sink)
```

## Fish-specific notes

Holopad/telephone sessions are not device-link ports (`ss14-holopad`). Doors may listen to signals but still use door APIs for open/bolt (`ss14-doors`). Prefer `PopupEntity` for link fail feedback.

## MUST

1. Ensure ports with `EnsureSourcePorts` / `EnsureSinkPorts` before linking.
2. Fire signals with `InvokePort` overloads.
3. Tear down with `RemoveSinkFromSource` / `RemoveAllFromSink` when devices despawn.

## MUST NOT

1. Mixing device-link with atmos pipe nets.
2. Spamming `InvokePort` without respecting overload counters.
3. Client-authoritative permanent links without server save/link APIs.

## Related skills

- `ss14-doors` — signalled doors
- `ss14-wires` — panels ≠ link ports
- `ss14-holopad` — ≠ device link
- `ss14-atmos-system` — pipes ≠ signals
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent port APIs

## Antipatterns

- Hardcoding EntityUid pairs instead of port prototypes.
- Leaving stale links after map merges without cleanup.
