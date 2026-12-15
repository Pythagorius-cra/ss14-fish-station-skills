---
name: ss14-criminal-records
description: "Sunrise criminal records, corporate law articles, and the Fish sentence-time unification from PR #625. Use when a security record, PDA law cartridge, or prison console changes."
type: knowledge
lifecycle: active
---

# Criminal records and corporate law

Records are Sunrise systems that Fish prototypes and locales specialize:

- `Content.Server/_Sunrise/CriminalRecords/Systems/SunriseCriminalRecordsSystem.cs`
- `Content.Shared/_Sunrise/CriminalRecords/Systems/SharedSunriseCriminalRecordsSystem.cs`
- `Content.Server/_Sunrise/Laws/Systems/StationCorporateLawSystem.cs`
- `Content.Shared/_Sunrise/Laws/CorporateLawPrototype.cs`
- `Content.Shared/_Sunrise/Laws/Systems/SharedStationCorporateLawSystem.cs`
- Cartridge: `Content.Server/_Sunrise/CartridgeLoader/Cartridges/CorporateLawCartridgeSystem.cs`
- Client editors: `Content.Client/_Sunrise/CriminalRecords/UI/`

PR #625 made one sentence calculation for the PDA and the warden console. The shared calculator is `SharedSunriseCriminalRecordsSystem`. The Fish article list is `Resources/Prototypes/_Fish/Laws/corplaw.yml`. Locales are `Resources/Locale/en-US/_strings/_fish/corplaw.ftl` and `ru-RU`, plus `_strings/_sunrise/criminal-records.ftl` in both cultures.

`CorporateLawPrototype` and `CorporateLawsetPrototype` hold the article data. A new article is a prototype plus both FTL files. Do not hardcode months in the client window. `SunriseCriminalRecordsCaseEditor.xaml.cs` and `CorporateLawUiFragment.xaml.cs` were updated in that PR to read the shared result.

Prison doors are `Content.Server/_Sunrise/CriminalRecords/Systems/PrisonCellDoorSystem.cs`. Access still goes through `AccessReaderSystem.IsAllowed`. A record flag does not replace the access reader.

## Related skills

- `ss14-access` — AccessReaderSystem.IsAllowed
- `ss14-admin` — admin flags, aghost CVars
- `ss14-paper` — PaperSystem, nuke/traitor codes

## Antipatterns

- Computing the sentence in the XAML code-behind and again in `PrisonerManagementConsoleSystem`. #625 deleted that split.
- Changing `corplaw.yml` without the English and Russian FTL.
- Putting Fish article text in `_sunrise` locale files when `_fish/corplaw.ftl` is the Fish file. The PR touched both trees. Match the key you are editing, do not start a third file.
