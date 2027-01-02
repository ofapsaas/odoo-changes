# Detalle Odoo 19 → 20 — router

> **Para agentes:** este directorio es un **índice-guía** de cambios de código por
> aplicación. Leer el archivo del tema y no abrir más de lo necesario; `anexos/`
> sólo si la tabla no alcanza.
>
> **Baseline:** `origin/19.0-at-release` (`ed0fa206`, 2026-09-25) → `20.0`
> (`7434faa9`, 2026-09-25) · Community (salvo que diga Enterprise).
> **Convenciones:** `[E]` Enterprise-only · `[C]` Community · `[?]` no verificado ·
> tipo: `breaking` / `rename` / `new` / `deprecated`.
> **Dónde:** path relativo a la raíz del repo (`odoo/odoo` o enterprise); `:N` =
> línea en 20.0. En comandos: `$ODOO` = clone de odoo/odoo, `$ENT` = clone Enterprise.
> **Ante duda:** `git -C "$ODOO" grep -n "<symbol>" 20.0 -- addons`.

| Si buscás… | Archivo |
|---|---|
| ORM, API Python, campos base/mail, scripts `upgrade_code` | [core.md](core.md) |
| Accounting (`account*`) | [accounting.md](accounting.md) |
| Sales (`sale*`) | [sales.md](sales.md) |
| Website (`website*`) | [website.md](website.md) |
| Spreadsheet (`spreadsheet*`) | [spreadsheet.md](spreadsheet.md) |
| Funcional (release notes) de todas las apps + AI | [03-por-aplicacion.md](03-por-aplicacion.md) |
| Stats del diff, módulos nuevos/eliminados | [04-diff-codigo.md](04-diff-codigo.md) |

**Salidas crudas (no cargar de rutina):** `anexos/api-diff-core-19release-a-20.md`
(442 líneas) y `anexos/campos-base-mail-19release-a-20.md` (306 líneas).
