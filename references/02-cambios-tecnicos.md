# Odoo 19 → 20 — Cambios técnicos (verificado en código)

> **Estado:** 🟢 v1.0 (2026-12-29) — los ítems de la sección *Technical* (y tres
> transversales de *General*) contrastados contra las copias locales de código.
>
> **Fuentes:**
> - [OFICIAL] release notes Odoo 20, secciones **Technical** y **General**.
> - [CÓDIGO] Community 19.0 (`origin/19.0-at-release` · `ed0fa206`) vs 20.0
>   (`7434faa9`); Enterprise 19.0 (`50ced660`) vs 20.0 (`bcc773a9`). Refs y
>   fechas de comparación: `04-diff-codigo.md`.
> - [GitHub] commits de `odoo/odoo` consultados por API para explicar cambios
>   (se cita el sha corto).
>
> Las comparaciones son entre los árboles de trabajo a esos refs, no entre tags
> de release.
>
> **Edición:** todo lo verificado en esta página pertenece a módulos **Community**
> (`base`, `mail`, `web`, `mail_tracking`). La única comprobación sobre Enterprise
> fue `enterprise/mail_mobile` en el ítem de push notifications.

## Resumen

| Ítem de la release notes | Resultado |
|---|---|
| Mail: in-body tracking | ✅ Confirmado |
| Many-to-one field improvements | 🟡 Parcial: hay cambios reales, pero no uno que corresponda a la frase completa |
| Push notifications (Firebase → in-house) | ⚠️ No verificado en el código local |
| Track source of postings | ✅ Confirmado — pero en `mail.message`, no en `mail.mail` |
| Tracking user group changes | ✅ Confirmado |
| Simplified access rights (General) | ✅ Confirmado — cambio mayor de modelo de permisos |
| Material Symbols (General) | ✅ Confirmado |
| Offline mode (General) | ✅ Confirmado |

---

## 1. Mail: in-body tracking — ✅ confirmado

**Nota:** *"Tracking values have been removed; the tracking message is now
generated on the fly. All features linked to tracking values (burndown charts,
stage duration, etc.) have been updated. Admins who still need tracking values
can install a dedicated module."*

**En 19 — el modelo estaba en `mail`:**

- `addons/mail/models/mail_tracking_value.py` define `mail.tracking.value`.
- `mail.message` tiene `tracking_value_ids` (One2many):
  `19/odoo/addons/mail/models/mail_message.py:180`.
- El chatter formatea los valores guardados al renderizar:
  `19/odoo/addons/mail/models/mail_thread.py:3671-3681` (busca
  `mail.tracking.value` por `mail_message_id`).

**En 20 — el tracking se genera al vuelo en el cuerpo del mensaje:**

- El modelo salió del módulo `mail`: `mail.tracking.value` ahora vive en el
  módulo nuevo **`mail_tracking`** ("Discuss Tracking"):
  `odoo/addons/mail_tracking/models/mail_tracking_value.py:5`
  (`_name = 'mail.tracking.value'`). Además `mail_tracking` agrega el campo
  `tracking_value_ids` a `mail.message`:
  `odoo/addons/mail_tracking/models/mail_message.py:26`.
- `odoo/addons/mail/models/mail_thread.py:3144` →
  `_message_compute_body_with_trackings()`: al crear el mensaje se arma el HTML
  de tracking con el template `mail.mail_tracking_template`
  (`odoo/addons/mail/data/mail_templates_chatter.xml:80`) y se **appendea al
  body** con `append_content_to_html`. No queda un modelo con valores
  guardados en `mail` (los guarda `mail_tracking` si se instala).
- Módulos relacionados nuevos: `mail_tracking_mass_mailing` (`source_mailing_id`)
  y `mail_tracking_sms` (`source_sms_template_id`).
- Detalle del modelo movido: la versión 20 de `mail.tracking.value` ya no tiene
  `currency_id` (presente en 19); el resto de la estructura es similar.

**Conclusión:** la mecánica del aviso está confirmada. El "módulo dedicado" es
`mail_tracking` (instalable; su manifest no declara `auto_install`). *Impacto:*
código propio que leía `mail.tracking.value` o `tracking_value_ids` deja de
encontrar el modelo sin ese módulo.

## 2. Many-to-one field improvements — 🟡 parcial

**Nota:** *"Many-to-one fields are now synced with the backend, and
adding/removing values has been improved, even with large lists."* (así, en la
sección Technical).

**Qué hay sobre el tema en el código 20 (y no en 19):**

- `addons/web/static/src/views/fields/many2one/many2one.js`: migración de props
  a Owl 3 (`useProps(many2OneProps)`) y props nuevas:
  `preventMemoization`, `willOpenRecordInDialog` y `onRecordSaved`.
  En `extractData` los defaults son `willOpenRecordInDialog: () =>
  fieldProps.record.save()` y `onRecordSaved: () => fieldProps.record.load()`:
  antes de abrir el diálogo se guarda el registro y al cerrar se recarga.
  En 19 el `onRecordSaved` del diálogo hacía un `orm.read(...)` puntual de
  `display_name`; en 20 se reemplaza por `record.load()`.
- `addons/web/static/src/model/relational_model/static_list.js`: en 20 el
  `LINK` de `_applyCommands` valida ids con un `Set` (`currentIdsSet`,
  líneas 608, 709 y 722); en 19 se usaba `Array.includes()` (O(n) por búsqueda,
  O(n²) en listas grandes). Commit GitHub `f06e25ce` (2026-04-23):
  *"[PERF] web: improve performance of _applyCommands for large x2many
  datasets"* (reemplaza includes por Set; caso real de 20k+ registros).
- Offline (sección 8): el `OfflinePlugin` nuevo de 20 agrega caché de `many2x`
  (`searchMany2XRecords` / `readMany2XRecords`, `offline_plugin.js:306,323`)
  usado por `relational_utils.js` y `static_list.js` cuando no hay conexión.
  Commits `8847084c` (2026-03-17) *"enable many2x fields when offline"* y
  `81025625` (2026-04-14) *"autopopulate many2x offline cache from field
  values"*.
- `preventMemoization` viene del commit `160d4a6a` (2026-02-10) *"Allow to skip
  search optimization on Many2XAutocomplete"*.

**Conclusión:** los cambios existen pero son un conjunto (migración OWL,
rendimiento de x2many, soporte offline); no hay un commit único que coincida
con "synced with the backend". Se deja como parcial.

## 3. Push notifications — ⚠️ no verificado en código local

**Nota:** *"Push notifications are no longer handled by Firebase but rather by
in-house Odoo push tools."*

**Lo que se encontró:**

- `mail.push` / `mail.push.device` y `mail/tools/web_push.py` existen en 19 y
  20; el flujo web push es igual (VAPID; `web_push.py` sin diferencias).
- `firebase` en el código comunitario: en 19 aparece en un solo archivo (un test:
  `website_sale/tests/test_website_sale_mail.py:37`, referido a la config
  `mail_mobile.disable_redirect_firebase_dynamic_link`); en 20 aparece en 3
  tests (`website_sale/tests/test_mail.py`, `test_mail/tests/test_message_post.py`,
  `test_mail_full/tests/test_mail_thread_internals.py`), mismo contexto.
- Enterprise: `mail_mobile` sigue mencionando *"Google Firebase Cloud
  Messaging (FCM)"* en el docstring de `_notify_by_ocn_prepare_payload`
  (`enterprise/mail_mobile/models/mail_thread.py:105`) y mantiene el redirect
  con `disable_redirect_firebase_dynamic_link`. El envío sigue pasando por
  `iap_jsonrpc(endpoint + '/iap/ocn/send')`.
- La diferencia 19→20 en `mail_mobile` es una refactorización (se eliminan los
  `msg_vals`), no el reemplazo de Firebase.

**Conclusión:** no se pudo verificar en las copias locales; el cambio puede ser
del lado del servicio (OCN/app móvil/Odoo SaaS) o una simplificación de la nota.
No hay en el repo comunitario un "in-house push" nuevo que reemplace al web
push VAPID.

## 4. Track source of postings — ✅ confirmado (con corrección)

**Nota:** *"Mail.mail records now specify the source of their content to ease
auditing."*

**En código 20** (todo vive en el módulo nuevo `mail_tracking` y derivados,
no en `mail.mail` como dice la nota):

- `mail.message` gana `source_template_id` (→ `mail.template`) y
  `source_view_id` (→ `ir.ui.view`, `domain=[('technical_usage', '=',
  'mail_post_source')]`): `odoo/addons/mail_tracking/models/mail_message.py:16-24`.
- El composer propaga la fuente al mensaje:
  `odoo/addons/mail_tracking/wizard/mail_compose_message.py:7-18`
  (`source_template_id = template_id`, `source_view_id`).
- `mail_tracking_mass_mailing` agrega `source_mailing_id`;
  `mail_tracking_sms` agrega `source_sms_template_id` (ambos en `mail.message`).
- `mail.thread` 20 acepta esos campos al crear/loguear mensajes
  (`odoo/addons/mail_tracking/models/mail_thread.py:13-16`).
- En 19 no existen `source_template_id` ni `source_view_id` (búsqueda sin
  resultados).

**Conclusión:** confirmado, con la salvedad que los campos están en
`mail.message` (no en `mail.mail`). Impacto: auditar de dónde salió un mensaje
requiere el módulo `mail_tracking`.

## 5. Tracking user group changes — ✅ confirmado

**Nota:** *"User group changes are now logged in the user's chatter as well as
in the console logs."*

**En 20:**

- Base: `res.users.write()` detecta `group_ids` en `vals` y llama a
  `_log_group_changes` (`base/models/res_users.py:703`); la función
  (`:886`) hace `_logger.info("Group change: user %d with IP %s changed groups
  of user %d ...")`.
- También desde `res.groups`: `base/models/res_groups.py:243-258` calcula
  added/removed por usuario al editar grupos.
- Mail: `addons/mail/models/res_users.py:290` sobreescribe
  `_log_group_changes` y además renderiza `mail.group_change_template`
  (`:303`, template en `mail/data/mail_templates_chatter.xml:87`) y postea al
  chatter con `_message_log_batch(... message_type='tracking')` (`:308`).
- En 19: no existe `_log_group_changes` en `base` ni en `mail` (0 menciones).

## 6. Simplified access rights — ✅ confirmado (cambio mayor)

**Nota (General):** *"Access rights have been simplified by removing record
rules and adding a domain directly at the access right level to determine which
records the access right applies to."*

**En 19 — dos modelos separados:**

- `ir.model.access` (`base/models/ir_model.py:2031`) con `perm_read`,
  `perm_write`, `perm_create`, `perm_unlink` (booleanos, :2040-2043).
- `ir.rule` (`base/models/ir_rule.py:16`) con `domain_force` (:26) y `groups`
  M2M.

**En 20 — un solo modelo `ir.access`:**

- `odoo/odoo/addons/base/models/ir_access.py:66` (`_name = 'ir.access'`):
  `model_id`, `group_id`, `operation` (subconjunto de `crud`, definido en
  `CRUD_SELECTION` :15-31), `domain` (:79) y `kind` (:83) que se computa
  `restriction` si **no** hay `group_id` y `permission` si hay grupo
  (`_compute_kind`, :128-134). `active`, `for_read/write/create/unlink`
  (computados desde `operation`), `note`.
- En 20 **desaparecieron** los archivos `ir_model.py` con `ir.model.access` y
  `ir_rule.py` (no existe en `base/models`).
- Los archivos de seguridad de los módulos se renombran: p.ej.
  `addons/sale/security/` pasa de `ir.model.access.csv` + `ir_rules.xml` (19)
  a un único **`ir.access.csv`** (20) con columnas:
  `id,name,model_id,group_id/id,operation,domain`. Ejemplo de dominio en el CSV
  de `sale`: `account_invoice_send_single_rule_see_personal,...`
  (dominio con `move_id.move_type` etc.). En `base/security`, 19 tenía
  `ir.model.access.csv` + `base_security.xml`; 20 tiene `ir.access.csv` +
  `base_groups.xml`.

**Conclusión:** confirmado y es el cambio técnico más invasivo para módulos
propios: ACLs y reglas se expresan ahora en `ir.access` (operación + dominio en
el mismo registro), cambia el formato de los CSV y las referencias a los modelos
`ir.model.access` / `ir.rule`.

## 7. Material Symbols — ✅ confirmado

**Nota (General):** *"Font Awesome icons have been replaced by Material
Symbols icons."*

- 19: `web/static/src/libs/fontawesome/css/font-awesome.css` + webfonts;
  `web/static/src/scss/fontawesome_overridden.scss`.
- 20: `web/static/src/libs/fontawesome/` ya no tiene la CSS (sólo la fuente
  `.ttf`); aparece `web/static/src/libs/materialsymbols/` con
  `material_symbols_outlined.css`, `material_symbols_rounded.css`,
  `material_symbols_sharp.css`, `.woff2` subsets y
  `material_symbols_backend.woff`.
- `web/static/src/webclient/icons.scss:8` define
  `$ms-font-family: 'Material Symbols Outlined'`; el SCSS overridden de
  FontAwesome no existe en 20.

## 8. Offline mode — ✅ confirmado

**Nota (General):** crear/editar/archivar/desarchivar/borrar registros sin
conexión, y ejecutar búsquedas previas offline.

- En 19 sólo hay un `offline_fail_to_fetch_error_handler.js` en `webclient/errors`.
- En 20 es un subsistema nuevo:
  - `web/static/src/core/offline/offline_plugin.js` (522 líneas): `IndexedDB`
    llamada `"offline"` (:54), tablas `orm-to-sync` (:45) y `many2x_*` (:46);
    `isOffline`, `syncingORM`, cola de llamadas ORM a sincronizar; encripta con
    `session.browser_cache_secret`.
  - `web/static/src/webclient/offline_systray/` (indicador en la UI) y
    `search_bar/offline_search_bar.{js,xml}`.
  - Archivos offline de estilos (`core/offline/offline.{scss,error.js}`).

---

## Reproducir esta verificación

```bash
# $ODOO = clone local de odoo/odoo con los refs origin/19.0-at-release y 20.0
# 1) mail tracking
git -C "$ODOO" ls-tree --name-only origin/19.0-at-release addons/mail/models | grep -i track
git -C "$ODOO" ls-tree --name-only 20.0 addons/mail/models | grep -i track
git -C "$ODOO" ls-tree --name-only 20.0 addons/mail_tracking
git -C "$ODOO" grep -n "def _message_compute_body_with_trackings" 20.0 -- addons/mail/models/mail_thread.py
git -C "$ODOO" grep -n "mail_tracking_template" 20.0 -- addons/mail/data/mail_templates_chatter.xml

# 2) access rights
git -C "$ODOO" ls-tree --name-only origin/19.0-at-release odoo/addons/base/models | grep -E 'ir_rule|ir_access'
git -C "$ODOO" ls-tree --name-only 20.0 odoo/addons/base/models | grep -E 'ir_rule|ir_access'
git -C "$ODOO" show 20.0:addons/sale/security/ir.access.csv | head -1

# 3) group changes
git -C "$ODOO" grep -n "_log_group_changes" 20.0 -- odoo/addons/base/models/res_users.py addons/mail/models/res_users.py

# 4) icons
git -C "$ODOO" ls-tree --name-only 20.0 addons/web/static/src/libs/materialsymbols
# 5) offline
git -C "$ODOO" ls-tree --name-only 20.0 addons/web/static/src/core/offline
```

## Cómo se investigó (nota metodológica)

- Se comparó archivo por archivo entre los dos árboles con `diff`, `ls` y
  `grep` acotados por path/ref (evitar scans amplios sobre todo `addons/`).
- Algunos commits se identificaron con la API pública de GitHub (`search/commits`,
  `repos/.../commits?path=...`) para no adivinar el "por qué" de un cambio.
- Pendientes de esta página: nada bloqueante; los ítems dudosos (2 y 3) quedan
  marcados como parciales para no afirmar más de lo verificado.
