---
name: ss14-yaml-prototypes
description: "Entity, tile, and graph YAML on Fish Station, including id prefix, suffix, and the difference between English entity names and localization keys. Use when adding a prototype under Resources/Prototypes/_Fish."
type: workflow
lifecycle: active
---

# YAML prototypes

The linter project is `Content.YAMLLinter/Content.YAMLLinter.csproj`. CI workflow `.github/workflows/yaml-linter.yml` builds it in Release and runs `dotnet bin/Content.YAMLLinter/Content.YAMLLinter.dll`. Locally, build that project, then `dotnet run --project Content.YAMLLinter/Content.YAMLLinter.csproj --no-build`.

Prototype files for this fork go in `Resources/Prototypes/_Fish/`. A new entity id starts with `Fish`. YAML sets `suffix: Fish`. The matching FTL sets `.suffix = Fish` on `ent-<Id>` in both `Resources/Locale/en-US` and `Resources/Locale/ru-RU`.

## Timeless rules

1. New entity ids under `_Fish` start with `Fish`; YAML has `suffix: Fish`; FTL has `ent-<Id>` with `.desc` / `.suffix = Fish` in **both** `en-US` and `ru-RU`.
2. YAML `name:` / `description:` are English fallbacks — not Fluent key ids (tiles may use loc ids; follow that folder's pattern).
3. Component field names must match `[DataField]` on the C# component; parent ids must exist.
4. Cap / whitelist / exclusion-group numbers in YAML must stay in sync with integration tests that lock them.
5. Do not claim open drafts `#681` / `#683` as merged prototype/loadout work.

## How to re-verify

| Topic | Path / search |
| --- | --- |
| Fish prototypes | `Resources/Prototypes/_Fish/` |
| Locale pairs | `Resources/Locale/en-US/`, `Resources/Locale/ru-RU/` — `ent-<Id>` |
| YAML linter | `Content.YAMLLinter/`; `.github/workflows/yaml-linter.yml` |
| IPC module example | `Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` + locale `_strings/_fish/ipc/` |
| Construction graphs | `type: constructionGraph` under `Resources/Prototypes/Recipes/Crafting/Graphs/` |
| Markers | `# Fish-edit` / `# Fish-start` / `# Fish-end` in shared/vanilla files only |
| Cap tests | `FishIpcModuleSystemTest.MaxModulesCapIsEnforced` pattern |

## Entity names are English fallbacks

`Resources/Prototypes/_Fish/Ipc/Modules/modules.yml` does not put a localization id in `name`. It puts the English words, and the FTL file overrides them:

```yaml
- type: entity
  parent: FishBaseIpcModule
  id: FishIpcModuleToolHand
  name: IPC omnitool hand module
  description: Draws 0.4 J/s. While on, places an omnitool in a free hand. Toggleable.
  suffix: Fish
  components:
  - type: Sprite
    sprite: Objects/Specific/Robotics/borgmodule.rsi
    state: generic
  - type: FishIpcModule
    passiveDrainPerSecond: 0.4
  - type: FishIpcModulePowerToggle
  - type: FishIpcToolHandModule
    toolPrototype: Omnitool
```

`Resources/Locale/en-US/_strings/_fish/ipc/modules.ftl`:

```ftl
ent-FishIpcModuleToolHand = IPC omnitool hand module
    .desc = While on, puts an omnitool in a free hand. Toggleable.
    .suffix = Fish
```

The key is `ent-` plus the prototype id. `.desc` maps to `description`. Do not invent `fish-ipc-module-name` as the entity `name` field. Player-facing popups and verbs use separate kebab-case keys, for example `fish-ipc-module-too-many` and `hand-offer-give-verb`.

Tile prototypes are different. `Resources/Prototypes/_Fish/Tiles/transparent.yml` sets `name: tiles-transparent-floor` and `id: FloorTransparent`. That id does not start with `Fish`. It is an existing tile, not the template for a new entity. The locale files are `Resources/Locale/en-US/_fish/tiles/tiles.ftl` and the `ru-RU` copy.

## Parents and components

`FishIpcModuleToolHand` parents `FishBaseIpcModule`. The host on the IPC body is in `Resources/Prototypes/_Fish/Ipc/ipc.yml`:

```yaml
- type: FishIpcModuleHost
  maxModules: 4
  moduleWhitelist:
    tags:
    - FishIpcModule
```

Changing `maxModules` without updating `MaxModulesCapIsEnforced` is how PR #694 failed review. The fifth module in that test is `FishIpcModuleNanoRepair`, which does not share the tool prototype or the `vision` exclusion group.

`FishIpcModuleComponent.ExclusionGroup` is data, not code. Vision modules in `modules.yml` set `exclusionGroup: vision` through the component field on `FishIpcModule`. Two modules with the same group fail `CanInsertModule`.

## Construction graphs

Graphs are `type: constructionGraph`, not entity prototypes. `Resources/Prototypes/Recipes/Crafting/Graphs/improvised/makeshifthandcuffs.yml`:

```yaml
- type: constructionGraph
  id: makeshifthandcuffs
  start: start
  graph:
    - node: start
      edges:
        - to: cuffscable
          steps:
            - material: Cable
              amount: 15
              doAfter: 5
    - node: cuffscable
      entity: Cablecuffs
```

`Cablecuffs` points back with `Construction.graph: makeshifthandcuffs` and `node: cuffscable`. The node name has to exist. `ConstructionGraphPrototype.AfterDeserialization` throws if a node name is null.

## Handcuff fields are data

`breakoutTime` on the `Handcuff` component overrides `HandcuffComponent.BreakoutTime`. The C# default is `60f` after PR #654. `Cablecuffs` and `Zipties` set `breakoutTime: 3` in `Resources/Prototypes/Entities/Objects/Misc/handcuffs.yml`. A test that spawns `Cablecuffs` and expects 60 seconds is wrong.

## Markers

A one-line fork edit in YAML is `# Fish-edit`. A block is `# Fish-start` and `# Fish-end`. `ipc.yml` uses both `# Fish-edit` and `# Fish-start` on the module section. Do not mark a brand-new file that lives entirely under `_Fish`. The marker is for a hunk inside a shared or vanilla file.

## Related skills

- `ss14-skill-evals` — scenarios to verify an agent picked the right skill
- `ss14-anti-hallucination` — known false claims agents must not invent
- `ss14-skill-router` — symptom → skill entry map
- `ss14-localization` — en-US + ru-RU, .suffix = Fish
- `ss14-construction` — constructionGraph, flatpacks
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-loadouts-system` — roleLoadout; #683 IPC grants not merged

## Checklist

- [ ] `id` is unique and, for a new entity, starts with `Fish`.
- [ ] `suffix: Fish` is on the prototype.
- [ ] `ent-<Id>` exists in `en-US` and `ru-RU` with `.desc` and `.suffix`.
- [ ] YAML `name` and `description` are the English fallback, matching the English FTL, unless the prototype type in this folder already uses a loc id (tiles do).
- [ ] Parent id exists. Abstract parents are `abstract: true` when they should not spawn.
- [ ] Component field names match the `[DataField]` on the C# component. `toolPrototype` matches `FishIpcToolHandModule`.
- [ ] YAML linter passes.
- [ ] An integration test that counts a cap or a prototype id is updated in the same change.
