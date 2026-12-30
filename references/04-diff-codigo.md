# Odoo 19 → 20 — Diff de código

> **Estado:** 🟢 v1.0 (2026-12-29) — diff real entre ramas (git), módulos y
> estadísticas. El detalle por app está en [README.md](README.md)
> (router); el detalle de API/ORM/campos en [core.md](core.md).
>
> **Comparación principal (apples-to-apples):** 19.0 al 2026-09-25 17:36 UTC
> (`origin/19.0-at-release`, commit `ed0fa206`) contra 20.0 (`7434faa9`,
> 2026-09-25 20:51 UTC). Se eligió el commit de la rama 19.0 de esa fecha para
> comparar contra el 20.0 recién liberado.
>
> **También medido:** rama 19.0 al 2026-12-29 (`origin/19.0`, `72c6c404`) y
> Enterprise 19.0 (`50ced660`, 2026-09-25) → 20.0 (`bcc773a9`, 2026-09-25).
>
> **Clones:** se comparó con la rama 19.0 agregada al clone de Community
> (`git fetch origin 19.0` + commit `ed0fa206` de la fecha de release); Enterprise
> tiene historia completa y ramas 19.0/20.0.
> **Cobertura:** stats git y módulos; API/ORM/campos en `core.md`.

## Snapshots usados

| Uso | Repo | Ref · commit | Fecha |
|---|---|---|---|
| Community 19.0 @ release | `odoo/odoo` | `origin/19.0-at-release` · `ed0fa206` | 2026-09-25 17:36 UTC |
| Community 20.0 | `odoo/odoo` | `20.0` · `7434faa9` | 2026-09-25 20:51 UTC |
| Community 19.0 (tip) | `odoo/odoo` | `origin/19.0` · `72c6c404` | 2026-12-29 13:17 UTC |
| Enterprise 19.0 | `odoo/enterprise` | `origin/19.0` · `50ced660` | 2026-09-25 17:36 UTC |
| Enterprise 20.0 | `odoo/enterprise` | `20.0` · `bcc773a9` | 2026-09-25 11:24 UTC |

> Snapshot histórico (no usado para los números): `19.0` de 2026-02-03
> (`7a39185f`) y árbol Enterprise extraído de nov-2025.

## Diff git — Community (19.0@release → 20.0) [MEDIDO]

| Métrica | Valor |
|---|---:|
| Archivos cambiados | 45,038 |
| Inserciones / borrados | +7,764,116 / −8,566,485 |
| M / A / D (name-status) | 31,945 / 7,444 / 5,290 (+ ~260 renombres) |
| **Sin `i18n/`**: archivos | 21,938 |
| Sin `i18n/`: líneas | +1,244,807 / −836,082 |
| Framework `odoo/` (sin `odoo/addons`) | 166 archivos, +25,131 / −13,022 |

Top directorios por archivos cambiados (sin i18n): `addons/web` 1,643 ·
`addons/website` 1,324 · `addons/mail` 1,298 · `odoo/addons` 719 ·
`addons/point_of_sale` 669 · `addons/website_sale` 563 · `addons/html_editor` 517 ·
`addons/account` 401 · `addons/html_builder` 380 · `addons/mass_mailing` 344 ·
`addons/im_livechat` 339 · `addons/hr_holidays` 253.

Cuidado: `git diff` avisó que salteó detección exhaustiva de renombres
(`diff.renameLimit` bajo); los números de M/A/D no suman exacto por renombres
contados aparte.

## Diff git — Enterprise (19.0 → 20.0) [MEDIDO]

| Métrica | Valor |
|---|---:|
| Archivos cambiados | 47,908 |
| Inserciones / borrados | +6,689,982 / −4,653,402 |
| M / A / D (name-status) | 28,598 / 12,915 / 6,047 (+ ~300 renombres) |
| **Sin `i18n/`**: archivos | 19,454 |
| Sin `i18n/`: líneas | +896,416 / −467,080 |
| i18n | 28,454 archivos |

Top dirs por archivos: `voip` 544 · `ai` 462 · `l10n_be_hr_payroll` 458 ·
`hr_payroll` 402 · `account_reports` 401 · `web_studio` 365 · `documents` 351.

## Módulos Community (19.0@release → 20.0) [MEDIDO]

| | 19.0 | 20.0 |
|---|---:|---:|
| Directorios en `addons/` | 638 | 642 |
| Sólo en 20 (nuevos) | | 53 |
| Sólo en 19 (eliminados) | 49 | |

Comando (repo con ambas ramas):

```bash
cd "$ODOO"
comm -13 <(git ls-tree -d --name-only origin/19.0-at-release addons/ | sed 's#addons/##' | sort) \
         <(git ls-tree -d --name-only 20.0 addons/ | sed 's#addons/##' | sort)   # nuevos
comm -23 <(git ls-tree -d --name-only origin/19.0-at-release addons/ | sed 's#addons/##' | sort) \
         <(git ls-tree -d --name-only 20.0 addons/ | sed 's#addons/##' | sort)   # eliminados
```

### Módulos sólo en 20.0 (53)

```
account_payment_custom base_report_paper_muncher base_report_wkhtmltox crm_sale_project
fleet_maintenance hr_address_extended hr_calendar_google iot_webserial l10n_be_pos
l10n_eg_edi_pos l10n_es_website_sale l10n_eu_account_vies l10n_fr_payment
l10n_gr_edi_delivery_note l10n_id_pos_self_order_qris l10n_in_boe l10n_kr_sale l10n_mk
l10n_mm l10n_ph_invoice l10n_ph_sale l10n_pk_edi l10n_pk_edi_pos l10n_tw_edi_ecpay_sale
l10n_vn_edi_viettel_stock mail_tracking mail_tracking_mass_mailing mail_tracking_sms
marketing_card_event mrp_delivery mysubscription populate portal_discuss pos_bancontact_pay
pos_partner_autocomplete pos_sale_delivery pos_sale_stock pos_self_order_bancontact_pay
pos_self_order_event pos_self_order_sms pos_stock printer purchase_alternative
purchase_alternative_sale purchase_alternative_stock sale_project_margin test_populate
test_translation_mode test_utm website_address_autocomplete website_mass_mailing_event
website_partnership website_sale_project
```

### Módulos sólo en 19.0 (49)

```
account_add_gln account_peppol_advanced_fields account_peppol_response base_iban base_vat
delivery_mondialrelay delivery_stock_picking_batch hr_holidays_homeworking hr_homeworking
hr_homeworking_calendar hr_hourly_cost hr_org_chart hr_work_entry_holidays iot_base
iot_box_image l10n_cn_city l10n_dk_nemhandel l10n_dk_nemhandel_response l10n_dk_oioubl
l10n_ec_stock l10n_fr_hr_work_entry_holidays l10n_hu_edi_receive l10n_latam_base
l10n_lk_invoice l10n_pl_bank_verification l10n_ro_cpv_code l10n_ro_edi_stock_batch
l10n_sa_withholding_tax l10n_tr_nilvera l10n_tr_nilvera_base_vat l10n_tr_nilvera_edispatch
l10n_tr_nilvera_einvoice l10n_tr_nilvera_einvoice_extended l10n_uy_pos pos_restaurant_adyen
pos_restaurant_stripe pos_self_order_adyen pos_self_order_stripe pos_self_order_viva_com
purchase_requisition_sale stock_picking_batch transifex website_sale_autocomplete
website_sale_collect_wishlist website_sale_comparison website_sale_comparison_wishlist
website_sale_mondialrelay website_sale_stock_wishlist website_sale_wishlist
```

> Lectura preliminar (a verificar): varios "eliminados" parecen reorganizaciones
> (p. ej. `hr_homeworking*` / Remote Work → Employees; `base_iban`/`base_vat`), no
> necesariamente desaparición de la funcionalidad.

## Módulos Enterprise (19.0 → 20.0) [MEDIDO]

| | Enterprise 19 | Enterprise 20 |
|---|---:|---:|
| Directorios de módulo | 787 | 877 |
| Sólo en 20 (nuevos) | | 180 |
| Sólo en 19 (eliminados) | 90 | |

- **Solapamiento de nombres Community ∩ Enterprise (20): 0** (licencias LGPL vs OEEL-1).
- Nuevos (180) por prefijo: `l10n_` 50, `ai_` 37, `planning_` 13, `obox_` 12,
  `pos_` 8, `stock_` 6, `documents_` 6, `website_` 4, `spreadsheet_` 4, `sale_` 4,
  resto misceláneo. Ejemplos: `account_direct_debit`, `account_loans_extract`,
  `account_reports_spreadsheet`, `databases_auth`, `delivery_shipstation`,
  `helpdesk_planning_field_service`, `maintenance_enterprise`, `obox*`,
  `planning_field_service*`, `marketing_automation_loyalty`.
- Eliminados (90; muestra): `account_winbooks_import`, `ai_app`, `documents_fsm`,
  `esg_csrd*`, `esg_project`, `helpdesk_fsm*`, `hr_work_entry_*`, `industry_fsm*`,
  `l10n_*` (varios), `pos_blackbox_be`, `pos_urban_piper_*`, `voip_onsip`, etc.
  La familia `fsm` eliminada es coherente con Field Service → Planning.

```bash
cd "$ENT"
comm -13 <(git ls-tree -d --name-only origin/19.0 | sort) \
         <(git ls-tree -d --name-only 20.0 | sort)
comm -23 <(git ls-tree -d --name-only origin/19.0 | sort) \
         <(git ls-tree -d --name-only 20.0 | sort)
```

## Estructura de módulos nuevos relevantes (Community) [MEDIDO]

Tamaño = archivos `.py` / líneas de `.py` (sin i18n/tests discriminados); total incluye
i18n/static/tests. `manifest` = `name`/`summary` del `__manifest__.py`.

| Módulo | Name / summary | Depends | py/lines | total files |
|---|---|---|---:|---:|
| `mail_tracking` | Discuss Tracking — technical tracking de mensajes | mail | 11 / 475 | 64 |
| `mail_tracking_mass_mailing` | Mass Mailing Tracking | mail_tracking, mass_mailing | 7 / 58 | 9 |
| `mail_tracking_sms` | SMS Message Tracking | mail_tracking, sms | 7 / 61 | 9 |
| `portal_discuss` | Portal Discuss (acceso a Discuss desde portal) | mail, portal | 10 / 140 | 63 |
| `printer` | Printer — impresoras externas (ePOS, ZPL) | base | 10 / 392 | 75 |
| `purchase_alternative` | Purchase Alternative | purchase | 10 / 1,030 | 69 |
| `purchase_alternative_sale` | puente con Sale | purchase_alternative, sale_purchase | 6 / 95 | 55 |
| `purchase_alternative_stock` | puente con Stock | purchase_alternative, purchase_stock | 8 / 213 | 58 |
| `mysubscription` | My Subscription (backend) | base, web | 4 / 78 | 82 |
| `website_partnership` | Website Partnership — Partners page | partnership, website_partner | 7 / 192 | 65 |
| `marketing_card_event` | Marketing Card For Events | marketing_card, event | 8 / 222 | 59 |
| `website_address_autocomplete` | Website Address Autocomplete | website, google_address_autocomplete | 9 / 124 | 64 |
| `crm_sale_project` | CRM - Project (proyecto desde oportunidad) | sale_project, crm | 10 / 273 | 63 |
| `sale_project_margin` | Sales Margins in Projects (bridge) | sale_margin, sale_project | 4 / 48 | 56 |
| `website_sale_project` | Website Sale - Project (bridge) | website_sale, project | 4 / 73 | 55 |
| `base_report_wkhtmltox` | Report engine wkhtmltopdf/wkhtmltoimage | (base) | 6 / 576 | 55 |
| `base_report_paper_muncher` | Report engine Paper Muncher | base_setup | 7 / 711 | 59 |
| `populate` | Populate — datos sintéticos para pruebas | base | 30 / 5,320 | 83 |

Dónde se menciona funcionalmente: ver
[03-por-aplicacion.md](03-por-aplicacion.md#módulos-nuevos-relevantes-comunidad)
(Partners page, My Subscription, etc.).

## Cobertura y límites

- [x] `git diff --stat` real entre ramas (fetch 19.0 al repo 20.0 + `19.0-at-release`).
- [x] Altas/bajas en Enterprise (787→877; 180 nuevos / 90 eliminados).
- [x] APIs Python / ORM / campos → [core.md](core.md)
      (+ anexos con la salida completa en `anexos/`).
- [x] Archivos de detalle por app → `references/` (router en [README.md](README.md)).
- [ ] Vistas, QWeb, JS/OWL (`web/`) — más allá de lo que cubre `owl3-migration.py`.
- [x] Estructura de módulos nuevos relevantes (tabla de arriba).
- [ ] Barrido de campos de TODOS los addons (hoy: base + mail).
