# Spreadsheet — detalle 19→20

> **Baseline:** 19.0@release `ed0fa206` → 20.0 `7434faa9` (2026-09-25) · v0.1 (2026-12-29)
> **Edición:** motor/base en **Community** (`addons/spreadsheet`) +
> **Enterprise** app editable (`spreadsheet_edition`, OEEL-1, `auto_install`).
> Funcional en [03-por-aplicacion.md#spreadsheet](03-por-aplicacion.md#spreadsheet).

## Dónde está el código (verificado)

| Pieza | Dónde |
|---|---|
| Motor de la planilla (JS: REGEXTEST, named ranges, lock sheets, etc.) | `addons/spreadsheet/static/src/o_spreadsheet/o_spreadsheet.js` |
| Dashboards Community | `addons/spreadsheet_dashboard/` |
| App editable Enterprise (`license OEEL-1`, `auto_install`) | `enterprise/spreadsheet_edition/__manifest__.py` (`depends: spreadsheet, mail, web_enterprise`) |
| Puentes Community | `spreadsheet_account`, `spreadsheet_dashboard_*` |

## Módulos más movidos (archivos cambiados, diff git)

| Community | Archivos | Enterprise | Archivos |
|---|---:|---|---:|
| `spreadsheet` | 231 | `spreadsheet_edition` | 269 |
| `spreadsheet_dashboard` | 122 | `spreadsheet_sale_management` | 75 |
| `spreadsheet_account` | 67 | `spreadsheet_dashboard_edition` | 72 |
| `spreadsheet_dashboard_sale` | 57 | `spreadsheet_dashboard_documents` | 69 |
| `spreadsheet_dashboard_im_livechat` | 56 | `spreadsheet_dashboard_sale_subscription` | 60 |

## Puntos de entrada en código

- `addons/spreadsheet/static/src/o_spreadsheet/o_spreadsheet.js` (motor).
- `addons/spreadsheet/models/` (spreadsheet, spreadsheet.mixin...), `views/`.
- `enterprise/spreadsheet_edition/`.
- Release notes (§Spreadsheet) lista las features nuevas → `03-por-aplicacion.md#spreadsheet`.

## Sin barrido aún

- Campos/modelos de la app y firma de funciones JS (el anexo API diff cubre el
  framework Python `odoo/`, no JS).

## Fuentes

`03-por-aplicacion.md#spreadsheet` · `04-diff-codigo.md`.
