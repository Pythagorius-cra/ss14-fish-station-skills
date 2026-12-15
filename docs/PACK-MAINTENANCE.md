# Pack maintenance / Сопровождение пакета

EN below. **RU (кратко):** линт `scripts/check-skills.py` ломает CI при битых скиллах (нет `SKILL.md`, нет `## Related skills`, висячие `ss14-*` ссылки, битый frontmatter, слишком короткий файл). Сравнение с игрой — вручную через `scripts/compare-fish-station-skills.py` на локальный клон `fish-station`; в CI по умолчанию **нет** сети/clone.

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

## English summary

1. Run `python3 scripts/check-skills.py` before opening a skills PR.
2. CI enforces the same checker on Ubuntu.
3. Use `compare-fish-station-skills.py` against a **local** fish-station `.agents/skills` to see drift; clone only manually when needed.
