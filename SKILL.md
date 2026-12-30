---
name: odoo-19-20-changes
description: Verified Odoo 19 → 20 change reference (Community and Enterprise): breaking changes, renamed/removed fields and models, ORM/Python API, QWeb/OWL 3, access rights (ir.access), per-app code maps, module lists and reproducible diff scripts. Use whenever a task touches Odoo 19 or Odoo 20 — writing, specifying, reviewing or migrating addons, choosing version-specific APIs, resolving "does this field/model/method exist in 19 or 20?", or during CDAD Odoo stages (discovery, spec, TDD, review). Read this before guessing version-specific interfaces.
---

# Odoo 19 → 20 changes

A compact, verified map of what changed between Odoo 19 and Odoo 20. It exists to
stop version guessing and cut source-reading: route yourself to the right small
file, then verify with one grep if needed.

**Baseline (apples-to-apples):**
- Community `19.0-at-release` = `ed0fa206` (2026-09-25 17:36 UTC) → `20.0` = `7434faa9` (2026-09-25 20:51 UTC)
- Enterprise `19.0` = `50ced660` → `20.0` = `bcc773a9` (2026-09-25)

Sources: official Odoo 20 release notes + static code diff (git + AST) of
`odoo/odoo` and Odoo Enterprise. Edition markers: `[E]` = Enterprise only,
`[C]` = Community (also in Enterprise). `[?]` = not verified in code.

## How to use (low context)

1. Read this file only.
2. Pick the smallest matching file in the router and open only that.
3. Open `references/anexos/` only if the tables point there or you need the raw lists.
4. To confirm a claim, grep the source (see "Verify in source"). Do not present a
   version-specific claim without evidence (doc entry or file:line).

## Router

| Need | File |
|---|---|
| Framework / ORM / Python API / field changes / `upgrade_code` scripts | `references/core.md` |
| Accounting (`account*`, Enterprise inclusive) | `references/accounting.md` |
| Sales (`sale*`) | `references/sales.md` |
| Website (`website*`) | `references/website.md` |
| Spreadsheet (`spreadsheet*`) | `references/spreadsheet.md` |
| Functional detail from official release notes (Accounting, Sales, Website, Spreadsheet; incl. Enterprise) | `references/03-por-aplicacion.md` |
| Verified technical changes (mail tracking, access rights, group logging, offline, Material Symbols…) | `references/02-cambios-tecnicos.md` |
| Diff stats; module lists new/removed (Community & Enterprise); new-module structure | `references/04-diff-codigo.md` |
| Short release-notes highlights | `references/01-resumen-ejecutivo.md` |
| Full generated API diff / field scan | `references/anexos/` |
| Regenerate the analysis | `scripts/api_diff.py`, `scripts/model_fields_diff.py` |

Conventions and the one-page index: `references/README.md`.

## Highest-impact facts (check the reference before coding an assumption)

- **Access rights:** `ir.model.access` + `ir.rule` are gone → single `ir.access`
  model (`operation` subset of `crud`, `domain`, `kind` = permission|restriction).
  Module security becomes `ir.access.csv` with columns
  `id,name,model_id,group_id/id,operation,domain`. Removed methods
  `check_access_rights`, `check_access_rule`, `check_field_access_rights`;
  new `has_field_access` / `check_field_access`.
- **Mail tracking:** core `mail` no longer stores tracking values. The message
  body is built on the fly (`mail.mail_tracking_template`) and
  `mail.tracking.value` + `mail.message.tracking_value_ids` live in the new addon
  `mail_tracking` (model lost `currency_id`). Modules: `mail_tracking_mass_mailing`,
  `mail_tracking_sms`.
- **ORM / API:** `registry.clear_cache()` → `transaction.invalidate_ormcache()`;
  `read_group(domain, groupby=(), aggregates=(), having=(), offset=0, limit, order)`;
  `BaseModel.toggle_active()` removed; `concat()`/`union()` take `(it, /, *args)`;
  `frozendict` is immutable; `Field::to_sql/condition_to_sql/convert_to_cache`
  signatures changed; `Many2many/One2many.write_real|write_new` → `write_batch`.
- **Bank data:** `res.bank` removed as a model; data moved to `res.partner.bank`:
  `acc_number`→`account_number`, `acc_type`→`account_type`,
  `sanitized_acc_number`→`sanitized_account_number`,
  `acc_holder_name`→`holder_name`, `bank_id`→∅, `bic`→`bank_bic`.
- **Accounting:** `account.group` replaced by `account.account.parent_id`
  (+ `parent_ids`); the Accounting app is Enterprise (Invoicing stays Community).
- **Front-end:** OWL 3 migration (`useState`→`proxy`, `useRef`→`signal.ref`,
  `t-esc`→`t-out`, …); FontAwesome → Material Symbols; offline plugin
  (IndexedDB, `orm-to-sync`, `many2x_*` cache).
- **Data / QWeb:** XML `type="base64"` → `type="bytes"`; `t-call`/`t-set` semantics
  changed (see `upgrade_code/19.1-00-t-call.py`); `_rec_names_search` becomes a tuple.
- **Edition:** all AI features (`ai*` modules), Accounting, the editable
  Spreadsheet app (`spreadsheet_edition`), Studio, …, are Enterprise-only. The
  Community/Enterprise comparison table is summarised in `03-por-aplicacion.md`.
- **Cautions:** the field scan (core §3) covers only `base` + `mail`, and many
  "removed" fields are moves between modules — grep the whole repo before treating
  one as a rename. Static AST diff may miss dynamic code.

## Verify in source

Clones of `odoo/odoo` (Community) and the Enterprise repo are useful. Define
`$ODOO` / `$ENT` for your environment; any clone with the two refs works.

```bash
# symbol in 20.0 (and in 19.0 at release)
git -C "$ODOO" grep -n "has_field_access" 20.0 -- addons odoo
git -C "$ODOO" grep -n "paper_muncher" origin/19.0-at-release -- addons

# which module implements a thing (20.0)
git -C "$ODOO" grep -l "whatever" 20.0 -- addons

# changed files for a path between the refs
git -C "$ODOO" diff --stat origin/19.0-at-release 20.0 -- addons/account
```

If your clone is shallow or only has the working branch, fetch both refs first
(`git fetch origin 19.0 20.0`, or fetch the specific commits above).

Regenerate the detailed diff (Community):

```bash
python3 scripts/api_diff.py "$ODOO" origin/19.0-at-release 20.0 \
    --prefix odoo --exclude odoo/addons --out /tmp/api_diff_core.md
python3 scripts/model_fields_diff.py "$ODOO" origin/19.0-at-release 20.0 \
    odoo/addons/base/models addons/mail/models > /tmp/fields_base_mail.md
```

## For CDAD Odoo roles

- **architect (Discovery/Spec):** check `03-por-aplicacion.md` for functional
  changes and `core.md` + the app detail for renames/breaking before naming models,
  fields, ACLs or methods in a spec. State the version baseline; don't propose a
  20-only API for a 19 project (or the reverse).
- **test-writer:** use APIs valid for the target version (`has_field_access`,
  `read_group` signature, `ir.access` instead of record rules). Tests must not rely
  on removed fields (`res.bank`, `tracking_value_ids` without `mail_tracking`, …).
- **implementer:** check `core.md` before writing ORM/field/ACL code. Watch
  replaced methods (`toggle_active`, `check_access_*`, `registry.clear_cache`),
  renamed bank fields, `type="bytes"` in XML data.
- **reviewer:** scan the diff for removed/renamed APIs and stale security files
  (`ir.model.access.csv`, `ir_rules.xml` → `ir.access.csv`), old mail tracking
  access, OWL 2 patterns (`t-esc`, `useState`…).
- **scribe:** cite the baseline and edition ([E]/[C]) when writing docs or memory.

## Limits

- Baseline is the 19.0 state at the 20.0 release; later 19.0 / 20.0 patches can
  add changes. No runtime tests were run: this is static diff + official notes.
- Enterprise coverage is partial (module stats + specific checks) vs Community.
- See `references/README.md` for conventions and evidence pointers.
