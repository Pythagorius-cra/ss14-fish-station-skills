---
name: ss14-criminal-records
description: "Sunrise criminal records, corporate law articles, and the Fish sentence-time unification from PR #625. Use when a security record, PDA law cartridge, or prison console changes."
type: knowledge
lifecycle: active
---

# Criminal records and corporate law

Records are Sunrise systems that Fish prototypes and locales specialize. PR **`#625`** (merged) unified sentence time so the PDA cartridge and the warden console cannot disagree.

## Mental model

```
CorporateLawPrototype articles (+ circumstances)
  → CriminalCase laws/circumstances lists
  → SharedSunriseCriminalRecordsSystem.CalculateSentence
  → writes CriminalCase.CalculatedSentence (minutes) + SentenceBreakdown
  → PDA cartridge UI and PrisonerManagementConsole both read that result
```

There is **no** separate `CalculatedSentence` type — it is an `int` field on `CriminalCase`. Breakdown lines are `List<SentenceBreakdownEntry>`.

## Timeless rules

1. One sentence calculator for every UI that shows prison time — PDA and console must read the same field.
2. Articles/circumstances live in prototypes; do not hardcode minutes in UI code.
3. Prefer `PopupEntity` for record/UI fails (obsolete `PopupClient` / `PopupPredicted`).
4. `#625` is an exemplar of unification, not a license to invent a second calculator.

## How to re-verify

| Piece | Path / search |
| --- | --- |
| Shared calculator | `Content.Shared/_Sunrise/CriminalRecords/Systems/SharedSunriseCriminalRecordsSystem.cs` — `CalculateSentence` |
| Case fields | `Content.Shared/_Sunrise/CriminalRecords/CriminalCase.cs` — `CalculatedSentence` |
| Server records | `Content.Server/_Sunrise/CriminalRecords/Systems/SunriseCriminalRecordsSystem.cs` |
| Cue | `rg CalculateSentence Content.Shared/_Sunrise/CriminalRecords` |

## Source of truth

| Role | Path |
| --- | --- |
| Server records | `Content.Server/_Sunrise/CriminalRecords/Systems/SunriseCriminalRecordsSystem.cs` |
| Shared calculator | `Content.Shared/_Sunrise/CriminalRecords/Systems/SharedSunriseCriminalRecordsSystem.cs` |
| Case types | `Content.Shared/_Sunrise/CriminalRecords/CriminalCase.cs` (`CriminalCase`, `SentenceBreakdownEntry`, status enum) |
| Prison console | `PrisonerManagementConsoleSystem.cs`, timers/lockers/doors under same Systems folder |
| Corporate law server | `Content.Server/_Sunrise/Laws/Systems/StationCorporateLawSystem.cs` |
| Law prototypes | `Content.Shared/_Sunrise/Laws/CorporateLawPrototype.cs`, `SharedStationCorporateLawSystem.cs` |
| PDA cartridge | `Content.Server/_Sunrise/CartridgeLoader/Cartridges/CorporateLawCartridgeSystem.cs` |
| UI state | `Content.Shared/_Sunrise/CartridgeLoader/Cartridges/CorporateLawUiState.cs` (`LawEntry` carries Fish `BaseSentence`) |
| Client editors | `Content.Client/_Sunrise/CriminalRecords/UI/` (case editor/list), `CorporateLawUiFragment.xaml.cs` |
| Fish articles | `Resources/Prototypes/_Fish/Laws/corplaw.yml` (Sunrise also has `Resources/Prototypes/_Sunrise/Laws/corplaw.yml` — edit the tree you mean) |
| Locales | `Resources/Locale/en-US/_strings/_fish/corplaw.ftl` + `ru-RU`; sunrise criminal-records FTL in both cultures |

Re-find calculator by grepping `CalculateSentence(` under `_Sunrise/CriminalRecords`.

## Sentence calculation

Public entry:

```csharp
public int CalculateSentence(CriminalCase @case, List<CriminalCase> allCases)
```

Internal flow fills `SentenceBreakdown` (base sum, caps, perma sum, percent / flat-minute modifiers, warnings, Fish recidivism). Law fields that matter on `CorporateLawPrototype`: `BaseSentence`, `SentenceMultiplier`, `SentenceModifierMinutes`, warning markers.

After calculate, callers assign `@case.CalculatedSentence = CalculateSentence(...)`. Prison console may add an escape penalty on top — read `PrisonerManagementConsoleSystem` before assuming the raw calculator value is what the cell timer uses.

Fish-edit on cartridge UI state passes `BaseSentence` through `LawEntry` so the PDA shows the same base minutes as the console list.

## Procedures

1. **New article** — add prototype row in the correct `corplaw.yml` tree + en-US + ru-RU keys.
2. **Sentence UI** — display `CalculatedSentence` and/or `SentenceBreakdown`; never reimplement the formula in XAML.
3. **Prison doors** — still `AccessReaderSystem.IsAllowed` (`ss14-access`); criminal status is not a door key.
4. **Recalculation** — after editing laws/circumstances on a case, call `CalculateSentence` and store on the case (follow existing server call sites).

## MUST

1. One calculator for PDA and warden console.
2. New articles = prototype row + en-US + ru-RU.
3. Prison cell doors still use access readers.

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

- Computing the sentence in XAML and again in `PrisonerManagementConsoleSystem` (#625 deleted that split).
- Changing `corplaw.yml` without English and Russian FTL.
- Editing Sunrise `corplaw.yml` when the station loads Fish articles (or the reverse) without checking which set is active.
