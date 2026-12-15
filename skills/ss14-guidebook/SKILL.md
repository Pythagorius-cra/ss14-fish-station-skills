---
name: ss14-guidebook
description: "GuideEntry prototypes, GuidebookDataAttribute extraction, DocumentParsing, and Fish guidebook XML. Use when in-game guide pages or chem guide data change."
type: knowledge
lifecycle: active
---

# Guidebook

In-game help is `guideEntry` prototypes (`GuideEntry` / `GuideEntryPrototype`) pointing at XML under `ServerInfo/Guidebook`. Client `GuidebookSystem` opens the window; server `GuidebookDataSystem` gathers prototype fields marked `[GuidebookData]` for embedded data (e.g. chem). Fish entries live under `Resources/Prototypes/_Fish/Guidebook` + `/ServerInfo/Guidebook/_Fish/`.

## Timeless rules

1. New pages = `guideEntry` YAML + XML text path + locale `LocId` — not hardcoded UI strings in C#.
2. Nesting uses `children:` proto ids; `ruleEntry` / `priority` mark ruleset pages — re-read `GuideEntry` fields before inventing schema.
3. Prototype values shown in guides must use `[GuidebookData]` so `GuidebookDataSystem` can extract them — do not duplicate numbers in XML.
4. Chem/reaction JSON generators under `Content.Server/GuideGenerator` feed guide tooling — not a substitute for `guideEntry` pages.
5. Fish rules / species / PlanetWar / grid welding guides are `_Fish` prototypes — edit those trees, not vanilla `Resources/Prototypes/Guidebook` alone.
6. Prefer existing open helpers (`OpenHelp`) over ad-hoc window hacks.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Entry schema | `Content.Shared/Guidebook/GuideEntry.cs` |
| Data attr / cache | `GuidebookDataAttribute.cs`, `GuidebookData.cs`, `Events.cs` |
| Server gather | `Content.Server/Guidebook/GuidebookDataSystem.cs` |
| Client open / embed | `Content.Client/Guidebook/GuidebookSystem.cs`, `DocumentParsingManager.cs` |
| Controls | `Content.Client/Guidebook/Controls/` |
| Vanilla entries | `Resources/Prototypes/Guidebook/*.yml` |
| Fish entries | `Resources/Prototypes/_Fish/Guidebook/` |
| Fish XML | `rg Guidebook/_Fish Resources` or `ServerInfo/Guidebook/_Fish` |
| Chem JSON | `Content.Server/GuideGenerator/` |
| Cue | `rg type: guideEntry Resources/Prototypes` |

## Source of truth

| Path | Role |
| --- | --- |
| `GuideEntry.cs` | `Text`, `Name`, `Children`, `RuleEntry`, `Priority`, filters |
| `GuidebookDataSystem.cs` (server) | Extract `[GuidebookData]` → `UpdateGuidebookDataEvent` |
| `GuidebookSystem.cs` (client) | `OpenHelp`, embed tag, fake client activates for examples |
| `DocumentParsingManager.cs` | XML / richtext parsing |
| `GuideHelpComponent.cs` | Entity-linked help |
| `Resources/Prototypes/Guidebook/` | Vanilla tree |
| `Resources/Prototypes/_Fish/Guidebook/` | Fish rules, IPC, kitsune, PlanetWar, grid welding |
| `Content.Server/GuideGenerator/` | Chemistry / reaction JSON for guides |

## Public API (shape — re-read signatures)

```csharp
// Client GuidebookSystem
public void OpenHelp(List<ProtoId<GuideEntryPrototype>> guides)
public EntityUid GetGuidebookUser()
public const string GuideEmbedTag = "GuideEmbeded";

// GuideEntry (prototype fields)
// Text: ResPath; Name: LocId; Children: List<ProtoId<GuideEntryPrototype>>; RuleEntry; Priority
```

Mark extractable proto members with `[GuidebookData]`.

## Procedures

1. **New Fish page** — add YAML under `Resources/Prototypes/_Fish/Guidebook/`, XML under `ServerInfo/Guidebook/_Fish/`, FTL keys (`ss14-localization`).
2. **Child link** — parent `children:` lists child ids; ensure all ids exist.
3. **Ruleset** — set `ruleEntry: true` and priority as in `rulesFish.yml`.
4. **Live proto numbers** — annotate fields with `[GuidebookData]`; confirm server gather includes them.
5. **Embed entity** — use guide embed controls / `GuideEmbedTag`; do not invent a second embed protocol.

## MUST

1. Add guides as `guideEntry` + XML + locales.
2. Use `[GuidebookData]` for prototype values shown in guides.
3. Put Fish-specific pages under `_Fish` prototype/XML trees.

## MUST NOT

1. Hardcoding guide body text in C# systems.
2. Editing only en-US when ru-RU keys exist for the same guide name.
3. Inventing CI jobs for guidebook validation.

## Related skills

- `ss14-localization` — guide title / body FTL
- `ss14-yaml-prototypes` — `guideEntry` prototyping
- `ss14-chemistry` — chem guide / GuideGenerator overlap
- `ss14-ui-hud` — guidebook window chrome
- `ss14-species` — Fish species guide pages
- `ss14-skill-router` — symptom → skill map
- `ss14-anti-hallucination` — do not invent guidebook APIs

## Antipatterns

- Pointing `text:` at a missing XML path and assuming the client will stub it.
- Duplicating reagent numbers in XML instead of `[GuidebookData]` extraction.
