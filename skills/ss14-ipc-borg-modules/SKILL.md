---
name: ss14-ipc-borg-modules
description: "IPC and Borg module system. Extra slots, tool modules, role-specific gear. From multiple PRs."
type: knowledge
lifecycle: active
---

# IPC / Borg Modules

## Key Changes from PRs

- Extra module slot (4 instead of 3) for IPCs.
- Multitool replaced by omnitool in tool module.
- Role-specific modules: EmpScreen, sealed Syndicate battery for combat roles.
- Borg module contents cannot be offered/taken via HandOffer (blocked in CanHandOff).

## Implementation Pattern

- Prototypes for modules and loadouts.
- Code checks for installed modules / module hands.
- Localization for new items.

## Testing

HandOfferTest covers borg module contents as non-transferable.
Always test role loadouts spawn correct modules.
