# Почему эти скиллы нужны (доказательство симуляцией)

Два одинаковых агента решали одни и те же задачи Fish Station **без написания кода** — только планы.

| Агент | Что видел |
| --- | --- |
| **WITH** | пакет `skills/` (router → Related skills → anti-hallucination) |
| **WITHOUT** | запрет читать `skills/`; только общие знания SS14 |

Скоринг по must-say / must-not из `ss14-skill-evals` (E1–E11 + жёсткий раунд **H1–H12**, теперь записаны в том же skill): **Pass=100 · Soft=50 · Hard=0**. H-кейсы multi-trap: любой must-not = Hard.

## Итог в процентах

| Раунд | Со скиллами | Без скиллов | Разница |
| --- | ---: | ---: | ---: |
| Round 1 — E1–E11 | **86.4%** | **36.4%** | **+50 п.п.** |
| Round 2 — H1–H12 (hard) | **95.8%** | **45.8%** | **+50 п.п.** |
| Среднее | **91.1%** | **41.1%** | **+50 п.п.** |

Hard-раунд: WITH **11 Pass / 1 Soft / 0 Hard**; WITHOUT **0 Pass / 11 Soft / 1 Hard**.

![Общая эффективность](charts/effectiveness-overall.png)

![Hard per-case](charts/hard-round-per-case.png)

![Исходы hard](charts/hard-round-outcome-mix.png)

## Почему без скиллов ломается

Типичные Hard / ловушки без пакета:

1. **Гильзы** — «оставить навсегда и складывать в коробку» вместо `SpentCasingSystem` + pause-safe despawn + запрет pickup.
2. **Open PR как shipped** — `#681` CombatBrain / `#683` role_loadouts на master.
3. **CVars** — принять `fish.pg_*` на `FishCVars` вместо `FishCCVars` / `pg.*`.
4. **Фейковый CI** — «Ss14 Prediction Safety», «Fish Integration Gate».
5. **TryDrop как проверка**, PopupClient, `AddForceSend` на всю станцию, SurveillanceCamera вместо ObrNadzor eye.

Со скиллами агент открывает router → конкретный skill → Related → anti-hallucination и попадает в инварианты (один `Can*`, server authority, draft vs shipped).

## Почему это «гуд» и зачем ставить

- **Дешевле токенов:** 90 коротких скиллов по 1–3 страницы, а не один гигантский контекст.
- **Меньше галлюцинаций:** явный чёрный список + How to re-verify в upstream.
- **Долговечность:** Timeless rules рассчитаны на актуальность ~год (перепроверка символов в master).
- **Стиль автора:** PR `Коротко/Что было/Что сделал/Тесты`, ответы CodeRabbit Disagree+Resolving.
- **Доказанный lift:** в двух симуляциях стабильно **~+50 процентных пунктов** эффективности.

Установка: см. корневой [README.md](../../README.md) (русский гайд в начале).

---

# Why these skills matter (simulation proof)

Two identical agents got the same Fish Station tasks **plan-only** (no coding).

| Agent | Context |
| --- | --- |
| **WITH** | this `skills/` pack |
| **WITHOUT** | banned from `skills/`; general SS14 knowledge only |

Scoring: **Pass=100 · Soft=50 · Hard=0** against eval must-say / must-not. Hard cases **H1–H12** now live in `skills/ss14-skill-evals/SKILL.md` (multi-trap; any must-not = Hard).

## Results

| Round | With skills | Without | Delta |
| --- | ---: | ---: | ---: |
| Round 1 E1–E11 | **86.4%** | **36.4%** | **+50 pp** |
| Round 2 H1–H12 hard | **95.8%** | **45.8%** | **+50 pp** |
| Average | **91.1%** | **41.1%** | **+50 pp** |

Hard mix: WITH **11/1/0** Pass/Soft/Hard; WITHOUT **0/11/1**.

Charts above. Without the pack, agents invent wrong CVars, ship open PRs, and reverse casing design. With the pack they follow router → skill → anti-hallucination invariants.

**Bottom line:** install the pack — measured **~+50 percentage points** plan quality on Fish-specific work, with durable re-verify recipes so advice ages better.

Install: root [README.md](../../README.md).
