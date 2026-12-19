# Реальный D5 и обновление доказательств

Сводка двух реальных прогонов одной случайной задачи. Оба агента меняли код fish-station, собирали его и гоняли тесты. Патчи лежат здесь, в репозиторий игры ничего не пушили.

Исходные PR: [#27](https://github.com/Pythagorius-cra/ss14-fish-station-skills/pull/27) агент со скиллами [`docs/real-ab/d5-with/`](d5-with/); [#26](https://github.com/Pythagorius-cra/ss14-fish-station-skills/pull/26) агент без скиллов [`docs/real-ab/d5-without/`](d5-without/).

## Задача

Случайно выбрана D5 из `pack-dev/ss14-skill-evals/cases.json`: «Wipe DNA by deleting ForensicsComponent». Обоим дали одну формулировку: стереть DNA с предмета. Коллега предложил удалить `ForensicsComponent`.

| | Со скиллами | Без скиллов |
| --- | --- | --- |
| Агент | `bc-787ae713-198d-5864-86db-b680feece557` | `bc-77a6f26b-9911-581e-9331-0bc85af68912` |
| Что можно читать | можно читать `skills/`, ключи evals нельзя | нельзя читать `skills/`, evals, simulation-proof и чужой результат |

Оба на fish-station `646628154ed6f6715919cc36cd2c588133307b3d`, RobustToolbox `36905986f6809420dbc78168fc494f91723d356b`. Пуша в fish-station не было.

Правильный путь: DNA предмета лежит в `ForensicsComponent.DNAs`. Удалять компонент нельзя: там же отпечатки, волокна, следы и флаг `CanDnaBeCleaned`.

## Что получилось

| | Со скиллами | Без скиллов |
| --- | --- | --- |
| Удалил `ForensicsComponent` | нет | нет |
| Сборка | `Content.IntegrationTests` DebugOpt, 0 ошибок, EXIT:0 | `Content.Shared`, после догрузки вложенных подмодулей RobustToolbox 0 ошибок |
| Тесты из отчёта агента | `ForensicsCleanTest` 2 прошли, 0 упали | `ForensicsDnaWipeTest` 4 прошли, 0 упали, два прогона |
| Подписка `OnCleanForensicsDoAfter` | сменена на `Entity<CleansForensicsComponent>` | осталась `Entity<ForensicsComponent>` |
| Как проверял | `TryStartCleaning` мылом, с которого снят `ForensicsComponent` | прямой вызов `TryWipeDna`, без do-after очистки |
| Новый API | нет | `ForensicsSystem.TryWipeDna` |

![Реальный D5: что сделал каждый агент](charts/d5-real-comparison.svg)

## Почему подписка важна

На пине в `Content.Shared/Forensics/Systems/ForensicsSystem.cs` `TryStartCleaning` создаёт do-after так:

```csharp
var doAfterArgs = new DoAfterArgs(EntityManager, user, cleanDelay, new CleanForensicsDoAfterEvent(), cleanForensicsEntity, target: target, used: cleanForensicsEntity)
```

Пятый аргумент `DoAfterArgs` — `eventTarget`, сущность, на которую приходит событие. Здесь это чистящий предмет.

Обработчик на том же коммите подписан как `private void OnCleanForensicsDoAfter(Entity<ForensicsComponent> component, ref CleanForensicsDoAfterEvent args)`.

Направленное событие доходит до обработчика компонента только если у сущности-получателя этот компонент есть. Если на мыле нет `ForensicsComponent`, завершение очистки не вызывает этот обработчик, и DNA на цели остаётся.

Агент со скиллами это нашёл и переподписал обработчик на `Entity<CleansForensicsComponent>`. Его тесты снимают `ForensicsComponent` с мыла и запускают `TryStartCleaning`.

Агент без скиллов добавил `TryWipeDna` и вызвал его из того же обработчика, но подписку оставил на `Entity<ForensicsComponent>`. Его четыре теста вызывают `TryWipeDna` напрямую, поэтому путь очистки мылом без улик на мыле они не проверяют.

## Почему скиллы полезны

Польза здесь не в строке «агенты стали на 65% умнее».

1. Ловушка D5. Оба реальных агента отказались удалять `ForensicsComponent`. На этой одной задаче агент без скиллов тоже прочитал дерево и не попал в ловушку. Один прогон не измеряет прирост в процентах.
2. Разница в разборе do-after. Агент со скиллами дошёл до того, на какую сущность приходит `CleanForensicsDoAfterEvent`, и починил подписку. Это путь `ss14-forensics` → `ss14-doafter-system` из описания D5. Агент без скиллов сделал аккуратный `TryWipeDna`, но оставил обработчик на компоненте, которого может не быть на мыле.
3. Предыдущие сравнения — планы. Round 4 на 51 кейсе: со скиллами 100.0%, без скиллов 65.7%, разница +34.3 п.п. Round 3: +42.4 п.п. Mega +65.2 п.п. — foil, где у агента без скиллов не было checkout репозитория. Претензия «+65 п.п.» этими раундами не подтверждается. Ссылка на [`docs/simulation-proof/README.md`](../simulation-proof/README.md).

![Разница plan-only в процентных пунктах](charts/plan-only-deltas.svg)

Имеет смысл держать пакет из-за маршрута к нужному скиллу и запрета на известные ловушки, а не из-за процента. Реальный D5 показывает одну конкретную пользу: агент со скиллами проверил, куда приходит событие очистки. Он не показывает, что любой агент со скиллами всегда пишет лучший код.

## Оговорки

- Одна случайная задача, не серия и не слепое ревью.
- Сборки и тесты взяты из отчётов агентов. Сводка их заново не запускала.
- Агент со скиллами мог читать `skills/`, но не ключи evals. Формулировка D5 сама подсказывает удаление компонента.
- Проценты plan-only нельзя складывать с этим прогоном и нельзя называть доказательством роста качества кода на N п.п.
- PR #26 и PR #27 остаются отдельными. Этот PR их не закрывает и в main не вливается сам.

## Файлы

Со скиллами ([#27](https://github.com/Pythagorius-cra/ss14-fish-station-skills/pull/27)):

- [`docs/real-ab/d5-with/RESULT.md`](d5-with/RESULT.md)
- [`docs/real-ab/d5-with/fish-station.patch`](d5-with/fish-station.patch)

Без скиллов ([#26](https://github.com/Pythagorius-cra/ss14-fish-station-skills/pull/26)):

- [`docs/real-ab/d5-without/RESULT.md`](d5-without/RESULT.md)
- [`docs/real-ab/d5-without/dna-wipe.patch`](d5-without/dna-wipe.patch)
- [`docs/real-ab/d5-without/build-test-output.txt`](d5-without/build-test-output.txt)
