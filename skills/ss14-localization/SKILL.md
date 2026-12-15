---
name: ss14-localization
description: "Fluent files for Fish Station: ent- keys, kebab-case popup keys, en-US and ru-RU, and the suffix attribute. Use when a prototype or popup string is added or renamed."
type: workflow
lifecycle: active
---

# Localization

Fish strings live in two trees:

- `Resources/Locale/en-US/`
- `Resources/Locale/ru-RU/`

Entity prototypes use `ent-<PrototypeId>`. Attributes are `.desc` and `.suffix`. Both cultures need the same keys. CodeRabbit's `.coderabbit.yaml` rule for `Resources/Locale/**/*.ftl` requires `OOC:` on out-of-character hints, refuses duplicate keys in a touched file, and allows Russian comments in `ru-RU` files.

## Entity keys from the IPC modules

`Resources/Locale/en-US/_strings/_fish/ipc/modules.ftl`:

```ftl
ent-FishBaseIpcModule = IPC chassis module
    .desc = An upgrade board that slots into an open IPC chassis.
    .suffix = Fish

ent-FishIpcModuleToolHand = IPC omnitool hand module
    .desc = While on, puts an omnitool in a free hand. Toggleable.
    .suffix = Fish
```

The YAML `name` is the English fallback, not this key. The key is derived from the id. `.suffix = Fish` is required for new Fish entities by `.agents/rules/ss14-codebase-prefix-detection.md`.

PR #694 changed the tool-hand fallback and both cultures after CodeRabbit pointed at `modules.yml` still describing a multitool. The English and Russian files were updated together. A key that exists only in `en-US` is a failed parity check in review even though there is no workflow with that name.

## Code keys

`Loc.GetString` looks up kebab-case keys. Real keys from merged code:

| Key | Caller |
| --- | --- |
| `hand-offer-give-verb`, `hand-offer-take-verb`, `hand-offer-give-emote`, `hand-offer-take-emote` | `HandOfferSystem` |
| `fish-spent-casing-no-pickup` | `SpentCasingSystem.CancelPickup` |
| `fish-cuffable-breakout-interrupted` | `SharedCuffableSystem.OnCuffableDoAfter` |
| `fish-cuffable-breakout-interrupted-by-other` | `TryInterruptSelfBreakout` |
| `fish-ipc-module-too-many`, `fish-ipc-module-whitelist-deny`, `fish-ipc-module-duplicate`, `fish-ipc-module-exclusion` | `SharedFishIpcModuleSystem.CanInsertModule` |
| `alert-level-fish-nadzor-code-announcement` | `ObrNadzorSystem.ActivateOversightLevel` |
| `shuttle-console-in-ftl`, `shuttle-console-mass`, `shuttle-console-prevent` | `ShuttleSystem.CanFTL` |

Casing files added by #686 are `Resources/Locale/en-US/_fish/weapons/casings.ftl` and `Resources/Locale/ru-RU/_fish/weapons/casings.ftl`. Cuff files are `Resources/Locale/en-US/_strings/_fish/cuffs/cuffable.ftl` and the `ru-RU` pair. Both layouts exist. Match the folder of the feature you are editing instead of inventing a third root.

Arguments are named. `CanInsertModule` passes `("max", host.Comp.MaxModules)` into `fish-ipc-module-too-many`. `CanFTL` uses the loc id as the reason string returned to the console.

## Fluent details CodeRabbit enforces

- A value that starts on the next indented line and begins with a tag needs Fluent escaping. `key = [bold]text[/bold]` on the same line does not.
- Do not add decorative `## Group Name` headers.
- Comments follow the file culture.
- A leading UTF-8 BOM is ignored. Do not open a PR just to strip it.

## Related skills

- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs
- `ss14-pr-workflow` — master PRs, CI names, changelog, auto-draft label
- `ss14-announcements-system` — ObrNadzor sound vs TTS-off radio text

## Checklist

- [ ] New entity has `ent-<Id>`, `.desc`, and `.suffix` in `en-US` and `ru-RU`.
- [ ] English FTL value matches the YAML fallback.
- [ ] Every `Loc.GetString` argument name exists in both cultures.
- [ ] No duplicate key in the files you touched.
- [ ] Popup text that tells the player which button to press is marked `OOC:`.
- [ ] The changelog `:cl:` line is not a copy of the FTL key.
