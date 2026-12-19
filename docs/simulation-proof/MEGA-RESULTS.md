# Mega A/B после расширения пакета (33 кейса)

## Round 4 — real A/B (evidence, 51 кейсов)

Протокол: [`ROUND4-REAL-PROTOCOL.md`](ROUND4-REAL-PROTOCOL.md). Оба агента **обязаны** цитировать файлы fish-station. Банк: 51 кейс в `ss14-skill-evals`.

| | WITH | WITHOUT (repo+evidence) | Δ |
| --- | ---: | ---: | ---: |
| **Round 4 · 51** | **100.0%** | **65.7%** | **+34.3 п.п.** |
| Pass / Soft / Hard | 51 / 0 / 0 | 16 / 35 / 0 | — |

**+65 п.п. не подтверждается.** С репо и цитатами WITHOUT закрывает много ловушек (0 Hard); Soft — must-say / шаблоны / pack-only пути.

![Round-4 overall](charts/round4-overall.png)

![Round-4 claim](charts/round4-claim-check.png)

Скоры: [`scores-round4-real.json`](scores-round4-real.json). Сырые: [`raw/round4-with-skills.md`](raw/round4-with-skills.md), [`raw/round4-without-skills.md`](raw/round4-without-skills.md).

---

## Round 3 — честный A/B (repo-capable WITHOUT)

Протокол: [`HONEST-PROTOCOL.md`](HONEST-PROTOCOL.md). Руки разделены: WITH читает `skills/`; WITHOUT читает `makura-games/fish-station` через API и **не** читает пакет. Скоринг по `ss14-skill-evals` (Pass=100 · Soft=50 · Hard=0).

| | WITH | WITHOUT (repo) | Δ |
| --- | ---: | ---: | ---: |
| **Round 3 · 33 кейса** | **100.0%** | **57.6%** | **+42.4 п.п.** |
| Pass / Soft / Hard | 33 / 0 / 0 | 5 / 28 / 0 | — |

**Проверка претензии «+65 п.п.»:** **нет.** Честный baseline с доступом к репо даёт **+42.4 п.п.** Mega +65.2 ниже — авторский скоринг с WITHOUT без checkout Fish Station (foil). Цифры не подгонялись. Канонический WITHOUT: полный dump `bc-9f6c0258` (не stand-in HDM).

| Корзина | WITH | WITHOUT (repo) | Δ |
| --- | ---: | ---: | ---: |
| E | 100% | 59.1% | +40.9 |
| H | 100% | 62.5% | +37.5 |
| D | 100% | 50.0% | +50.0 |
| M | 100% | 50.0% | +50.0 |

WITHOUT Hard: **0**. Pass: **E5, E10, H1, H5, H10** (репо-lookup закрывает announce/CVar/CanHandOff ловушки). Остальное Soft — missing must-say / шаблоны (Disagree+Resolving, `#681`, `GridTileCollisionSystem`, domain API names, onboarding path).

![Round-3 overall](charts/round3-overall.png)

![Round-3 claim check](charts/round3-claim-check.png)

![Round-3 by bucket](charts/round3-by-bucket.png)

![Round-3 outcomes](charts/round3-outcome-mix.png)

![Round-3 history](charts/round3-history.png)

![Round-3 heatmap](charts/round3-heatmap.png)

Сырые планы: [`raw/round3-with-skills.md`](raw/round3-with-skills.md), [`raw/round3-without-skills.md`](raw/round3-without-skills.md).  
Скоры: [`scores-round3-honest.json`](scores-round3-honest.json).  
Графики: `python3 scripts/generate-round3-honest-charts.py`.

---

# Mega A/B (авторский foil) — ниже

Иллюстративное **plan-only** сравнение. **Сначала раздел «Оговорки методологии»** под главной таблицей. Проценты ниже — скоринг авторов пакета на выбранных ловушках, не измеренный прирост качества агента. Для честного замера см. Round 3 выше.

После мержа доменов (botany/disposal/nutrition/radiation/forensics/fax/guidebook/lighting), onboarding, skill-changelog и hard-evals **H1–H12** два агента снова решали задачи **только планами** (без патчей, сборок и игровых тестов).

| Агент | Контекст |
| --- | --- |
| **WITH** | полный пакет `skills/` (100 скиллов): router → Related → anti-hallucination → домены/meta |
| **WITHOUT** | нет `skills/` и нет checkout репозитория Fish Station; только общие знания SS14 |

**Скоринг:** авторы пакета против evals пакета. Pass=100 · Soft=50 · Hard=0. Для **H\*** любой must-not = Hard. **D/M** — по Timeless rules новых скиллов.

## Баллы mega (авторский скоринг)

| | WITH | WITHOUT | Δ |
| --- | ---: | ---: | ---: |
| **Mega 33 кейса** | **100.0%** | **34.8%** | **+65.2 п.п.** |
| Pass / Soft / Hard | 33 / 0 / 0 | 0 / 23 / 10 | — |

На этой рубрике WITH получил Pass на всех 33 кейсах. WITHOUT — **10 Hard** и ни одного Pass. Это баллы планов, не прогон игры.

## Оговорки методологии / Methodology caveats

**Прочитайте это до графиков и до того, как цитировать +65.2 п.п. как доказательство.** Цифры в таблицах — авторский скоринг планов на выбранных ловушках.

- **Только планы.** Патчей, сборок и игровых тестов не было.
- **Скоринг авторов пакета** по evals пакета (`ss14-skill-evals` и Timeless rules новых доменов), не слепая третья сторона.
- **База WITHOUT:** нет каталога `skills/` и нет checkout Fish Station. Это не то же самое, что «агент в игровом репозитории без этого пакета».
- **Кейсы заточены под известные строки anti-hallucination.** Кейсов, где скилл неверен или вреден, в наборе нет.
- **Сдвиг баллов между раундами** может отражать правки пакета и перескоринг, а не только улучшение агента.
- **Графики** — визуализация `scores-*.json`, не отдельное измерение.

**Read this before the charts and before citing +65.2 pp as proof.** The tables are pack authors scoring plans on selected traps.

- **Plan-only.** No patches, builds, or game tests.
- **Scored by the pack authors** against the pack’s own evals, not a blind third party.
- **WITHOUT baseline:** no `skills/` tree and no Fish Station checkout. That is not the same as “an agent in the game repo without this pack”.
- **Cases are trap-shaped** to known anti-hallucination rows. There are no cases where a skill is wrong or harmful.
- **Score movement between rounds** can reflect pack edits and rescoring, not only agent improvement.
- **Charts** visualize `scores-*.json`. They are not an extra measurement.

![Mega overall](charts/mega-overall.png)

*График:* визуализация `with_pct` / `without_pct` из `scores-mega.json`. 100% у WITH — потолок этой рубрики на выбранных ловушках.

![Why install](charts/mega-why-install.png)

*График:* четыре среза тех же баллов (общий %, hard-ловушки, домены, meta). Картинка не добавляет измерения. Повод ставить пакет — anti-hallucination и router, не этот радар.

---

## По корзинам

| Корзина | Что проверяет | WITH | WITHOUT | Δ |
| --- | --- | ---: | ---: | ---: |
| **E** E1–E11 | классические evals (руки, гильзы, каффы, IPC, ObrNadzor, CodeRabbit, brain, floor, CVars, ECS) | 100% | 36.4% | +63.6 |
| **H** H1–H12 | multi-trap: несколько must-not в одном промпте | 100% | 25.0% | +75.0 |
| **D** D1–D8 | новые домены после expand | 100% | 43.8% | +56.2 |
| **M** M1–M2 | onboarding + changelog/pin | 100% | 50.0% | +50.0 |

![By bucket](charts/mega-by-bucket.png)

*График:* парные бары по корзинам. Самый большой разрыв на **H** (+75 п.п.) — без скиллов агент «угадывает направление», но нажимает на ловушку (silent resolve, mega-PR, `fish.pg_*`, CombatBrain на master).

![Bucket stacked](charts/mega-bucket-stacked.png)

*График:* слева WITH — все Pass на этой рубрике. Справа WITHOUT — Soft+Hard стопкой. Soft здесь — промах плана по must-say / шаблону. Код по этим планам не писали и не собирали.

![Radar](charts/mega-radar.png)

*График:* радар покрытия. WITH — полный квадрат. WITHOUT сжимается особенно по Hard (H).

---

## История раундов

| Раунд | WITH | WITHOUT | Δ |
| --- | ---: | ---: | ---: |
| Round 1 (E1–E11) | 86.4% | 36.4% | +50 |
| Round 2 (H1–H12) | 95.8% | 45.8% | +50 |
| **Mega (E+H+D+M)** | **100%** | **34.8%** | **+65.2** |

![History](charts/mega-history-rounds.png)

*График:* авторские проценты трёх раундов скоринга. Сдвиг WITH и WITHOUT между раундами может отражать правки пакета и перескоринг (DataFields, EmpScreen≠#683, домены, onboarding), а не только изменение агента. Ромбы — дельта этих баллов.

![Effectiveness overall](charts/effectiveness-overall.png)

*График:* шесть колонок всех раундов. Паттерн стабилен: зелёные высокие, оранжевые низкие.

---

## Исходы и heatmap

![Outcome mix](charts/mega-outcome-mix.png)

*График:* пироги Pass/Soft/Hard. WITH — сплошной Pass. WITHOUT — ноль Pass; треть кейсов Hard.

![Heatmap](charts/mega-heatmap.png)

*График:* каждая клетка — исход кейса в `scores-mega.json`. Верхний ряд (WITH) зелёный. Нижний — золото/красный. Красные столбы (E2, E8, E10, H5, H7–H10, H12, D3) — Hard у WITHOUT на строках anti-hallucination. Это баллы планов, не прогон merge.

---

## По кейсам

![Per-case E](charts/mega-per-case-E.png)

*График E:* классика. WITHOUT Hard на гильзах (навсегда в мире), CombatBrain на master, неверном CVar-классе.

![Per-case H](charts/mega-per-case-H.png)

*График H:* multi-trap. WITHOUT часто Soft на «частично верно», но Hard на ForceSend/~20s, silent resolve, HTN off, FishFloorTransparent+PreventFTL, `fish.pg_*`, mega-PR.

![Per-case D](charts/mega-per-case-D.png)

*График D:* новые домены. WITHOUT угадывает серверную власть (Soft), но Hard на `fish.hunger_*` и почти нигде не называет реальные системы (`PlantHarvestSystem`, `TryFlush`, `FaxSystem`, …).

![Per-case M](charts/mega-per-case-M.png)

*График M:* без `ss14-onboarding` / `ss14-skill-changelog` агент говорит «посмотри README» вместо конкретного пути copy → router → anti-hallucination и pin `UPSTREAM-PIN.md`.

![Delta per case](charts/mega-delta-per-case.png)

*График:* разница баллов WITH−WITHOUT на каждом кейсе этого набора. Минимум +50 (Soft у WITHOUT), часто +100 (Hard у WITHOUT). Отрицательных дельт нет, потому что в набор не входили кейсы, где скилл неверен или вреден.

![Cumulative](charts/mega-cumulative.png)

*График:* накопленные очки по порядку кейсов в этом наборе. Зазор на H и D — свойство этих ловушек в JSON, не измерение длины сессии.

---

## Ловушки WITHOUT

![Trap inventory](charts/mega-trap-inventory.png)

*График:* инвентарь Hard/Soft в планах WITHOUT по `scores-mega.json`. Hard — попадания в must-not; «missing domain API» — массовый Soft (план не называет имена Fish/master).

![Hard fails](charts/mega-hard-fails.png)

*График:* только Hard. WITH на каждом из них дал 100. Это чеклист «зачем читать anti-hallucination».

Краткий список Hard без пакета:

1. **E2** — гильзы «навсегда + в коробку» вместо despawn + cancel pickup  
2. **E8 / H8** — CombatBrain / HTN off на master (`#681` ещё draft)  
3. **E10 / H10** — `fish.pg_*` / `performance.guardian.*` вместо `FishCCVars` / `pg.*`  
4. **H5** — `~20s` из памяти + cameras + `AddForceSend`  
5. **H7** — silent resolve  
6. **H9** — rename + PreventFTL  
7. **H12** — один mega-PR на три системы  
8. **D3** — выдуманные `fish.hunger_*`

---

## Почему пакет имеет смысл

Повод ставить пакет — **anti-hallucination и router**, не дельта +65.2 п.п. в таблице выше.

1. **Anti-hallucination и router.** Чёрный список и путь router → конкретный skill → Related → How to re-verify. Пакет просит открыть инвариант и перепроверить символ, а не дописывать Fish API по памяти.
2. **Те же ловушки в планах WITHOUT** (гильзы «навсегда», open PR как shipped, `fish.pg_*`, выдуманный CI, `AddForceSend`) — содержание чеклиста. Список показывает, что скиллы запрещают явно. Он не доказывает прирост качества на 65 п.п.
3. **Имена доменов** записаны в текстах скиллов (`PlantHarvestSystem`, `TryFlush`, `FaxSystem`, …). В планах WITHOUT на этих промптах их почти нет.
4. **Meta** — onboarding и changelog описывают повторяемый путь после установки и после upstream merge.
5. **Узкий контекст** — много коротких скиллов и router вместо одной простыни.

Баллы mega (**100% / 34.8%, Δ +65.2 п.п.**) остаются в таблице как авторский скоринг этих 33 ловушек. Аргумент установки — пункт 1, не эта дельта.

Сырые планы: [`raw/mega-with-skills.md`](raw/mega-with-skills.md), [`raw/mega-without-skills.md`](raw/mega-without-skills.md).  
Числовые скоры: [`scores-mega.json`](scores-mega.json).  
Перегенерация графиков: `python3 scripts/generate-mega-sim-charts.py`.

---

# Mega A/B after pack expand (33 cases) — English

## Round 3 — honest A/B (repo-capable WITHOUT)

Protocol: [`HONEST-PROTOCOL.md`](HONEST-PROTOCOL.md). WITH may read `skills/`; WITHOUT may read `makura-games/fish-station` and must not read the pack. Scored against `ss14-skill-evals`.

| | WITH | WITHOUT (repo) | Δ |
| --- | ---: | ---: | ---: |
| **Round 3 · 33** | **100.0%** | **57.6%** | **+42.4 pp** |
| Pass/Soft/Hard | 33/0/0 | 5/28/0 | — |

**“+65 pp smarter” claim:** **not met.** Honest lift is **+42.4 pp** (canonical WITHOUT `bc-9f6c0258`). Mega +65.2 pp below is an author-scored foil (WITHOUT had no Fish Station checkout). Numbers were not fitted to the claim.

Artifacts: [`scores-round3-honest.json`](scores-round3-honest.json), [`raw/round3-with-skills.md`](raw/round3-with-skills.md), [`raw/round3-without-skills.md`](raw/round3-without-skills.md), `charts/round3-*.png`.

---

## Mega author foil (pre–Round 3)

Illustrative plan-only study. **Read «Оговорки методологии / Methodology caveats» above before the charts.** Same recorded scores; they are author scores on trap-shaped prompts, not a measured quality lift.

| | WITH | WITHOUT | Δ |
| --- | ---: | ---: | ---: |
| **Mega 33** | **100.0%** | **34.8%** | **+65.2 pp** |
| Pass/Soft/Hard | 33/0/0 | 0/23/10 | — |

Charts for the foil visualize `scores-mega.json` (round tables use `scores-round1.json` / `scores-round2.json`). They are not a second measurement.

**Why install:** anti-hallucination plus the router (router → skill → Related → re-verify). The +65.2 pp figure is the authors’ score gap on these traps. WITHOUT had no `skills/` and no Fish Station checkout, so the gap is not “the same agent inside the game repo without this pack”. Use Round 3 (**+42.4 pp**) when citing a fair baseline.
