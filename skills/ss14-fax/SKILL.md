---
name: ss14-fax
description: "FaxSystem send/receive/copy/print, device-network discovery, and Sunrise image/portable fax partials. Use when fax machines or fax printouts change."
type: knowledge
lifecycle: active
---

# Fax

`FaxSystem` owns machine UI, device-network ping/pong discovery, send, receive queue, and print. Content is paper (`ss14-paper`) carried as `FaxPrintout` payloads. Sunrise partials add image content and portable-fax placement — re-read those before changing print.

## Timeless rules

1. Send/receive through `Send` / `Receive` / `Copy` / `PrintFile` — not by spawning paper at the destination without the queue.
2. Discovery uses `Refresh` → `FaxPingPayload` / `FaxPongPayload` over device network; destinations live in `KnownFaxes`.
3. Power interrupts clear in-progress insert/print animation state — honor `PowerChangedEvent` handling.
4. Printed paper must go through `PaperSystem.SetContent` / `TryStamp` when applying `FaxPrintout` (see `SpawnPaperFromQueue`).
5. Prefer `PopupEntity` for name-long / name-exist / name-set / received (already in `FaxSystem`).
6. Sunrise: `FaxSystem.Sunrise.cs` — file/copy printout helpers, image apply, portable placement, ghost-admin notify.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Server fax | `Content.Server/Fax/FaxSystem.cs` — `Send`, `Receive`, `Copy`, `PrintFile`, `Refresh` |
| Sunrise partial | `Content.Server/_Sunrise/Fax/FaxSystem.Sunrise.cs` |
| Component | `Content.Shared/Fax/Components/FaxMachineComponent.cs` |
| Payloads | `Content.Shared/Fax/FaxPayloads.cs` |
| Shared UI msgs | `Content.Shared/Fax/SharedFax.cs` |
| Faxecute | `Content.Shared/Fax/Systems/FaxecuteSystem.cs` |
| Admin EUI | `Content.Server/Fax/AdminUI/AdminFaxEui.cs` |
| Client UI | `Content.Client/Fax/` |
| Cue | `rg public void Send\|Receive\|PrintFile Content.Server/Fax` |

## Source of truth

| Path | Role |
| --- | --- |
| `Content.Server/Fax/FaxSystem.cs` | Send / receive / copy / print / refresh |
| `FaxSystem.Sunrise.cs` | Image printouts, portable placement, ghost admin copies |
| `FaxMachineComponent.cs` | Name, known faxes, queues, timeouts, paper slot |
| `FaxPayloads.cs` | Ping / pong / print network payloads |
| `FaxVisuals.cs` | Appearance states |
| `FaxecuteSystem.cs` | Damage-on-faxecute side path |
| `AdminFaxEui.cs` | Admin send UI |

## Public API (shape — re-read signatures)

```csharp
public void SetDestination(EntityUid uid, string destAddress, FaxMachineComponent? component = null)
public void Refresh(EntityUid uid, FaxMachineComponent? component = null)
public void PrintFile(EntityUid uid, FaxMachineComponent component, FaxFileMessage args)
public void Copy(EntityUid uid, FaxMachineComponent? component, FaxCopyMessage args)
public void Send(EntityUid uid, FaxMachineComponent? component, FaxSendMessage args)
public void Receive(EntityUid uid, FaxPrintout printout, string? fromAddress = null, FaxMachineComponent? component = null)
```

Network: `FaxPingPayload`, `FaxPongPayload`, `FaxPrintPayload` via device network (`ss14-device-linking` / device net).

## Procedures

1. **Rename / emag** — follow interact-using + emag handlers; keep name uniqueness popups.
2. **Discover** — `Refresh` then wait for pongs to fill `KnownFaxes`.
3. **Send** — paper in slot + destination + `Send`; timeout via `SendTimeoutRemaining`.
4. **Receive** — `Receive` enqueues `FaxPrintout`; update loop prints via `SpawnPaperFromQueue`.
5. **Images / portable** — use Sunrise helpers; do not drop image fields from `FaxPrintout`.

## MUST

1. Mutate fax jobs through `Send` / `Receive` / `Copy` / `PrintFile`.
2. Apply printout content via paper APIs.
3. Prefer `PopupEntity` for fax player feedback.

## MUST NOT

1. Spawning destination paper without the receive/print queue.
2. Stripping Sunrise image fields when editing printout creation.
3. Client-authoritative fax send success.

## Related skills


- `ss14-paper` — content / stamps on printouts
- `ss14-device-linking` — device network addressing
- `ss14-power-apc` — `ApcPowerReceiver` on machines
- `ss14-verbs` — fax BUI
- `ss14-admin` — admin fax EUI
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent fax APIs

## Antipatterns

- Assuming copy clones the whole entity — comments in `Send`/`Copy` note payload limits; re-read before “fix entity” claims.
- Ignoring send timeout shared by copy and send.
