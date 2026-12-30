# Sales — detalle 19→20

> **Baseline:** 19.0@release `ed0fa206` → 20.0 `7434faa9` (2026-09-25) · v0.1 (2026-12-29)
> **Edición:** Community + Enterprise. Funcional en
> [03-por-aplicacion.md#sales](03-por-aplicacion.md#sales).

## Enterprise-only verificados `[E]`

| Qué | Evidencia |
|---|---|
| Comisiones (`Payment-based`, `Manager commissions`) | módulo `enterprise/sale_commission/` (OEEL-1); p.ej. `model/commission_plan_achievement.py:16` (`amount_paid`), planes con targets de subordinados |
| Lazada / TikTok | módulos `enterprise/sale_lazada/`, `enterprise/sale_tiktok/` (no existen en Community) |
| Suscripciones / renting (app) | módulos enterprise `sale_subscription/`, `sale_renting/` (tabla Compare Editions: Subscriptions y Rental ✗ C / ✓ E) |

## Módulos más movidos (archivos cambiados, diff git)

| Community | Archivos | Enterprise | Archivos |
|---|---:|---|---:|
| `sale` | 275 | `sale_timesheet_enterprise` | 154 |
| `sale_timesheet` | 136 | `sale_subscription` | 151 |
| `sale_stock` | 131 | `sale_renting` | 134 |
| `sale_management` | 120 | `sale_commission` | 91 |
| `sale_project` | 112 | `sale_stock_renting` | 89 |

## Módulos nuevos de Community vinculados

`crm_sale_project`, `sale_project_margin`, `website_sale_project`,
`pos_sale_delivery`, `pos_sale_stock`, `purchase_alternative_sale`.

## Puntos de entrada en código

- `addons/sale/models/sale_order.py`, `sale_order_line.py`, `sale_management/`.
- ACLs de la app: `addons/sale/security/ir.access.csv` (formato nuevo; ver [core.md](core.md) §4).
- Enterprise: `sale_commission/`, `sale_subscription/`, `sale_renting/`,
  `sale_lazada/`, `sale_tiktok/`.
- Scripts: sin script `upgrade_code` específico de Sale.

## Sin barrido aún

- Campos de modelo: el barrido estático (core.md §3) es base+mail; Sale no está.
- Funcional no verificado en código: ver [03-por-aplicacion.md#sales](03-por-aplicacion.md#sales).

## Fuentes

`03-por-aplicacion.md#sales` · `02-cambios-tecnicos.md` · `04-diff-codigo.md`.
