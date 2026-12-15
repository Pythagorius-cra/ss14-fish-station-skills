---
name: ss14-netcode-system
description: "Networking, networking components, PVS, and message passing in SS14. Use when adding networked state or events."
type: knowledge
lifecycle: active
---

# Netcode System

## Basics

- Components marked [NetworkedComponent] or with AutoNetworkedField.
- Use NetEntity for networked references.
- RaiseNetworkEvent for client-server messages.
- PVS (Potential Visibility Set) for efficient entity streaming.

## Patterns

- Dirty(uid, comp) to mark for network update.
- Check _net.IsServer / _net.IsClient.
- For large features (ObrNadzor), use server-side authority + client prediction where safe.

## Related Skills

See ss14-netcode-system-core and ss14-pvs-system in original fork for deep details.
