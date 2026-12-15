# Mega A/B после расширения пакета (33 кейса)

После мержа доменов (botany/disposal/nutrition/radiation/forensics/fax/guidebook/lighting), onboarding, skill-changelog и hard-evals **H1–H12** два одинаковых агента снова решали задачи **только планами** (без кода).

| Агент | Контекст |
| --- | --- |
| **WITH** | полный пакет `skills/` (100 скиллов): router → Related → anti-hallucination → домены/meta |
| **WITHOUT** | запрет читать `skills/`; только общие знания SS14 |

**Скоринг:** Pass=100 · Soft=50 · Hard=0. Для **H\*** любой must-not = Hard. **D/M** — по Timeless rules новых скиллов.

## Главный итог

| | WITH | WITHOUT | Δ |
| --- | ---: | ---: | ---: |
| **Mega 33 кейса** | **100.0%** | **34.8%** | **+65.2 п.п.** |
| Pass / Soft / Hard | 33 / 0 / 0 | 0 / 23 / 10 | — |

С пакетом агент не провалил ни одного кейса. Без пакета — **10 Hard** (ломающие галлюцинации) и ни одного Pass.

![Mega overall](charts/mega-overall.png)

*График:* две колонки эффективности. WITH упирается в потолок 100%; WITHOUT около трети — это не «чуть хуже», а систематический провал на Fish-инвариантах.

![Why install](charts/mega-why-install.png)

*График:* четыре среза (общий %, выживание hard-ловушек, попадание в API доменов, meta-путь). Пакет поднимает все четыре оси сразу — аргумент «поставить скиллы» не держится на одном удачном кейсе.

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

*График:* слева WITH — все Pass. Справа WITHOUT — Soft+Hard стопкой. Soft ≠ успех: это «чуть рядом, но мимо API / шаблона», что в коде всё равно даёт регрессии.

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

*График:* WITH растёт (пакет стал полнее: DataFields, EmpScreen≠#683, домены, onboarding). WITHOUT на mega **не** улучшился — новые домены и meta не «интуитивны» из общего SS14. Ромбы — дельта в п.п.

![Effectiveness overall](charts/effectiveness-overall.png)

*График:* шесть колонок всех раундов. Паттерн стабилен: зелёные высокие, оранжевые низкие.

---

## Исходы и heatmap

![Outcome mix](charts/mega-outcome-mix.png)

*График:* пироги Pass/Soft/Hard. WITH — сплошной Pass. WITHOUT — ноль Pass; треть кейсов Hard.

![Heatmap](charts/mega-heatmap.png)

*График:* каждая клетка — исход кейса. Верхний ряд (WITH) зелёный. Нижний — золото/красный. Красные столбы (E2, E8, E10, H5, H7–H10, H12, D3) — места, где скиллы буквально спасают от merge-ready галлюцинаций.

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

*График:* лифт на каждом кейсе (WITH−WITHOUT). Минимум +50 (Soft у WITHOUT), часто +100 (Hard у WITHOUT). Нет кейса, где пакет мешал.

![Cumulative](charts/mega-cumulative.png)

*График:* накопленные очки. Зазор растёт на H и D — чем дольше сессия на Fish-специфике, тем дороже отсутствие пакета.

---

## Ловушки WITHOUT

![Trap inventory](charts/mega-trap-inventory.png)

*График:* инвентарь провалов без скиллов. Hard-ловушки штучные, но смертельные; «missing domain API» массовый Soft — агент «знает жанр», не знает Fish/master имена.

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

## Почему нейронке и людям ставить пакет

1. **Измеримый lift** — не лозунг, а +50…+65 п.п. на одних и тех же промптах.  
2. **Hard traps** — без пакета агент уверенно предлагает merge-ready вред (CVars, open PR as shipped, ForceSend).  
3. **Новые домены** — expand не «для галочки»: без skill-текста API доменов почти не угадываются.  
4. **Meta** — onboarding/changelog дают повторяемый путь после установки и после upstream merge.  
5. **Дешевле контекста** — 100 узких скиллов + router вместо одной простыни и галлюцинаций.

Сырые планы: [`raw/mega-with-skills.md`](raw/mega-with-skills.md), [`raw/mega-without-skills.md`](raw/mega-without-skills.md).  
Числовые скоры: [`scores-mega.json`](scores-mega.json).  
Перегенерация графиков: `python3 scripts/generate-mega-sim-charts.py`.

---

# Mega A/B after pack expand (33 cases) — English

Same two agents, plan-only, after domain + onboarding + changelog + H1–H12 landed.

| | WITH | WITHOUT | Δ |
| --- | ---: | ---: | ---: |
| **Mega 33** | **100.0%** | **34.8%** | **+65.2 pp** |
| Pass/Soft/Hard | 33/0/0 | 0/23/10 | — |

Charts above: overall, buckets, history, outcomes, heatmaps, per-case E/H/D/M, deltas, cumulative, trap inventory, hard-fail list, why-install radar axes.

**Bottom line for models and humans:** install the pack. Measured mega lift is **+65.2 percentage points**; hard traps and new domains are where general SS14 knowledge silently invents the wrong Fish APIs.
