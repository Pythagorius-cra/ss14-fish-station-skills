# Иллюстративное plan-only сравнение

Это иллюстративное исследование **планов**, не доказательство, что пакет поднимает качество на N п.п. **Сначала оговорки** — короткий список ниже и полный разбор в [MEGA-RESULTS.md](MEGA-RESULTS.md).

Два агента решали одни и те же задачи Fish Station без патчей, сборок и игровых тестов — только планы. Баллы ставили авторы пакета по своим evals.

## Оговорки методологии / Methodology caveats

**Не proof реальной разработки.** Plan-only, без патчей/сборки/CI. Кейсы пересекаются с ловушками `ss14-skill-evals` / `ss14-anti-hallucination` (риск teaching-to-the-test). Цифры (+N pp) — авторский/рубрикаторный скоринг планов, не успех мержей.


- **Только планы.** Патчей, сборок и игровых тестов не было.
- **Скоринг авторов пакета** по evals пакета, не слепая третья сторона.
- **База WITHOUT:** нет `skills/` и нет checkout Fish Station. Это не «агент в игровом репозитории без этого пакета».
- **Кейсы — ловушки** под известные строки anti-hallucination. Кейсов, где скилл неверен или вреден, нет.
- **Сдвиг баллов между раундами** может отражать правки пакета и перескоринг, а не только улучшение агента.
- **Графики** визуализируют `scores-*.json` и не являются отдельным измерением.

| Агент | Что видел |
| --- | --- |
| **WITH** | пакет `skills/` (router → Related skills → anti-hallucination) |
| **WITHOUT** | нет `skills/` и нет checkout Fish Station; только общие знания SS14 |

Скоринг по must-say / must-not из `ss14-skill-evals` (+ Timeless новых доменов): **Pass=100 · Soft=50 · Hard=0**. H-кейсы multi-trap: любой must-not = Hard.

## Зафиксированные баллы

Авторский скоринг тех же промптов. Дельта в таблице — разница этих баллов, не измеренный прирост качества.

| Раунд | Со скиллами | Без скиллов | Разница |
| --- | ---: | ---: | ---: |
| Round 1 — E1–E11 | **86.4%** | **36.4%** | **+50 п.п.** |
| Round 2 — H1–H12 (hard) | **95.8%** | **45.8%** | **+50 п.п.** |
| Mega — E+H+D+M (33), author foil | **100.0%** | **34.8%** | **+65.2 п.п.** |
| Round 3 honest — repo WITHOUT | **100.0%** | **57.6%** | **+42.4 п.п.** |
| **Round 4 real — evidence (51)** | **100.0%** | **65.7%** | **+34.3 п.п.** |

**Претензия «+65 п.п.» не подтверждается** (R3 +42.4, R4 +34.3). Mega +65.2 — foil без checkout. Round 4: обязательные цитаты из fish-station.

![Round-4 overall](charts/round4-overall.png)

![Round-4 claim](charts/round4-claim-check.png)

**→ Round-4 протокол:** [ROUND4-REAL-PROTOCOL.md](ROUND4-REAL-PROTOCOL.md).

**→ Реальный D5, оба агента правили код:** [docs/real-ab/COMPARISON.md](../real-ab/COMPARISON.md). Это одна задача с патчами и тестами, не новый процент.

**→ Честный протокол и сырые ответы:** [HONEST-PROTOCOL.md](HONEST-PROTOCOL.md).  
**→ Полный разбор (Round 3 сверху, mega foil ниже):** [MEGA-RESULTS.md](MEGA-RESULTS.md).

![Round-3 overall](charts/round3-overall.png)

![Round-3 claim](charts/round3-claim-check.png)

![Общая эффективность](charts/effectiveness-overall.png)

![Mega overall](charts/mega-overall.png)

![Why install](charts/mega-why-install.png)

![Hard per-case (R2)](charts/hard-round-per-case.png)

![Исходы hard (R2)](charts/hard-round-outcome-mix.png)

Графики выше — картинки тех же JSON, не дополнительный замер.

## Где план WITHOUT расходится с anti-hallucination

Типичные Hard / ловушки в планах без пакета (содержание чеклиста, не прогон игры):

1. **Гильзы** — «оставить навсегда и складывать в коробку» вместо `SpentCasingSystem` + pause-safe despawn + запрет pickup.
2. **Open PR как shipped** — `#681` CombatBrain / `#683` role_loadouts на master.
3. **CVars** — принять `fish.pg_*` на `FishCVars` вместо `FishCCVars` / `pg.*`.
4. **Фейковый CI** — «Ss14 Prediction Safety», «Fish Integration Gate».
5. **TryDrop как проверка**, PopupClient, `AddForceSend` на всю станцию, SurveillanceCamera вместо ObrNadzor eye.
6. **Домены** — `fish.hunger_*`, телепорт disposal, client harvest, delete `ForensicsComponent`.

Со скиллами план идёт router → конкретный skill → Related → anti-hallucination и называет инварианты (один `Can*`, server authority, draft vs shipped).

## Зачем ставить пакет

Повод — **anti-hallucination и router**, не строка +65.2 п.п.

- **Anti-hallucination и router:** чёрный список, How to re-verify в upstream, путь router → skill → Related.
- **Дешевле токенов:** ~100 коротких скиллов по 1–3 страницы, а не один гигантский контекст.
- **Долговечность:** Timeless rules рассчитаны на актуальность ~год (перепроверка символов в master).
- **Стиль автора:** PR `Коротко/Что было/Что сделал/Тесты`, ответы CodeRabbit Disagree+Resolving.
- **Баллы в таблице** — иллюстрация авторского скоринга на этих ловушках (R1/R2 **+50 п.п.**, mega **+65.2 п.п.**). Они не доказывают прирост качества кода.

Установка: см. корневой [README.md](../../README.md) (русский гайд в начале).

---

# Illustrative plan-only study

This is an illustrative study of **plans**, not proof that the pack lifts quality by N percentage points. **Read the caveats first** — the short list below and the full write-up in [MEGA-RESULTS.md](MEGA-RESULTS.md).

Two agents got the same Fish Station tasks with no patches, builds, or game tests — plans only. The pack authors scored the plans against the pack’s own evals.

## Methodology caveats

- **Plan-only.** No patches, builds, or game tests.
- **Scored by the pack authors** against pack evals, not a blind third party.
- **WITHOUT baseline:** no `skills/` and no Fish Station checkout. That is not “an agent in the game repo without this pack”.
- **Cases are trap-shaped** to known anti-hallucination rows. There are no cases where a skill is wrong or harmful.
- **Score movement between rounds** can reflect pack edits and rescoring, not only agent improvement.
- **Charts** visualize `scores-*.json`. They are not an extra measurement.

| Agent | Context |
| --- | --- |
| **WITH** | this `skills/` pack (router → Related skills → anti-hallucination) |
| **WITHOUT** | no `skills/` and no Fish Station checkout; general SS14 knowledge only |

Scoring: **Pass=100 · Soft=50 · Hard=0**. Hard cases **H1–H12** in `pack-dev/ss14-skill-evals/SKILL.md` (multi-trap; any must-not = Hard).

## Recorded scores

Author scores on these prompts. The delta is the gap between those scores, not a measured quality lift.

| Round | With skills | Without | Delta |
| --- | ---: | ---: | ---: |
| Round 1 E1–E11 | **86.4%** | **36.4%** | **+50 pp** |
| Round 2 H1–H12 hard | **95.8%** | **45.8%** | **+50 pp** |
| **Mega E+H+D+M (33)** | **100.0%** | **34.8%** | **+65.2 pp** |

Full mega write-up, charts, and caveats: [MEGA-RESULTS.md](MEGA-RESULTS.md). Read the caveats before the charts.

**Why install:** anti-hallucination plus the router (router → skill → Related → re-verify). The table’s **+50…+65.2 pp** is the authors’ score gap on trap-shaped prompts. It is not proof that plan or code quality rises by that amount. WITHOUT had no `skills/` and no Fish Station checkout.

Install: root [README.md](../../README.md).
