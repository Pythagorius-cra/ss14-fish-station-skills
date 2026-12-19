# Pack maintenance / Сопровождение пакета

EN below. **RU (кратко):** линт `scripts/check-skills.py` ломает CI при битых скиллах (нет `SKILL.md`, нет `## Related skills`, висячие `ss14-*` ссылки, битый frontmatter, слишком короткий файл). Сравнение с игрой — вручную через `scripts/compare-fish-station-skills.py` на локальный клон `fish-station`; в CI по умолчанию **нет** сети/clone.

**Кто обновляет:** после мержей в `fish-station` `master` (в том числе когда туда приехал апстрим Sunrise) мейнтейнер проходит чеклист `pack-dev/ss14-skill-changelog` и в том же PR двигает пин в `docs/UPSTREAM-PIN.md` (SHA игры и gitlink RobustToolbox). CI репозиторий игры не клонирует. Зелёный линт не значит, что факты свежие — это дисциплина человека или назначенного агента, не проверка линтера. Язык: `docs/LANGUAGE.md`. Лицензия пакета не распространяется на дерево игры: `NOTICE.md`.

---

## Skills lint

### What it checks

| Check | Severity |
| --- | --- |
| Every `skills/*/` has `SKILL.md` | fail |
| `## Related skills` section present | fail |
| Every `` `ss14-*` `` in that section exists as `skills/<id>/` | fail |
| YAML frontmatter has `name` and `description` | fail |
| Line count &lt; 55 (configurable `--fail-lines`) | fail |
| Line count &lt; 70 (configurable `--warn-lines`) | warn |
| Banned phrases in `## MUST` only (low FP) | fail (optional) |

Banned-phrase rules (disable with `--no-banned`):

- **`PopupClient`** — only if a `## MUST` line recommends *using* it without obsolete/forbid wording. Mentions in `## MUST NOT` / antipatterns are ignored.
- **`Ss14 Prediction Safety`** / **`fish.pg_`** — only if a `## MUST` line presents them as something to use (negated / “do not invent” lines are ignored).

### Run locally

```bash
python3 scripts/check-skills.py
python3 scripts/check-skills.py --fail-lines 55 --warn-lines 70
python3 scripts/check-skills.py --no-banned
```

Exit code `0` = OK (warnings allowed). Exit `1` = structural / banned failures.

### CI

Workflow: [`.github/workflows/skills-lint.yml`](../.github/workflows/skills-lint.yml)

Runs the Python checker on push/PR when `skills/**` or the checker/workflow change. **No** fish-station clone; offline only.

---

## Bridge: pack ↔ fish-station `.agents/skills`

This repository is a **copyable pack**, not the live game tree. Game skills live under `makura-games/fish-station` → `.agents/skills`.

### Compare (offline)

Point at a local path — no network:

```bash
# Direct skills folder
python3 scripts/compare-fish-station-skills.py \
  --game-skills /path/to/fish-station/.agents/skills

# Or repo root
python3 scripts/compare-fish-station-skills.py \
  --game-repo /path/to/fish-station

# Machine-readable
python3 scripts/compare-fish-station-skills.py \
  --game-skills /path/to/fish-station/.agents/skills --json
```

Output sections: **only-in-pack**, **only-in-game**, **both**.

### Optional shallow clone (manual, not CI)

Only when you do not already have a checkout. Requires network; do **not** add this to the default lint workflow.

```bash
git clone --depth 1 --filter=blob:none --sparse \
  https://github.com/makura-games/fish-station.git /tmp/fish-station
cd /tmp/fish-station
git sparse-checkout set .agents/skills

python3 /path/to/ss14-fish-station-skills/scripts/compare-fish-station-skills.py \
  --game-skills /tmp/fish-station/.agents/skills
```

### Editing policy

- Prefer small Related-link / frontmatter / length fixes from the linter.
- Do **not** mass-rewrite skill bodies to satisfy a one-off compare diff.
- Draft / open-PR skills in the pack may intentionally be only-in-pack.

---

## Who refreshes / Кто обновляет

After merges land on `makura-games/fish-station` `master` — including Sunrise upstream that has **already** arrived there — a maintainer refreshes this pack. That maintainer is a person, or an agent that person assigned. CI will not do it.

1. Run the `pack-dev/ss14-skill-changelog` checklist against the new fish-station SHA (CVars, open/unmerged work, CI workflow names, popup APIs). Mark which rows changed in the pack PR body. Do not add draft skill folders for unmerged game PRs.
2. In that **same** PR, bump `docs/UPSTREAM-PIN.md`: fish-station SHA, UTC date, commit note, and the RobustToolbox gitlink at that SHA (`git ls-tree <fish-sha> RobustToolbox`, or the contents API in the pin doc).
3. Do not pin Sunrise (`makura-games/sunrise-station`, historically `space-sunrise/…`) on its own. It is soft-upstream. Wait until fish-station `master` contains the change.

`.github/workflows/skills-lint.yml` runs `scripts/check-skills.py` only. It does not clone fish-station, does not read RobustToolbox, and does not diff Current snapshots against the game. Fact freshness is human/agent discipline, not lint. A green check means the pack's markdown structure is intact, not that the facts still match upstream.

License boundary for anything copied out of the game tree: [`NOTICE.md`](../NOTICE.md). Skill prose stays English: [`LANGUAGE.md`](LANGUAGE.md).

---

## English summary

1. Run `python3 scripts/check-skills.py` before opening a skills PR.
2. CI enforces the same checker on Ubuntu. It does not clone fish-station.
3. Use `compare-fish-station-skills.py` against a **local** fish-station `.agents/skills` to see drift; clone only manually when needed.
4. After fish-station merges (including Sunrise upstream that landed there), a maintainer runs the `pack-dev/ss14-skill-changelog` checklist and bumps `docs/UPSTREAM-PIN.md` in the same PR.
5. Production `skills/` has **81** folders. Maintainer skills live in `pack-dev/` and are not installed into a fish-station agent. Into the game repo, copy selected domains only, write AUTHORING_POLICY bridges, then verify — [`INSTALL-FISH-STATION.md`](INSTALL-FISH-STATION.md).


## Name collisions with fish-station `.agents/skills`

Do **not** copy this pack over the game repo bridges. Direct collisions were renamed:

- `ss14-ecs-systems` → `ss14-fish-ecs-systems` (game repo path stays `.agents/skills/ss14-ecs-systems`)
- `ss14-tests-authoring` → `ss14-fish-tests-authoring`

Shallow thematic engine/UI duplicates that overlapped deeper in-repo skills were removed from this pack (PVS, atmos, audio, physics, netcode, prediction, graphics, UI, YAML prototypes, localization, databases/migrations, NPC, loadouts). Prefer the game repo engine skills for those topics.
