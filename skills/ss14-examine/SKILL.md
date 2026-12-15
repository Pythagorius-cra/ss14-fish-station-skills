---
name: ss14-examine
description: "ExamineSystemShared and Fish visor examine text. Use when hover-examine or a verb description changes."
type: knowledge
lifecycle: active
---

# Examine

`Content.Shared/Examine/ExamineSystemShared.cs` and `ExamineSystemShared.Group.cs` build examine text. Server and client are `Content.Server/Examine/ExamineSystem.cs` and `Content.Client/Examine/ExamineSystem.cs`. Messages are `ExamineSystemMessages.cs`.

Damage text is `Content.Shared/Damage/Systems/DamageExamineSystem.cs`. Mind text is `Content.Shared/Mind/MindExamineSystem.cs` and `SharedMindSystem.SetExamineInfo`. Artifact examine is `XATExamineSystem`.

Fish visor text is `Content.Shared/_Fish/Clothing/VisorExamineSystem.cs`. `FishIpcModuleWireInterface` says examining a panel reports whether it is open. That string is the module description in `modules.yml` and `ent-FishIpcModuleWireInterface`. The examine event still has to be raised by the module system. Changing only the FTL does not add a new examine line if the system never appends it.

Examine is not a popup. Popups use `PopupEntity`. Examine is the tooltip from the examine event.

## Related skills

- `ss14-interaction-system` — HandOfferSystem.CanHandOff
- `ss14-verbs` — AlternativeVerb / GetVerbsEvent
- `ss14-localization` — en-US + ru-RU, .suffix = Fish

## Antipatterns

- Putting a long guide in examine without `OOC:` if it tells the player which button to press. CodeRabbit requires `OOC:` on those FTL values.
- Duplicating the entity `description` as an examine event. The description is already shown. Append only the extra line.
- Server-only examine text that the client never receives. Use the shared examine event.
