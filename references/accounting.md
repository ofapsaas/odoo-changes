# Accounting — detalle 19→20

> **Baseline:** 19.0@release `ed0fa206` → 20.0 `7434faa9` (2026-09-25) · v0.1 (2026-12-29)
> **Edición:** app Accounting = **Enterprise** (tabla oficial Compare Editions:
> Accounting ✗ C / ✓ E; Invoicing ✓/✓). Funcional en
> [03-por-aplicacion.md#accounting](03-por-aplicacion.md#accounting).
> Transversal (ACL, ORM, res.partner.bank) en [core.md](core.md).

## Breaking / renames verificados

| Qué | 19 | 20 | Módulo | Dónde |
|---|---|---|---|---|
| `account.group` desaparece | `account.group` en `account_account.py` | `account.account.parent_id` (+ `parent_ids` calculado) | `account` [C] | `addons/account/models/account_account.py:133,142`; script `odoo/upgrade_code/19.3-00-account-groups.py` |
| `res.bank` desaparece | modelo `res.bank` | datos en `res.partner.bank` (renombres de campos) | `base` [C] | ver [core.md](core.md) §3.1 |
| ACLs de la app | `ir.model.access.csv` + `ir_rules.xml` | `ir.access.csv` (operation + domain) | `account*` [C/E] | ver [core.md](core.md) §2.1/§4 |

## Módulos más movidos (archivos cambiados, diff git)

| Community | Archivos | Enterprise | Archivos |
|---|---:|---|---:|
| `account` | 469 | `account_reports` | 401 |
| `account_edi_ubl_cii` | 151 | `account_accountant` | 197 |
| `account_payment` | 91 | `account_online_synchronization` | 120 |
| `account_peppol` | 91 | `account_asset` | 115 |
| `account_check_printing` | 79 | `account_followup` | 109 |

> Top 5 de cada repo sobre paths `account*`; ver `04-diff-codigo.md` para el
> detalle de la medición.

## Puntos de entrada en código

- `addons/account/models/account_account.py` — parent accounts (`parent_id` :133).
- `addons/account/models/account_move.py`, `account_payment.py`.
- Enterprise: `account_reports/`, `account_accountant/`, `account_asset/`,
  `account_online_synchronization/` (top movidos).
- Scripts: `odoo/upgrade_code/19.3-00-account-groups.py`,
  `19.3-00-account-report-foldable.py`.
- Otros del release notes a ubicar (no verificados en este barrido): bank
  consistency, CTA, etc. → `03-por-aplicacion.md#accounting`.

## Fuentes

`03-por-aplicacion.md#accounting` · [core.md](core.md) · anexo campos base+mail.
