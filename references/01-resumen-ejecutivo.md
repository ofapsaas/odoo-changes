# Odoo 19 → 20 — Resumen ejecutivo (v0.1)

> **Fuente:** [Odoo 20 Release Notes](https://www.odoo.com/odoo-20-release-notes)
> ("Released September 2026"), capturada 2026-12-28.
> Entre paréntesis va la sección de las release notes de donde sale cada bullet.
> No incluye entradas marcadas "available from 19.0" (ver nota al final).
> **Edición:** las features de IA (sección AI, AI Website Assistant, etc.), la app
> Accounting y la app editable Spreadsheet son **Enterprise**; el detalle y las
> marcas `[E]` están en [03-por-aplicacion.md](03-por-aplicacion.md) y la
> comparativa oficial: https://www.odoo.com/page/editions (capturada 2026-12-29).

## Los tres titulares de la página

La propia página abre con: *"automatizar cualquier proceso, diseñar tu website con
un prompt, tener tu propio experto contable disponible 24/7"*. Eso resume tres
frentes: **IA/agentes**, **Website con IA** y **Contabilidad con IA**.

## Lo más relevante, en una lectura

### 1. IA y agentes (la mayor expansión) — Enterprise

- Los agentes IA ahora pueden **crear y actualizar registros**, y ejecutarse desde
  **acciones automatizadas y programadas**; se auto-actualizan y muestran avatares
  según su rol (AI).
- **Conexión de la base a cualquier cosa vía MCP** (Model Context Protocol) (AI).
- Chats con archivos adjuntos, **voz** (dictar pedidos), **respuestas interactivas**
  (botones de confirmación/opciones), límite de tool calls con confirmación (AI).
- Los "Topics" pasan a llamarse **"skills"** (AI).
- **Todo feature de IA ahora requiere créditos IAP** (AI → "IAP credits required").
- Las conversaciones con agentes se guardan **30 días** desde el último mensaje (AI).

### 2. Website

- **AI Website Assistant ampliado**: crear páginas, editar menús, formularios,
  inspirarse en otros sitios, usar registros de la base, replicar una URL,
  imágenes de Unsplash o generadas (Website).
- **`llms.txt`**: generar el archivo para que los LLM entiendan el sitio (Website).
- SEO: `srcset` adaptativo para móvil, datos estructurados por defecto, mejoras de
  paginación, SEO con IA (Website).
- Aviso para sites con multi-idioma: URLs de páginas estáticas traducibles por
  idioma y contenidos distintos por idioma (Website).

### 3. Contabilidad — app Enterprise

- **AI-powered financial insights**: preguntar al asistente sobre las finanzas de
  la empresa usando los datos contables de la base (Accounting).
- **Consistencia bancaria**: los asientos que impactan cuentas bancarias ahora deben
  originarse en transacciones bancarias (Accounting → "Bank consistency").
- Replanteo de estados de pago: **"In Process" → "Paid"** y **"Paid" → "Reconciled"**;
  "Mark as Reconciled" pasa al menú de acciones (Accounting).
- **Línea CTA** (Cumulative Translation Adjustment) en balance, sumas y saldos y
  libro mayor (Accounting).
- Se elimina el ítem de menú "Employee Expenses": los gastos aprobados generan
  **facturas en borrador** en el diario de gastos por defecto (Accounting).

### 4. Cambios transversales que tocan a todos

- **Access rights simplificados**: se eliminan record rules y se agrega un dominio
  directamente en el access right (General → "Simplified access rights").
- **Modo offline**: crear/editar/archivar/desarchivar/borrar registros sin
  conexión, y re-ejecutar búsquedas previas (General → "Offline mode").
- **Material Symbols reemplaza a Font Awesome** (General → "Material Symbols").
- **Chatter**: filtro de conversación, fijar (pin) mensajes, ver destinatarios en CC (General).
- **Multi-registro drag & drop** en list y kanban; Gantt con selección y buffers;
  listas con colapsar/expandir grupos (Alt+click) (General).
- **Móvil**: swipe down → command palette, date picker en bottom sheet, formularios
  táctiles mejorados, login móvil nuevo (General/Mobile).
- **Traducción**: módulo "Translation Mode" (vía command palette), wizard de
  traducción, importación multi-idioma (Excel/CSV) y exportación por idioma (General).

### 5. Technical (para desarrolladores) — Community

- **Mail: in-body tracking** — se eliminan los tracking values y el mensaje de
  tracking se genera al vuelo; las features que dependían de ellos fueron
  actualizadas (quien los necesite, instala un módulo dedicado) (Technical).
- **Many-to-one**: sincronizados con el backend; agregar/quitar valores mejorado
  incluso con listas grandes (Technical).
- **Push notifications**: ya no vía Firebase, sino con herramientas propias de
  Odoo (Technical).
- `mail.mail` registra **la fuente del contenido** (auditoría) (Technical).
- Los cambios de **grupos de usuarios** se registran en el chatter del usuario y
  en los logs de consola (Technical).

### 6. Remociones y fusiones (impacto al migrar)

- **Field Service** discontinuado → sus features pasan a **Planning** (Field Service).
- **Remote Work** fusionado dentro de **Employees** (Employees).
- Ítem "Employee Expenses" removido (Accounting).
- "Módulo Mondial Relay" de eCommerce removido; sigue disponible vía **Sendcloud** (eCommerce).
- El estado **"Under Repair"** de Repairs se elimina (Repairs).
- La funcionalidad de **peticiones** de Nonprofit se elimina (Industries → Nonprofit).

### 7. Otras apps con movimiento fuerte (detalle en 03-por-aplicacion)

- **Spreadsheet**: uno de los bloques funcionales más extensos (charts, rangos con
  nombre, pivots dinámicos, REGEXTEST/REGEXREPLACE, zoom, etc.) (Spreadsheet).
- **Timesheets**: integración **ActivityWatch**, timer global, reglas del
  "Timesheet assistant" compartibles y umbrales (Timesheets).
- **Studio**: reordenar botones/tabs, etapas kanban desde el form, anchos de
  columna, nuevo editor de reportes (Studio).
- **Website/eCommerce**: muy extensa (ver Website y eCommerce).
- **Industries**: nuevos paquetes (p.ej. catering, community care, interior
  design, public institution, vineyard, beauty parlor) y renombres (Construction
  Builder → General Contractor; Construction Developer → Property Developer).

## No es novedad de 20 (ojo con las notas)

La página incluye aclaraciones "(available from 19.0)" (y 18.0/17.0) en varias
entradas: son features que ya venían de antes y **no cuentan como cambio 19→20**.
Ejemplos: "Import product variants" (19.0), "Improved duplicate detection" (19.0),
"Partner autocomplete" (17.0), varias de Localizations/Industries. Antes de listar
un cambio como de 20, verificar que no tenga esa marca.

## Verificación pendiente

- [ ] Contrastar los bullets *Technical* contra el código (`02-cambios-tecnicos.md`).
- [ ] Revisar qué hay detrás de "Simplified access rights" en el modelo de permisos.
- [ ] Enumerar los cambios *breaking* para addons propios (`05-migracion.md`).
