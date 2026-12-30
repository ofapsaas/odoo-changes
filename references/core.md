# Core / framework — detalle Odoo 19 → 20 (API, ORM, campos)

> **Estado:** 🟡 v0.1 (2026-12-29) — archivo de **detalle** del framework
> (cargar sólo si se necesita; resumen general en [04-diff-codigo.md](04-diff-codigo.md);
> índice del detalle en [README.md](README.md)).
>
> **Base de comparación:** `origin/19.0-at-release` (`ed0fa206`, 2026-09-25 17:36 UTC)
> → `20.0` (`7434faa9`, 2026-09-25 20:51 UTC) en el repo Community (odoo/odoo).
>
> **Generado con:** `scripts/api_diff.py` (AST del framework `odoo/` sin
> `odoo/addons`) y `scripts/model_fields_diff.py` (barrido estático de campos
> en `odoo/addons/base/models` + `addons/mail/models`).
> **Anexos con las salidas completas:**
> [api-diff-core](anexos/api-diff-core-19release-a-20.md) ·
> [campos base+mail](anexos/campos-base-mail-19release-a-20.md).
>
> **Alcance:** Community únicamente (Enterprise ver 04 y `03`). Lectura estática:
> no reemplaza pruebas en runtime. Las firmas normalizadas del script omiten
> anotaciones.

## 1. Reorganización del paquete `odoo/` (framework) [CÓDIGO]

- `odoo/http.py` → **`odoo/http/`** (paquete: `dispatcher.py`, `routing_map.py`,
  `session.py`, `router.py`, `retrying.py`, `stream.py`, ...).
- **`odoo/osv/` eliminado** (en 19: `osv/expression.py`).
- `odoo/tools/safe_eval.py` → **`odoo/tools/safe_eval/`**.
- `odoo/tools/cache.py` → **`odoo/tools/cache/`**; `odoo/tools/query.py` → nuevo
  `odoo/orm/query.py`.
- `odoo/service/db.py` eliminado → las funciones de gestión de BD pasan a
  `odoo/modules/db.py` (`create`, `drop`, `dump`, `restore`, `duplicate`,
  `rename`, `list_dbs`, `exist`, `verify_admin_password`, ...).
- `odoo/tools/pdf/`: nuevos `incremental_writer.py`, `incremental_pdf_merge.py`,
  `constants.py`; se va `_pypdf2_1.py`.
- `odoo/tools/`: nuevos `binary.py`, `business_data.py`, `bank_account_number.py`,
  `partner_identifiers.py`, `partner_identifier_validation.py`.
- `odoo/cli/populate.py` + `odoo/tools/populate.py` se eliminan → la generación
  de datos pasa al addon `populate` (nuevo módulo Community); `odoo/cli/duplicate.py` nuevo.
- `odoo/upgrade_code/`: se agregan los scripts oficiales de migración 19.x → 20
  (ver §4).

## 2. API Python / ORM — métodos y firmas [CÓDIGO]

Resumen del AST (`odoo/` sin `odoo/addons`, sin tests): archivos `.py` 166 → 191;
43 archivos nuevos, 18 eliminados, 52 con cambios de API.
Funciones top-level: 62 agregadas / 24 eliminadas / 9 con firma cambiada.
Clases: 25 agregadas / 19 eliminadas / 21 con base cambiada.
Métodos de clase: 72 agregados / 66 eliminados / 43 con firma cambiada.

### 2.1 Accesos y seguridad

- Se eliminan del modelo: `BaseModel.check_access_rights(operation, raise_exception=True)`,
  `BaseModel.check_access_rule(operation)`, `BaseModel.check_field_access_rights(operation, field_names)`.
- Se agregan: `BaseModel.has_field_access(field, operation)` y
  `BaseModel.check_field_access(field, operation)`.
- Cambio de modelo de permisos: `ir.model.access` + `ir.rule` → `ir.access`
  (ver `02-cambios-tecnicos.md` §6 y script oficial `19.4-00-ir-access.py`).

### 2.2 ORM / transacción / registry

- `Registry.clear_cache(*cache_names)` se elimina → reemplazo
  `Transaction.invalidate_ormcache(cache_name='default')` (el script oficial
  `19.4-00-ormcache-on-transaction.py` reescribe `registry.clear_cache` →
  `transaction.invalidate_ormcache`).
- **`Transaction`** (odoo/orm/environments.py) gana métodos:
  `cache()`, `add_env(env)`, `envs()`, `lookup_env(...)`, `save_state()`,
  `restore_state()`, `merge_state()`, `compactify_envs()`,
  `invalidate_access_cache(model_name='')`, `clear_access_cache(model_name='')`,
  `will_change_registry()`, `committing()`, `rollbacking()`.
- `Environment.website()` nuevo.
- `Registry.init(db_name)` → `Registry.init(db_name, models_to_check)`;
  `Registry.new(...)`: `models_to_check` → `lock_wait=15` (firma cambiada).
- `odoo.modules.loading.load_modules(...)`: suma `cr` como 2.º argumento y quita
  `models_to_check`; `load_module_graph` pierde `models_to_check`;
  `reset_modules_state(db_name)` → `reset_modules_state(cr)`.
- **`BaseModel.read_group`**: `(domain, fields, groupby, offset=0, limit,
  orderby=False, lazy=True)` → **`(domain, groupby=(), aggregates=(), having=(),
  offset=0, limit, order)`**.
- `BaseModel.concat` y `BaseModel.union`: `(self, *args)` → `(self, it, /, *args)`.
- **`BaseModel.toggle_active()` se elimina** (usar `action_archive`/`write({'active': ...})`).
- `Field.traverse_related`, `Field.update_db_notnull`, `Field.update_db_related`
  se eliminan.
- `Many2many`/`One2many`/`_RelationalMulti`: se van `write_new` y `write_real`;
  aparecen `write_batch(...)` y `join(...)`.
- `Domain.optimize_dynamic(model)` y `Domain.is_condition(...)` nuevos;
  `Domain.optimize_full(model, search_domain)` cambia; `Domain.custom(..., optimize=None)`.

### 2.3 Fields / SQL — firmas cambiadas

| Método | 19.0 | 20.0 |
|---|---|---|
| `Field.to_sql` | `(self, model, alias)` | `(self, table)` |
| `Field.condition_to_sql` | `(self, field_expr, operator, value, model, alias, query)` | `(self, table, field_expr, operator, value)` |
| `Field.property_to_sql` | `(self, field_sql, property_name, model, alias, query)` | `(self, field_sql, property_name)` |
| `Field.convert_to_cache` (y subclases) | `(self, value, record, validate=True)` | `(self, value, records, validate=True)` |
| `Many2one.join` | `(self, model, alias, query)` | `(self, table, kind='LEFT JOIN')` |
| `Many2one.to_sql` | `(self, model, alias)` | `(self, table)` |

Nuevos: `Field.sql_column_type()`, `Field.stored_sql_column_type()`,
`Many2many.join(table, kind='LEFT JOIN', *, only_ids=False)`,
`One2many.join(table, kind='LEFT JOIN')`, `Many2many/One2many.write_batch(...)`.

`frozendict` pasa a ser realmente inmutable: se eliminan `clear()`, `pop()`,
`popitem()`, `setdefault()`, `update()`.

### 2.4 Funciones de `tools`/`modules` destacadas (agregadas)

- `odoo/tools/date_utils.py`: `all_timezones()`, `convert_timezone(utc_naive_datetime, tz_from, tz_to)`.
- `odoo/tools/sql.py`: `escape_like_value(to_escape)`, `format_query(query)`, `quoted_identifier(cr, name)`.
- `odoo/tools/mail.py`: `html_remove_links(body)`, `html_remove_xpath(body, xpath_expression)`,
  `lxml_remove_element_preserve_tail(element, tail_separator='\n')`, `text_url_replace(original_url, new_url, text)`;
  `append_content_to_html(..., add_line_breaks=True)` (nuevo parámetro).
- `odoo/tools/mimetypes.py`: detectores `is_pdf`, `is_png`, `is_jpg`, `is_gif`,
  `is_webp`, `is_svg`, `is_zip`, `is_docx`, `is_xlsx`, ... y `guess_mimetype`,
  `guess_file_mimetype`.
- `odoo/modules/db.py`: `create`, `drop`, `dump`, `restore`, `duplicate`, `rename`,
  `exist`, `list_dbs`, `verify_admin_password`, `verify_db_management_enabled`,
  `country_timezones`.
- `odoo/tools/misc.py`: `ReadonlyDict`, `diff_zip`, `find_circular_dependency`.
- `odoo/tools/translate.py`: `adapt_translated_field_value`, `get_iso_codes`,
  `get_translations_for_references`, `is_meaningful_term`, `mark_as_copy`.

(La lista completa, con archivo y firma, está en el anexo
[api-diff-core](anexos/api-diff-core-19release-a-20.md).)

## 3. Campos de modelo — agregados / eliminados (barrido base + mail) [CÓDIGO]

Metodología: AST estático sobre `odoo/addons/base/models` + `addons/mail/models`
(Community): 128 → 135 modelos, **98 campos "eliminados"** y **199 "agregados"**.
No es un detector de renames: incluye modelos movidos de módulo y
reorganizaciones. Salida completa:
[campos-base-mail](anexos/campos-base-mail-19release-a-20.md).

### 3.1 RENOMBRES/ELIMINACIONES VERIFICADAS

1. **`res.bank` desaparece como modelo** (en 20 no existe
   `_name = 'res.bank'`; `git grep "res.bank"` pasa de 51 archivos en 19 a 1 en
   20 —un script de migración—). Sus datos se mudan a **`res.partner.bank`**:
   - Renombres de campos en `res.partner.bank`:

     | 19.0 | 20.0 |
     |---|---|
     | `acc_type` | `account_type` |
     | `acc_number` | `account_number` |
     | `sanitized_acc_number` | `sanitized_account_number` |
     | `acc_holder_name` | `holder_name` |
     | `bank_id` (M2O a `res.bank`) | **se elimina**; quedan `bank_name` (Char) y `bank_bic` |
     | `state` / `country` (en `res.bank`) | `state_id` / `country_id` en `res.partner.bank` |
     | `bic` (en `res.bank`) | `bank_bic` (en `res.partner.bank`) |

   - El archivo `odoo/addons/base/models/res_bank.py` (19) es reemplazado por
     `odoo/addons/base/models/res_partner_bank.py` (20, nuevo).
   - Campos nuevos en `res.partner.bank`: `clearing_label_id`,
     `show_clearing_number`, `sequence`, `company_id`, `note`, `color`,
     `street`, `zip`, `city`.
2. **`ir.model.access` + `ir.rule` → `ir.access`**: desaparecen todos sus campos
   (`perm_read/write/create/unlink`, `domain_force`, `groups`, `model_access`,
   `rule_groups`, ...) y aparecen los de `ir.access` (`operation`, `domain`,
   `kind`, `for_read/write/create/unlink`, `active`, `group_id`, `model_id`).
   Detalle en `02` §6.
3. **`mail.tracking.value` se muda a `mail_tracking`**: sus campos salen del módulo
   `mail` (el barrido no escanea `mail_tracking`, por eso aparecen como
   eliminados); además pierde **`currency_id`**. `mail.message.tracking_value_ids`
   sólo existe con `mail_tracking` instalado.
4. **`mail.message.starred` / `starred_partner_ids`** → en 20 aparecen
   `pinned_at`, `bookmarked_partner_ids`, `is_bookmarked` (mensajes fijados:
   "Pin messages in the chatter").

### 3.2 Otros candidatos del barrido (sin interpretar; ver anexo)

- Eliminados destacados: `ir.actions.report.report_file`,
  `ir.actions.server.mail_post_method`, `ir.attachment.datas`,
  `ir.mail_server.max_email_size`, `ir.module.module.has_iap`,
  `res.users.rules_count`, `res.company.company_registry*`, `res.partner.company_type`,
  `mail.activity.chaining_type` / `triggered_next_type_id` / `next_activity_ids`,
  `discuss.channel.member.fetched_message_id`, etc.
- Agregados destacados: `clearing.label.*`, `discuss.category.*`,
  `discuss.call.history.*` (transcripts), `discuss.channel.can_join/can_leave/is_readonly`,
  `ir.access.*` (nuevo), `mail.tracking.value.*` (en `mail_tracking`), etc.

> Regla: antes de tratar un "eliminado" como rename, buscar el campo en TODO
> Community (`git grep`), porque puede haberse mudado de módulo.

## 4. Scripts oficiales de migración (`odoo/upgrade_code/`) nuevos en 20

Son la guía oficial de cambios que requieren ajuste de código o XML/CSV. El
directorio `odoo/upgrade_code/` pasa de 9 a 18 archivos; se agregan:

| Script | Qué migra |
|---|---|
| `19.1-00-t-call.py` | Semántica de `t-call` / `t-set` en QWeb (mueve/atributiza t-set alrededor de t-call) |
| `19.3-00-account-groups.py` | Account groups → parent accounts (para varias localizaciones de COA) |
| `19.3-00-account-report-foldable.py` | Cambios de `foldable` en reportes contables |
| `19.3-00-base64-in-xml.py` | XML: `type="base64"` → `type="bytes"` |
| `19.4-00-ir-access.py` | `ir.model.access` + `ir.rule` → `ir.access` (CSV/XML → `ir.access.csv`) |
| `19.4-00-ormcache-on-transaction.py` | `registry.clear_cache` → `transaction.invalidate_ormcache` |
| `19.5-00-tuple-rec_names_search.py` | `_rec_names_search = [...]` → tupla `(...)` |
| `owl3-migration.py` | OWL 2 → OWL 3: `useState`→`proxy`, `useRef`→`signal.ref`, `t-esc`→`t-out`, `t-ref`→signal, hooks (`useEnv`, `useSubEnv`, `useExternalListener`, `onWillRender`, ...), `t-portal`, etc. |

## 5. Reproducir

```bash
# $ODOO = clone local de odoo/odoo con los refs origin/19.0-at-release y 20.0
python3 scripts/api_diff.py "$ODOO" origin/19.0-at-release 20.0 \
    --prefix odoo --exclude odoo/addons --out /tmp/api_diff_core.md
python3 scripts/model_fields_diff.py "$ODOO" origin/19.0-at-release 20.0 \
    odoo/addons/base/models addons/mail/models > /tmp/fields_base_mail.md
```

## 6. Límites de esta versión

- Sólo Community (Enterprise: pendiente de un barrido equivalente).
- Los scripts AST no resuelven imports/dinamismo: es posible que aparezcan
  métodos "eliminados" que sólo cambiaron de archivo/clase.
- El barrido de campos cubre sólo `base` + `mail`; no es censo de todos los addons.
- El baseline de 19.0 es el commit del 2026-09-25 17:36 UTC (busqué por fecha en
  la rama 19.0). Si se quiere comparar contra el release histórico de 19.0, hay
  que repetir con el tag/commit de Sept 2025.
