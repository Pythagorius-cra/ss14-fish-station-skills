---
name: ss14-criminal-records
description: "Sunrise criminal records, corporate law articles, and the Fish sentence-time unification from PR #625. Use when a security record, PDA law cartridge, or prison console changes."
type: knowledge
lifecycle: active
---

# Criminal records and corporate law

Records are Sunrise systems that Fish prototypes and locales specialize. PR **`#625`** (merged) unified sentence time so the PDA cartridge and the warden console cannot disagree.

## Source of truth

| Role | Path |
| --- | --- |
| Server records | `Content.Server/_Sunrise/CriminalRecords/Systems/SunriseCriminalRecordsSystem.cs` |
| Shared calculator | `Content.Shared/_Sunrise/CriminalRecords/Systems/SharedSunriseCriminalRecordsSystem.cs` |
| Case / breakdown types | `Content.Shared/_Sunrise/CriminalRecords/CriminalCase.cs` (`SentenceBreakdown`, `CalculatedSentence`) |
| Corporate law server | `Content.Server/_Sunrise/Laws/Systems/StationCorporateLawSystem.cs` |
| Law prototypes | `Content.Shared/_Sunrise/Laws/CorporateLawPrototype.cs`, `SharedStationCorporateLawSystem.cs` |
| PDA cartridge | `Content.Server/_Sunrise/CartridgeLoader/Cartridges/CorporateLawCartridgeSystem.cs` |
| Client editors | `Content.Client/_Sunrise/CriminalRecords/UI/` (case editor), `CorporateLawUiFragment.xaml.cs` |
| Fish articles | `Resources/Prototypes/_Fish/Laws/corplaw.yml` (Sunrise also has `Resources/Prototypes/_Sunrise/Laws/corplaw.yml` — edit the tree you mean) |
| Locales | `Resources/Locale/en-US/_strings/_fish/corplaw.ftl` + `ru-RU`; sunrise criminal-records FTL in both cultures |
| Prison doors | `Content.Server/_Sunrise/CriminalRecords/Systems/PrisonCellDoorSystem.cs` |

## Sentence calculation

Public entry: `SharedSunriseCriminalRecordsSystem.CalculateSentence(CriminalCase case, List<CriminalCase> allCases)`.

Internal flow fills `SentenceBreakdown` entries (base sum, caps, perma sum, modifiers as percent / flat minutes, warnings). Law fields that matter: `BaseSentence`, `SentenceMultiplier`, `SentenceModifierMinutes`, warning markers. UI must display `CalculatedSentence` / breakdown — not a second private formula in XAML.

Fish-edit comments on cartridge UI state pass `BaseSentence` through `LawEntry` so the PDA sees the same base as the console.

## MUST

1. One calculator for PDA and warden console.
2. New articles = prototype row + en-US + ru-RU.
3. Prison cell doors still use `AccessReaderSystem.IsAllowed` (`ss14-access`).

## MUST NOT

1. Reintroduce per-UI sentence math.
2. Put Fish article strings only in `_sunrise` locales when the key lives under `_fish/corplaw.ftl`.
3. Treat a criminal status flag as a door access replacement.

## Related skills

- `ss14-access` — AccessReaderSystem.IsAllowed
- `ss14-admin` — admin flags, aghost CVars
- `ss14-paper` — PaperSystem, nuke/traitor codes
- `ss14-localization` — en-US + ru-RU, .suffix = Fish
- `ss14-yaml-prototypes` — YAML prototypes, Fish ids, construction graphs
- `ss14-pythagorius-workflow` — PR body shape, Can* gates, CodeRabbit agree/decline templates
- `ss14-ui-hud` — BUI, XAML, EUI

## Antipatterns

- Computing the sentence in the XAML code-behind and again in `PrisonerManagementConsoleSystem`. #625 deleted that split.
- Changing `corplaw.yml` without the English and Russian FTL.
- Putting Fish article text in `_sunrise` locale files when `_fish/corplaw.ftl` is the Fish file. The PR touched both trees. Match the key you are editing, do not start a third file.
- Editing Sunrise `corplaw.yml` when the station runs Fish articles (or the reverse) without checking which prototype set is loaded.
