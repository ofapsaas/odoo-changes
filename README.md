<!-- SPDX-FileCopyrightText: 2026 Pablo Manuel Rizzo -->
<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# odoo-19-20-changes

Agent skill with a **verified Odoo 19 → 20 change reference**: breaking changes,
renamed/removed fields and models, Python/ORM API, QWeb/OWL 3, access rights, per-app
code maps, module lists and reproducible diff scripts.

It is written as a low-context guide (index → detail files → optional raw annexes)
for any agent or subagent working with Odoo 19 or 20 code, including CDAD Odoo roles
(discovery, spec, TDD, review).

## Quick start

Read [`SKILL.md`](SKILL.md). It contains the router:

| Need | File |
|---|---|
| Framework / ORM / API / fields | `references/core.md` |
| Accounting | `references/accounting.md` |
| Sales | `references/sales.md` |
| Website | `references/website.md` |
| Spreadsheet | `references/spreadsheet.md` |
| Functional detail (release notes, 4 apps) | `references/03-por-aplicacion.md` |
| Verified technical changes (mail tracking, access rights, …) | `references/02-cambios-tecnicos.md` |
| Diff stats & module lists (Community + Enterprise) | `references/04-diff-codigo.md` |
| Full generated listings | `references/anexos/` |
| Regenerate the analysis | `scripts/` |

## Install as a skill

Copy or symlink this directory into your agent runtime's skills directory. Example:

```bash
git clone https://github.com/ofapsaas/odoo-19-20-changes.git
ln -s "$PWD/odoo-19-20-changes" ~/.agents/skills/odoo-19-20-changes
```

The skill starts at `SKILL.md`.

## Baseline

| Edition | 19.0 | 20.0 |
|---|---|---|
| Community (`odoo/odoo`) | `origin/19.0-at-release` `ed0fa206` (2026-09-25 17:36 UTC) | `20.0` `7434faa9` (2026-09-25 20:51 UTC) |
| Enterprise | `19.0` `50ced660` | `20.0` `bcc773a9` |

Source material: official Odoo 20 release notes (linked in the docs) plus a static
diff (git + AST) of the public Community repo and the Enterprise repo.

## Scope and limits

- Baseline is the 19.0 state at the 20.0 release; later patches may add changes.
- Static analysis: no runtime tests were executed.
- Enterprise coverage is partial compared to Community (module counts + specific checks).
- The automated field scan covers `base` + `mail`; many "removed" fields are moves
  between modules — verify with grep before treating one as a rename.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
Odoo is a trademark of Odoo S.A.; this repository is an independent reference and
is not affiliated with or endorsed by Odoo S.A.
