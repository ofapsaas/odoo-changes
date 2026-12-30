# Website — detalle 19→20

> **Baseline:** 19.0@release `ed0fa206` → 20.0 `7434faa9` (2026-09-25) · v0.1 (2026-12-29)
> **Edición:** Community + Enterprise. Funcional en
> [03-por-aplicacion.md#website](03-por-aplicacion.md#website).

## Enterprise-only verificados `[E]`

| Qué | Evidencia |
|---|---|
| AI Website Assistant / SEO con IA / IA en config wizard | `enterprise/ai_website/` (no existe ningún módulo `ai*` en Community) |
| Versiones enterprise de website: renting, appointment, helpdesk, generator | módulos enterprise (`website_sale_renting`, `website_appointment`, ...) |

## Community: dónde está lo verificado

| Feature | Dónde |
|---|---|
| Age verification popup | `addons/website/views/snippets/s_age_verification_popup.xml` |
| `llms.txt` | `addons/website/models/website.py`, `models/res_config_settings.py` |
| Google Tag Manager | `addons/website/models/res_config_settings.py` |
| Partners page (módulo nuevo) | `addons/website_partnership/` |
| Autocomplete de direcciones (nuevo) | `addons/website_address_autocomplete/` |
| Website Sale → Project (nuevo) | `addons/website_sale_project/` |

## Módulos más movidos (archivos cambiados, diff git)

| Community | Archivos | Enterprise | Archivos |
|---|---:|---|---:|
| `website` | 1,373 | `website_sale_renting` | 120 |
| `website_sale` | 584 | `website_appointment` | 119 |
| `website_slides` | 222 | `website_helpdesk_livechat` | 97 |
| `website_blog` | 180 | `website_generator` | 83 |
| `website_sale_stock` | 139 | `website_sale_subscription` | 83 |

## Puntos de entrada en código

- `addons/website/models/website.py`, `res_config_settings.py`, `views/snippets/`.
- `addons/website_sale/`, `addons/website_blog/`, `addons/website_slides/`.
- Enterprise: `ai_website/`.
- ACLs de la app: formato `ir.access.csv` (ver [core.md](core.md) §4).

## Sin barrido aún

- Campos de modelo: barrido estático sólo base+mail.
- Funcional no verificado en código → `03-por-aplicacion.md#website`.

## Fuentes

`03-por-aplicacion.md#website` · `04-diff-codigo.md`.
