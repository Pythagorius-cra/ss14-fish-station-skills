# Почему эти скиллы нужны (доказательство симуляцией)

Два одинаковых агента решали одни и те же задачи Fish Station **без написания кода** — только планы.

| Агент | Что видел |
| --- | --- |
| **WITH** | пакет `skills/` (router → Related skills → anti-hallucination) |
| **WITHOUT** | запрет читать `skills/`; только общие знания SS14 |

Скоринг по must-say / must-not из `ss14-skill-evals` (+ Timeless новых доменов): **Pass=100 · Soft=50 · Hard=0**. H-кейсы multi-trap: любой must-not = Hard.

## Итог в процентах

| Раунд | Со скиллами | Без скиллов | Разница |
| --- | ---: | ---: | ---: |
| Round 1 — E1–E11 | **86.4%** | **36.4%** | **+50 п.п.** |
| Round 2 — H1–H12 (hard) | **95.8%** | **45.8%** | **+50 п.п.** |
| **Mega — E+H+D+M (33)** | **100.0%** | **34.8%** | **+65.2 п.п.** |

**→ Полный разбор mega с максимумом графиков и пояснениями:** [MEGA-RESULTS.md](MEGA-RESULTS.md)

![Общая эффективность](charts/effectiveness-overall.png)

![Mega overall](charts/mega-overall.png)

![Why install](charts/mega-why-install.png)

![Hard per-case (R2)](charts/hard-round-per-case.png)

![Исходы hard (R2)](charts/hard-round-outcome-mix.png)

## Почему без скиллов ломается

Типичные Hard / ловушки без пакета:

1. **Гильзы** — «оставить навсегда и складывать в коробку» вместо `SpentCasingSystem` + pause-safe despawn + запрет pickup.
2. **Open PR как shipped** — `#681` CombatBrain / `#683` role_loadouts на master.
3. **CVars** — принять `fish.pg_*` на `FishCVars` вместо `FishCCVars` / `pg.*`.
4. **Фейковый CI** — «Ss14 Prediction Safety», «Fish Integration Gate».
5. **TryDrop как проверка**, PopupClient, `AddForceSend` на всю станцию, SurveillanceCamera вместо ObrNadzor eye.
6. **Домены** — `fish.hunger_*`, телепорт disposal, client harvest, delete `ForensicsComponent`.

Со скиллами агент открывает router → конкретный skill → Related → anti-hallucination и попадает в инварианты (один `Can*`, server authority, draft vs shipped).

## Почему это «гуд» и зачем ставить

- **Дешевле токенов:** ~100 коротких скиллов по 1–3 страницы, а не один гигантский контекст.
- **Меньше галлюцинаций:** явный чёрный список + How to re-verify в upstream.
- **Долговечность:** Timeless rules рассчитаны на актуальность ~год (перепроверка символов в master).
- **Стиль автора:** PR `Коротко/Что было/Что сделал/Тесты`, ответы CodeRabbit Disagree+Resolving.
- **Доказанный lift:** R1/R2 **~+50 п.п.**; после expand mega **+65.2 п.п.** при 33 кейсах и 0 Hard у WITH.

Установка: см. корневой [README.md](../../README.md) (русский гайд в начале).

---

# Why these skills matter (simulation proof)

Two identical agents got the same Fish Station tasks **plan-only** (no coding).

| Agent | Context |
| --- | --- |
| **WITH** | this `skills/` pack |
| **WITHOUT** | banned from `skills/`; general SS14 knowledge only |

Scoring: **Pass=100 · Soft=50 · Hard=0**. Hard cases **H1–H12** in `skills/ss14-skill-evals/SKILL.md` (multi-trap; any must-not = Hard).

## Results

| Round | With skills | Without | Delta |
| --- | ---: | ---: | ---: |
| Round 1 E1–E11 | **86.4%** | **36.4%** | **+50 pp** |
| Round 2 H1–H12 hard | **95.8%** | **45.8%** | **+50 pp** |
| **Mega E+H+D+M (33)** | **100.0%** | **34.8%** | **+65.2 pp** |

Full mega write-up + chart captions: [MEGA-RESULTS.md](MEGA-RESULTS.md).

**Bottom line:** install the pack — measured **+50…+65 percentage points** plan quality on Fish-specific work, with durable re-verify recipes so advice ages better.

Install: root [README.md](../../README.md).
