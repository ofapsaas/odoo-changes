# Odoo 19 → 20 — Detalle por aplicación

> **Estado:** 🟡 v0.3 (2026-12-29) — completas las 4 apps pedidas:
> **Accounting, Sales, Website y Spreadsheet**, con marca de edición (Enterprise).
> El resto queda pendiente.
> **Fuente:** release notes oficiales Odoo 20 (secciones homónimas), captura cruda
> [Odoo 20 Release Notes](https://www.odoo.com/odoo-20-release-notes) (capturada 2026-12-28).
> Todo lo listado es **[OFICIAL]** salvo que se indique otra cosa.
> Las notas marcadas *"available from X.0"* vienen así en la fuente: **no son
> cambios de 20** (se listan igual porque aparecen en la página).
> Los párrafos de *"Impacto a revisar"* son lectura propia **[EXPERIENCIA]**.

---

## Edición: Community vs Enterprise

Referencias: tabla oficial **Compare Editions** de odoo.com
(https://www.odoo.com/page/editions, capturada 2026-12-29) y presencia de módulos
en los repos Community (`odoo/odoo`) y Enterprise (`odoo/enterprise`): 0 nombres
de módulo en común. **[E] = sólo Enterprise** (verificado).
Sin marca = no clasificado a nivel ítem. *Community* también está incluido en Enterprise.

| App (sección) | Community | Enterprise | Notas |
|---|---|---|---|
| **Accounting** | ✗ | ✓ | La tabla oficial marca *Accounting* ✗/✓; *Invoicing* es ✓/✓. La sección "Accounting" de las notas corresponde a la app Accounting. |
| **Sales** | ✓ | ✓ | Enterprise-only verificados: comisiones (`sale_commission`, OEEL-1), Lazada (`sale_lazada`), TikTok (`sale_tiktok`). |
| **Website** | ✓ | ✓ | Enterprise-only: AI Website Assistant y SEO con IA (`ai_website`; en Community no existe ningún módulo `ai*`). |
| **Spreadsheet** | ✓ (motor) | ✓ (app) | Motor `spreadsheet` y `spreadsheet_dashboard` en Community; la app editable es `spreadsheet_edition` (OEEL-1, `auto_install`). |

---

## Accounting

> **Edición:** **Enterprise** (app Accounting; ver cuadro de arriba). Items que
> también aplican a Invoicing pueden estar en Community.

### Impacto a revisar [EXPERIENCIA]

- **Bank consistency**: los asientos que impactan cuentas bancarias ahora deben
  originarse en transacciones bancarias. Cambia el flujo para cargas manuales e
  integraciones que crean asientos contra bancos.
- **Renombre de estados de pago**: "In Process" → "Paid" y "Paid" → "Reconciled".
  Revisar textos propios, traducciones, reportes y automatizaciones que usen esos
  estados. "Mark as Reconciled" se mueve al menú de acciones.
- **Parent accounts reemplazan a los account groups**; los códigos de cuenta pasan
  a ser opcionales.
- **Asset models → depreciation models** (se concentra la lógica de cálculo de
  amortización y la configuración en las cuentas de activo).
- Se elimina el ítem de menú independiente **Employee Expenses**; los gastos
  aprobados generan facturas en borrador en el diario de gastos por defecto.
- **CTA** (Cumulative Translation Adjustment) como línea auditable en balance, suma
  y saldo y libro mayor.

### IA y automatización

- **AI-powered financial insights** `[E]`: pedir al asistente IA insights sobre
  las finanzas de la empresa, basados únicamente en los datos contables de la base.
- **Bill line prediction**: al cargar una factura (a mano o por importación) Odoo
  sugiere producto, cuenta, impuesto, distribución analítica y vehículo según
  histórico + etiqueta. Los valores ya cargados se preservan.
- **Optimized data entry**: atajos de modelos de conciliación y agrupación
  (batching) de transacciones de extracto.
- **Run Auto Reconciliation**: reintentar manualmente la conciliación bancaria
  automática.

### Bancos y conciliación

- **Bank consistency**: todos los asientos que impactan cuentas bancarias deben
  originarse en transacciones bancarias; feedback de validación de extractos
  refinado para detectar y corregir desbalances.
- **Bank reconciliation summary report**: vista detallada de conciliados y no
  conciliados al cierre del período elegido.
- **Bank synchronization: Syncfy** como proveedor de sincronización bancaria
  (Latinoamérica).
- **Manual reconciliation en cualquier cuenta**; el check "Allow Reconciliation"
  pasa a llamarse **"Payment Reconciliation"** (habilita sugerir partidas abiertas
  en conciliación bancaria y define si se esperan asientos de diferencia de cambio).
- **Bill/invoice matching rules**: configurar tolerancia y orden de matching para
  la conciliación automática.
- **Prevent double payments in the payment wizard**: detecta pagos "Paid"
  pendientes, los deduce del monto adeudado y ordena pendientes por fecha.
- **Withholding tax on payment**: desglose "Amount Due" / "Withhold Due" /
  "Net Due" y opción para pagar sólo la retención, sólo el pago o el total.
- **Exchange entries**: ganancias/pérdidas de cambio consolidadas en una línea por
  factura, expandible para ver el detalle del cálculo.
- **Conversion rates**: se muestran claramente al registrar pagos en moneda
  extranjera.
- **Cash journal entry hashing**: hash de asientos al conciliar en diarios de caja.

### Facturación, pagos y facturas de proveedor

- **Intuitive payment status** (renombre de estados y "Mark as Reconciled" en el
  menú de acciones).
- **Customer invoice reminders**: enviar recordatorios manuales desde la lista o
  con el botón "Send"; los automáticos se habilitan en Ajustes de Contabilidad.
  El workflow (manual y automático) se simplificó.
- **Download invoice attachments**: ZIP desde la lista con todos los adjuntos
  generados de las facturas seleccionadas (PDF, XML, etc.).
- **Invoice email attachments**: al enviar por email se pueden adjuntar documentos
  de la app Documents (available from 19.0) o ya agregados al chatter.
- **Multiple invoice details**: el popup indica cómo se enviará cada factura
  cuando se mandan varias a la vez.
- **Reset to Draft** en cualquier vista lista (en lote).
- **Split items on invoices**: desde el smart button de asientos, seleccionar
  líneas y dividirlas (manejo de varias cantidades, creación de activos, repartir
  un importe entre cuentas).
- **Taxes in fiscal positions**: sólo se permiten impuestos de la posición fiscal;
  si un impuesto por defecto de producto/cuenta no pertenece, se elimina (aunque
  no haya reemplazo).
- **Pay bills from Odoo**: pago de facturas de proveedor (individual o lote) con
  una firma vía PISP.
- **PAIN version setting** pasa del diario al método de pago.
- **Peppol global location identifiers (GLN)**: agregar GLN a los contactos de
  entrega para Peppol (available from 17.0).
- **Purchase order matching** y **Intercompany purchase order matching**: auto
  complete de líneas de factura contra OC, resumen de lo matcheado, aviso si precio
  o cantidad difieren, posibilidad de desmachear; en intercompañía las facturas de
  proveedor sincronizadas se matchean automáticamente con las OC sincronizadas.
- **Proveedores**: "Professional percentage" también en recepciones de compras
  (available from 19.0).

### Estructura contable, activos e inventario

- **Parent accounts** reemplazan a los account groups; códigos de cuenta opcionales.
- **Simplification of asset models**: los asset models se reemplazan por
  **depreciation models** (lógica de cálculo del activo); configuración y
  seguimiento consolidados en las cuentas de activo.
- **Asset depreciation**: tasas y números flotantes permitidos al depreciar.
- **Annual report layout**: los reportes anuales usan el layout de documento de la
  compañía.
- **Multi-ledger consolidation**: los diarios pasan a estar incluidos (antes
  excluidos) en la consolidación multi-ledger.
- **Cumulative Translation Adjustment (CTA)** en balance, sumas y saldos y libro
  mayor.
- **Inventory valuation**: en contabilidad perpetua, asientos de devengo desde el
  reporte de cierre de valuación (Bills To Receive, Billed Not Received, Invoices
  To Be Issued, Invoiced Not Delivered) impactan directamente la cuenta de
  valuación (sin pasar por variación de stock).
- **Inventory valuation: COGS update**: si cambia el costo de un producto ya
  entregado/usado (landed cost, precio de factura distinto al de compra), se
  actualiza retroactivamente el valor de la entrega y el costo facturado.
- **Valuation without Inventory**: stock y valuación contable sin instalar
  Inventory.
- **Analytic distribution for write-offs** al conciliar.
- **Bill options display**: opciones (modelos de depreciación, vehículos, pagos
  diferidos) apiladas verticalmente bajo la cuenta.
- **Accounting Firms mode settings**: más flexibles.
- **Onboarding improvements**: onboarding de Contabilidad para configurar
  e-invoicing y impuestos.
- **Currency exchange rate providers**: Azerbaijan (19.0), Georgia (19.0),
  Kazakhstan (19.0), Saudi Central Bank, Uzbekistan (19.0).
- **New currency**: Caribbean Guilder (XCG) — default para Curaçao y Sint Maarten
  (available from 18.0).
- **Improved duplicate detection** de facturas: dos niveles de aviso, rojo (muy
  probable duplicado) y amarillo (potencial) — available from 19.0.

---

## Sales

> **Edición:** Community + Enterprise. Marcados `[E]` los ítems sólo Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Líneas sin producto**: por defecto las líneas de SO ya no requieren producto
  (se pueden crear por descripción); el setting **"Mandatory Product"** vuelve a
  exigirlo. Revisar flujos/validaciones que asumían producto obligatorio.
- **Márgenes editables en la línea** (recalcula el precio de venta) y **precio de
  variante editable**.
- **Comisiones**: por monto pagado y roll-up de managers.
- **Quotation templates**: ahora también se pueden tomar al crear el SO y guardar
  desde la acción "Save as template".
- Integraciones de marketplaces: **Lazada** y **TikTok** (available from 19.0).

### Comisiones y márgenes

- **Payment-based commissions** `[E]`: comisiones calculadas sobre el monto pagado.
- **Manager commissions** `[E]`: consolidar logros/objetivos de vendedores en las
  comisiones de managers y comisiones divididas.
- **Editable margins**: editar el margen directamente en la línea del SO (recalcula
  el precio de venta).
- **Editable product variant price**: editar el precio de venta de variantes.
- **Charge overages**: cobrar excesos de servicios prepagos desde el wizard de
  facturación.

### Documentos de venta, plantillas y UX

- **Dashboard** en la parte superior de la lista de cotizaciones y órdenes de venta.
- **Description-only sales order lines** + setting **"Mandatory Product"**.
- **Quotation sections**: actualizar cantidad y unidad de una sección actualiza los
  productos relacionados; descripciones multi-línea; guardar secciones como
  plantillas.
- **Quotation templates**: elegir plantilla al crear el SO; subsecciones y opciones
  ("Hide Price", "Hide Composition"); agregar productos con el catálogo; guardar
  cualquier SO como plantilla.
- **Sales order line numbering**: numerar líneas en el form, PDF y portal.
- **Sales order portal page** rediseñada.
- **Sales order email template**: incluye la referencia del cliente en asunto y cuerpo.
- **Product images** en órdenes de venta y PDFs.
- **Stacked fields on sales order lines**: Margin, Margin (%), Delivered (%), Tax
  Excl. y Tax Incl. apilados verticalmente en vez de en columnas.
- **Fixed prepayment amounts**: definir el prepago como monto fijo.
- **Mark orders as fully invoiced** para bloquear acciones posteriores.

### Precios, descuentos y promociones

- **Periodic pricing**: reglas de pricelist (incluidas recargos) por período o día
  de la semana.
- **Price rules per packaging type**: reglas de precio por tipo de empaque.
- **Fixed Price pricelists**: extra prices por valores de atributo se aplican
  encima de reglas "Fixed Price".
- **Pricelist report improvements**: agrupado por categoría de producto, campos
  "Product Reference" y "Barcode", filtro por fecha.
- **Loyalty point expiration**: fecha de vencimiento de puntos.
- **Single-use discount codes**: códigos de descuento de un solo uso por cliente.

### Ventas y fulfillment

- **Services & Material**: servicios y materiales a precio fijo y a costo para
  re-facturación.
- **Ship orders without Inventory**: emails de confirmación de envío y gestión de
  fulfillment sin instalar Inventory.
- **Sales order creation from purchase orders**: se usan datos de órdenes
  corregidas previamente.
- **Lazada / TikTok** `[E]`: integración con marketplaces para importar órdenes y
  remitos, y sincronizar inventario (available from 19.0).

---

## Website

> **Edición:** Community + Enterprise. Enterprise-only: AI Website Assistant y lo
> marcado con `[E]` (`ai_website`).

### Impacto a revisar [EXPERIENCIA]

- Es el bloque más grande después de Localizations: la IA pasa a ser parte del
  flujo diario del editor (crear páginas, formularios, menús, replicar una URL).
- Para sitios multi-idioma hay cambios concretos de URLs y de contenido por idioma.
- `llms.txt` es nuevo: decidir si se publica (requiere configurar el contenido).
- Datos estructurados por defecto en el HTML: revisar si conviene/existe ya algo
  equivalente y si ecualiza con SEO propio.

### AI Website Assistant `[E]`

- "Vibe code" del sitio: elegir/editar snippets, imágenes de Unsplash o generadas,
  traer contenido de la web.
- Crear **nuevas páginas**.
- Inspirarse en otros websites, usar registros de la base (productos, eventos),
  agregar elementos interactivos (contadores, toggles, tabs, animaciones).
- Crear/editar **webforms**.
- Modificar el **menú**: crear, renombrar, mover/anidar, reordenar, borrar.
- Opción **"Select Elements"** para decirle al asistente sobre qué bloque se comenta.
- Mejor creación de diseños originales y mayor diversidad de bloques.
- Darle una **URL** y pedirle replicar esa página en el sitio propio.
- **AI-generated content indicator**: los bloques generados o modificados por el
  asistente se marcan en el editor.

### SEO, indexación y búsqueda

- **SEO**: `srcset` adaptativo para móvil y refinamiento para evitar contenido
  duplicado en páginas paginadas; **usar IA para mejorar el SEO** de una página `[E]`.
- **Structured data** agregado por defecto al HTML (Google Rich Results).
- **`llms.txt`** desde Ajustes del sitio, para que los LLM entiendan el contenido.
- **Sitemap**: sólo URLs indexables 2XX y dentro de los límites de tamaño/URL de Google.
- **URLs con acentos**: normalización Unicode.
- **Search results**: nombre de página traducido en multi-idioma; resultados
  separados por categoría con nueva búsqueda difusa; **búsqueda por módulo**
  (todo el contenido o sólo en un módulo, p.ej. Productos, Eventos).
- **Redirections**: creación mejorada.
- **DOM elements**: clases en el `<body>` por página (p.ej.
  `o_website_sale_products` en categorías) para targetear con CSS.
- **Visitor tracking**: eficiencia mejorada.

### Contenido, bloques y editor

- Bloques: **Animated Number**, **Icon List**, iconos e Instagram como inner
  content, bloques dinámicos de Jobs y eLearning (developer mode), **Mega menu**
  (blocks/inner content + plantilla vacía), **Countdown snippets** mejorados,
  **Dynamic carousels** para todos los módulos, **Dynamic "Today" value** en
  campos de fecha de formularios.
- **Age verification popup**: popup para que el visitante verifique su edad;
  bloquea el acceso si no cumple la edad mínima.
- **Banners** sobre el header; **Blurred headers**; **Breadcrumbs** en páginas
  estáticas; **Card and column anchors**; cards: animación "on hover", card
  clickeable; **Carousel transition**; **Color palette preview**; **CTRL+A** en
  una columna; **Connection shape color** contextual; **Dropzones y overlays**
  más modernos y discretos; **General shadow options** (secciones, cards, etc.);
  **Font weight
  selector**; **Link and button styling** desde Theme; **Fullscreen images**;
  **Vertical video**; **Block preview** móvil; **Repositioning text** sobre cover;
  **Countdown**; **Cookies**: botón "Close" y cualquier página como política de
  cookies; **Portal cards** personalizables; **Portal users: profile picture**;
  **Donation snippet** personalizable; **Partners page** (módulo nuevo
  `website_partnership`, con publish/unpublish en lote); **WhatsApp widget snippet**.
- **Form enhancements**: opción "no default value" para forzar selección; más
  diseño en checkbox de Términos y Condiciones; bordes por lado en Theme; posición
  de labels a nivel formulario; restricción de tipos de archivo a subir; límites
  de caracteres; límites de dominio de email; drag&drop de inner content entre
  campos para crear secciones/imágenes/títulos; editar formato de labels.
- **Property fields** en website forms (acciones "Create a Customer" y "Subscribe
  to Newsletter").
- **Translation**: opciones de campos selection en formularios de contacto; URLs
  de páginas estáticas traducibles por idioma; imágenes/videos/documentos
  distintos por idioma.
- **Website configuration wizard**: mejor lista de industrias y matching de
  sinónimos, opciones de posicionamiento con IA (p.ej. lujo vs eco) `[E]`, nuevos
  temas y mejores imágenes por defecto.
- **Theme layout and background options** aclaradas y unificadas.
- **Website editor UI/UX** mejorada; **Sidebar revamp** (colapsa grupos
  secundarios); **Events/Jobs/Blog** usan snippets estándar "Social Media" y
  "Share"; **Simplified inner content blocks**; **Social media links** uniformes.
- **Appointment page layout**: lista, cards o imágenes.
- **Google Tag Manager (GTM)**: configurar GA/GTM desde un único campo en Ajustes.
- **Link tracker: QR codes** para links de tracking.
- **Forum notifications** por respuestas puntuales.
- **Multiple websites: change default site** reordenando los sitios web.

---

## Spreadsheet

> **Edición:** motor y dashboards en Community (`spreadsheet`, `spreadsheet_dashboard`);
> app editable = Enterprise (`spreadsheet_edition`, OEEL-1).

### Impacto a revisar [EXPERIENCIA]

- Muchas funciones de planilla "clásica" (rangos con nombre, spill `#`,
  REGEXTEST/REGEXREPLACE, formato condicional por fecha/ranking) que acercan
  Spreadsheet a Excel/Sheets; a tener en cuenta para migrar dashboards.
- **"Lock sheets"** y **"Template access"** agregan gobierno sobre plantillas
  compartidas.
- **Disable automatic recalculation (F9)** y **reduced JSON file size**: cambios
  de comportamiento/rendimiento a verificar con archivos grandes.

### Charts, datasets y análisis

- **Bubble charts**, **Calendar charts**.
- **Charts**: anotaciones; sugerencias de gráfico con Data Analysis sobre columnas
  seleccionadas; colores de porciones de pie; mínimos y máximos de ejes X/Y.
- **Column statistics** desde el menú "Data".
- **Conditional formatting by date** y **Top/bottom ranking conditional formatting**.
- **Pivot tables**: agregar **Domain** a un pivot creado desde un rango; estilos
  desde el side panel; estilos específicos; expandir/colapsar todo en pivots
  dinámicos; vista anidada ↔ tabular en pivots dinámicos.
- **Global filters**: operadores por defecto; crear filtros globales desde las
  propiedades de un data source seleccionando el campo.
- **Calculated columns** en listas dinámicas; **List insertion** directa desde la
  planilla; **Property fields** de listas visibles incluidas al insertar la lista.
- **Print settings** de planilla/dashboard con preview en nueva ventana "Print Preview".
- **Data cleanup**: quitar data sources no usados.

### Fórmulas y edición

- **Named ranges** (etiquetas en celdas/rangos, usables en fórmulas).
- **New functions**: lookup (`CHOOSE`, `DROP`, `FORMULATEXT`, `TAKE`), estadísticas
  (`CHISQ.TEST`, `CONFIDENCE.NORM`, `F.TEST`, `GEOMEAN`, `HARMEAN`, `KURT`, `SKEW`,
  `TRIMMEAN`), texto (`ARRAYTOTEXT`).
- **Regex formulas**: `REGEXTEST` y `REGEXREPLACE`.
- **Spill range operator** `#` para referenciar el rango de una función spilled
  (p.ej. `SEQUENCE`) desde una celda.
- **Curly brackets** `{}` para arrays o como parser de fórmula custom.
- **Custom format** de fechas y números; **Scientific notation**.
- **Disable automatic recalculation** (recalcular manual con **F9**).
- **Cell value orientation**; **Sheet background colors**; **Zoom in/out**;
  **Lock sheets**.
- **Mobile**: pinch to zoom en la grilla.
- **Multiple selection on figures** (imágenes, charts, carousels) para mover a la
  vez o crear un carousel de charts.
- **Top menu navigation** con teclado (atajos, flechas, Enter, Escape).
- **Template access**: limitar visibilidad y acceso de plantillas a grupos.
- **Reduced JSON file size**: nueva estructura de fórmulas en los JSON descargados.

---

## Índice de secciones de la release notes (para las que faltan)

General · Technical · Industries · Accounting ✅ · Localizations · AI · Appointments ·
Appraisals · Attendances · Barcode · Blog · Calendar · Contacts · CRM · Dashboards ·
Discuss · Documents · eCommerce · eLearning · Email Marketing · Employees · ESG ·
Events · Expenses · Field Service · Fleet · Frontdesk · Helpdesk · Inventory ·
Knowledge · Live Chat · Maintenance · Manufacturing · Marketing Automation ·
Marketing Card · Online Payments · Payroll · Phone · Planning · PLM · Point of Sale ·
Project · Purchase · Quality · Recruitment · Referrals · Rental · Repairs ·
Sales ✅ · Shop Floor · Sign · Social Marketing · Spreadsheet ✅ · Studio ·
Subscriptions · Time Off · Timesheets · Website ✅ · WhatsApp

## Módulos nuevos relevantes (Community)

Mapeo módulo → función (tamaños y estructura en
[04-diff-codigo.md](04-diff-codigo.md); los 53 nuevos están listados allí):

- `mail_tracking`, `mail_tracking_mass_mailing`, `mail_tracking_sms` — tracking de
  mensajes y fuente de publicaciones (detalle técnico en `02-cambios-tecnicos.md`).
- `website_partnership` — **Partners page** en Website (publicar miembros/partners).
- `mysubscription` — página **My Subscription** del menú de usuario (General).
- `portal_discuss` — acceso a Discuss desde el portal.
- `printer` — base para impresoras externas (ePOS, ZPL).
- `purchase_alternative` (+ `_sale`, `_stock`) — comparación de alternativas en Purchase.
- `marketing_card_event` — Marketing Card para Events.
- `website_address_autocomplete` — autocompletado de direcciones en Website.
- `crm_sale_project` — crear proyecto desde una oportunidad de CRM.
- `sale_project_margin`, `website_sale_project` — puentes de margen/proyecto.
- `base_report_wkhtmltox`, `base_report_paper_muncher` — motores de reportes.
- `populate` — generador de datos sintéticos (pruebas).
- `account_payment_custom`, `account_payment_interco`, `mrp_delivery`,
  `pos_partner_autocomplete`, `pos_sale_delivery`, `pos_sale_stock`, ... — puentes/integraciones menores.

## Remociones/fusiones de apps que impactan al migrar ([OFICIAL], ya en 01)

- **Field Service** discontinuado → features en **Planning**.
- **Remote Work** fusionado en **Employees**.
- **Accounting**: se quita el menú "Employee Expenses".
- **eCommerce**: módulo de puntos de retiro Mondial Relay removido (vía Sendcloud).
- **Repairs**: se elimina el estado "Under Repair".
- **Nonprofit**: se elimina la funcionalidad de peticiones.
