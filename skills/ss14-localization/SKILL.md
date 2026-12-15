---
name: ss14-localization
description: "Fluent files for Fish Station: ent- keys, kebab-case popup keys, en-US and ru-RU, and the suffix attribute. Use when a prototype or popup string is added or renamed."
type: workflow
lifecycle: active
---

# Localization

Fish strings live under `Resources/Locale/en-US/` and `Resources/Locale/ru-RU/`. Entity prototypes use Fluent keys `ent-<PrototypeId>` with `.desc` / `.suffix`. YAML `name:` is the English fallback, not the Fluent key.

## Timeless rules

1. New entity keys: `ent-<Id>`, `.desc`, and `.suffix = Fish` in **both** `en-US` and `ru-RU` (unless documenting a known legacy exception).
2. Code `Loc.GetString` keys are kebab-case; argument names in FTL must match both cultures.
3. English FTL value should match the YAML English fallback for entities.
4. Match the existing folder layout of the feature (`_fish/...` vs `_strings/_fish/...`) — do not invent a third root.
5. Popup text that tells the player which button to press is marked `OOC:` when CodeRabbit / project rules require it — re-read `.coderabbit.yaml` Locale rules before arguing.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Locale trees | `Resources/Locale/en-US/`, `Resources/Locale/ru-RU/` |
| Fish entity examples | `rg '^ent-Fish' Resources/Locale -g '*.ftl'` |
| IPC module strings | `Resources/Locale/en-US/_strings/_fish/ipc/` (+ `ru-RU` pair) |
| Code keys | `rg Loc.GetString\(\"fish- Content.Shared Content.Server` |
| CodeRabbit Locale rules | `.coderabbit.yaml` — `Resources/Locale/**/*.ftl` |
| Fish suffix convention | `.agents/rules/` codebase prefix / suffix docs if present |
| Parity check | Same key present in en-US and ru-RU for files you touch |

## Source of truth

| Path | Role |
| --- | --- |
| `Resources/Locale/en-US/` | English Fluent tree |
| `Resources/Locale/ru-RU/` | Russian Fluent tree |
| `Resources/Prototypes/_Fish/` | YAML English fallbacks for entities |
| `.coderabbit.yaml` Locale rules | OOC button text / rejected header patterns |
| `ss14-yaml-prototypes` | `ent-<Id>` pairing, Fish suffix |

### Entity key shape

```ftl
ent-FishExample = Example name
    .desc = Description.
    .suffix = Fish
```

### Durable code-key discovery

Do not memorize a closed table of popup keys. When editing a feature, `rg Loc.GetString` in that system and confirm both locale files. Examples historically used by Fish hand-offer / casing / cuff / IPC / FTL / nadzor paths are findable that way — treat any list in chat as a snapshot, not law.

## Procedures

1. **New entity** — add YAML under `_Fish`, then `ent-<Id>` FTL in en-US **and** ru-RU with `.desc` / `.suffix = Fish`.
2. **New popup / verb** — kebab-case key; mirror arguments in both cultures; mark `OOC:` when the string tells the player which button to press.
3. **Rename** — update YAML fallback, both FTL files, and every `Loc.GetString` call site together.
4. **Folder layout** — copy an existing neighbor under `_fish/` or `_strings/_fish/`; do not invent a third root.
5. **Review** — refuse decorative `## Group Name` headers CodeRabbit rejects; refuse en-US-only keys.

## Checklist

- [ ] New entity has `ent-<Id>`, `.desc`, and `.suffix` in `en-US` and `ru-RU`.
- [ ] English FTL value matches the YAML fallback.
- [ ] Every `Loc.GetString` argument name exists in both cultures.
- [ ] No duplicate key in the files you touched.
- [ ] Button-instruction popups marked `OOC:` when required.
- [ ] Changelog `:cl:` line is not a copy of the FTL key.

## Related skills

- `ss14-yaml-prototypes` — YAML prototypes, Fish ids
- `ss14-pr-workflow` — CI / changelog
- `ss14-announcements-system` — announcement keys vs TTS
- `ss14-anti-hallucination` — YAML `name:` ≠ FTL key
- `ss14-skill-router` — symptom → skill map

## Antipatterns

- Adding decorative `## Group Name` headers CodeRabbit rejects.
- A key that exists only in `en-US`.
- Opening a PR only to strip a leading UTF-8 BOM.
- Putting a Fluent key id into YAML `name:` for a normal `_Fish` entity (tiles are the known exception).
- Shipping a `:cl:` changelog line that is just the FTL key with no player-facing English.
