# Odoo 19 → 20 — Detalle por aplicación

> **Estado:** 🟢 v1.0 (2027-01-02) — **54 apps + AI transversal** completas
> (las 4 iniciales + tandas 1–5), con marca de edición por app e ítems `[E]`
> verificados. Fuera de este documento: General y Technical (en `01`/`02`) e
> Industries y Localizations (no son apps).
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
| **Inventory** | ✓ | ✓ | Barcode (`stock_barcode`) es Enterprise; ítems que lo requieren marcados `[E]`. |
| **Manufacturing** | ✓ | ✓ | Shop Floor y Barcode son Enterprise (Compare Editions); ítem Shop Floor marcado `[E]`. |
| **Purchase** | ✓ | ✓ | `vendor quality rate` depende de Quality (Enterprise, 0 módulos en Community). |
| **eCommerce** | ✓ | ✓ | IA (`ai_*`) y WhatsApp son Enterprise (no existen módulos en Community). |
| **Point of Sale** | ✓ | ✓ | `pos_self_order` y `payment_mercado_pago` existen en Community; delivery (UrbanPiper/GoFood/GrabFood) y WhatsApp sólo Enterprise. |
| **Project** | ✓ | ✓ | Capa Enterprise: grid, timer, reminders y validación de timesheets (Compare Editions). |
| **CRM** | ✓ | ✓ | "Upsells from lead" requiere Subscriptions (Enterprise). |
| **Helpdesk** | ✗ | ✓ | Sin módulo `helpdesk` en Community. |
| **Field Service** | ✗ | ✓ | App discontinuada; funciones integradas en Planning. |
| **Planning** | ✗ | ✓ | Sin módulo `planning` en Community; absorbe Field Service. |
| **Timesheets** | ✓ | ✓ | Timer y Timesheet assistant son capa Enterprise (Compare Editions). |
| **Time Off** | ✓ | ✓ | — |
| **Expenses** | ✓ | ✓ | — |
| **Documents** | ✗ | ✓ | Sin módulo `documents` en Community. |
| **Sign** | ✗ | ✓ | Sin módulo `sign` en Community. |
| **Discuss** | ✓ | ✓ | Estado "on a call" depende de Phone (Enterprise). |
| **Appointments** | ✗ | ✓ | Módulo `appointment` sólo Enterprise. |
| **Calendar** | ✓ | ✓ | Booking Pages integra Appointments (Enterprise). |
| **Email Marketing** | ✓ | ✓ | — |
| **Marketing Automation** | ✗ | ✓ | Sin módulo en Community. |
| **Events** | ✓ | ✓ | — |
| **Social Marketing** | ✗ | ✓ | `social_*` sólo Enterprise. |
| **WhatsApp** | ✗ | ✓ | Sin módulos `whatsapp*` en Community. |
| **Payroll** | ✗ | ✓ | Sin `hr_payroll` en Community. |
| **Recruitment** | ✓ | ✓ | — |
| **Employees** | ✓ | ✓ | Documentos firmados requieren Sign (Enterprise); simulación salarial, Payroll. |
| **Appraisals** | ✗ | ✓ | Módulo `hr_appraisal` sólo Enterprise. |
| **Attendances** | ✓ | ✓ | Gantt y biométricos (eSSL, Mantra) son Enterprise (`hr_attendance_gantt`, `hr_attendance_essl/mantra`). |
| **Online Payments** | ✓ | ✓ | Proveedores base en Community; algunos métodos/proveedores son Enterprise. |
| **Subscriptions** | ✗ | ✓ | Módulo `sale_subscription` sólo Enterprise. |
| **Studio** | ✗ | ✓ | `web_studio` sólo Enterprise. |
| **Phone** | ✗ | ✓ | Módulo `voip` sólo Enterprise. |
| **Live Chat** | ✓ | ✓ | `im_livechat` en Community. |
| **Barcode** | ✗ | ✓ | Módulos `stock_barcode*` sólo Enterprise. |
| **Blog** | ✓ | ✓ | — |
| **Contacts** | ✓ | ✓ | — |
| **Dashboards** | ✓ | ✓ | Motor `spreadsheet_dashboard` en Community. |
| **eLearning** | ✓ | ✓ | — |
| **ESG** | ✗ | ✓ | Compare Editions: ESG ✗ C / ✓ E. |
| **Fleet** | ✓ | ✓ | `fleet` en Community; "Driver assignment" sincroniza con Payroll (Enterprise). |
| **Frontdesk** | ✗ | ✓ | Módulos `frontdesk*` sólo Enterprise. |
| **Knowledge** | ✗ | ✓ | Módulo `knowledge` sólo Enterprise. |
| **Maintenance** | ✓ | ✓ | `maintenance` en Community. |
| **Marketing Card** | ✓ | ✓ | `marketing_card` y `marketing_card_event` en Community. |
| **PLM** | ✗ | ✓ | Compare Editions: PLM ✗ C / ✓ E. |
| **Quality** | ✗ | ✓ | Módulos `quality*` sólo Enterprise. |
| **Referrals** | ✗ | ✓ | Compare Editions: Referrals ✗ C / ✓ E. |
| **Rental** | ✗ | ✓ | Módulos `sale_renting*` sólo Enterprise. |
| **Repairs** | ✓ | ✓ | Módulo `repair` en Community. |
| **Shop Floor** | ✗ | ✓ | Compare Editions: Shopfloor ✗ C / ✓ E. |
| **AI** | ✗ | ✓ | Sin módulos `ai_*` en Community; requiere créditos IAP. |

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

## Inventory

> **Edición:** Community + Enterprise. Los ítems de Barcode requieren la app
> Barcode (`stock_barcode`, Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Devoluciones simplificadas**: desaparece el asistente de devoluciones y el
  proceso se simplifica; revisar flujos/documentación propios que lo invoquen.
- **Reposición**: "Order" y "Order to max" se unifican en "Order"; al reponer por
  adelantado (sin filtro "To reorder") la cantidad pedida pasa a ser
  `max − forecast`. Ajustar expectativas de compras o automatizaciones.
- **Lead time por compañía** y **flujos intercompañía**: validar escenarios
  multi-compañía (rutas de reaprovisionamiento, entregar desde depósito o pickup
  points de otra compañía).
- **HS codes y packagings por variante**: datos que pueden variar a nivel variante;
  revisar importaciones y reportes.
- **Ajustes de valoración** en nuevo menú (debug), con asientos automáticos en
  contabilidad perpetua.

### Flujos y multi-compañía

- **Allocation report**: asignar directamente desde el reporte de forecast y nuevo
  diseño del reporte de asignación.
- **Company-specific customer lead times**: lead time de cliente del producto
  distinto por compañía.
- **Intercompany flows**: rutas para reaprovisionar una compañía desde otra;
  entregar un pedido de venta desde el depósito (o pickup points) de otra compañía;
  costos de valoración trasladados correctamente entre compañías; actualizaciones
  de SO/PO vinculados (precio, cantidad, etc.) comunicadas a la otra compañía.
- **Location-specific push routes**: rutas push según destino específico (p. ej.
  ruta A si se recibe en `WH/Input/A`, ruta B si es `WH/Input/B`).
- **Landed costs for specific products**: costos de aterrizaje por producto dentro
  de un traslado.
- **Simplified returns**: se elimina el wizard de devoluciones; proceso simplificado.

### Inventario y valoración

- **Inventory at a past date**: date picker en el reporte de stock; conserva
  filtros y permite timestamp preciso.
- **Stock aging report**: disponible desde el pivot "Moves Analysis".
- **Inventory valuation adjustments**: nuevo menú "Valuation Adjustments" (debug)
  con ajustes de costo de producto y su impacto en valoración; en contabilidad
  perpetua crea asientos automáticamente.
- **Variant-specific HS codes**: códigos HS a nivel variante de producto.
- **Variant-specific packagings**: packagings distintos para variantes específicas.

### Reposición, trazabilidad y logística

- **Product replenishment**: "Order" + "Order to max" → un solo botón "Order";
  reposición anticipada = `max − forecast`.
- **Suggested stock levels for reordering rules**: mínimos y máximos sugeridos
  según historial de demanda, días de cobertura deseados y frecuencia de pedidos.
- **Traceability Report**: lote/serie aguas arriba y aguas abajo en un único
  reporte; ubicación final destacada, intermedias atenuadas.
- **Picking notifications**: suscripción a notificaciones por estado del traslado.
- **CMR document**: descarga del CMR (transporte internacional por carretera)
  precargado con datos del traslado.
- **Vendor purchase reference** en recepciones: identifica al proveedor sin abrir
  la orden de compra.
- **Sendcloud**: package reference en etiquetas compatibles; pickup points
  seleccionables desde SO/traslado y corregibles tras un pedido eCommerce.
- **ShipStation**: conector de envíos (costos, etiquetas y tracking).
- **Barcode** `[E]`: vista previa de instrucciones Barcode en el operation type;
  barcodes de packaging de producto; etiquetas de ubicación en formato ZPL.

---

## Manufacturing

> **Edición:** Community + Enterprise. Shop Floor y Barcode son Enterprise
> (Compare Editions).

### Impacto a revisar [EXPERIENCIA]

- **Flexible consumption** deja de ser opción: se elimina el setting y todas las
  MO usan consumo flexible por defecto (con o sin BoM).
- Cerrar MO **siempre genera lote/serie automáticamente**: revisar trazabilidad y
  unicidad.
- **MOs planificadas ASAP por defecto**; el orden en la lista define la prioridad.
- **"Produce" + "Produce All" → un solo "Produce"** en Manufacturing, Shop Floor
  y Barcode.
- Subcontratación: sin OC vinculada, el costo del subcontratista se asigna en la
  recepción según la pricelist del proveedor.
- **"Used In"** ahora muestra líneas de BoM componente: cambia el flujo de
  reemplazo de componentes.

### BoM y componentes

- **Bill of materials**: comparar BoMs por cantidades usadas; columnas Status y
  Availability del overview fusionadas; registrar costos extra en la BoM; ver y
  gestionar componentes y subensambles desde el form de BoM.
- **Component replacement**: "Used In" del producto muestra líneas de BoM
  componente; acción también disponible desde lista y form de BoM.
- **Flexible consumption** eliminado; consumo flexible por defecto en todas las MO.
- **Continuous production**: cantidades producidas en work orders; con "Continuous
  Production" en la BoM las operaciones siguientes arrancan cuando hay cantidad lista.

### Planificación y ejecución de MO

- **Backorder planning**: backorders de producciones planificadas se planifican
  automáticamente al crearse.
- **Manufacturing orders planned ASAP** por defecto; secuencia en la lista define
  prioridad.
- **MO Kanban** rediseñado: agrupado por semana, estado de componentes, work center
  activo, deadline y tiempo remanente; tiempo total remanente en todos los Group By.
- **Draft vs confirmed MOs**: el operation type "Manufacturing" elige si la procura
  crea MOs en borrador o confirmadas.
- **Reset MO to draft** para MOs validadas o canceladas.
- **Split manufacturing orders**: dividir MOs en curso para producir el resto después.
- **Produce button** único en Manufacturing, Shop Floor y Barcode.
- **Put in pack from MO**: si la MO tiene package destino, el producto final se
  agrega automáticamente al producir.
- **Work orders in blocked work centers**: se pueden procesar work orders en work
  centers bloqueados.
- **Visualize and confirm work orders** desde el Gantt de Work Order Planning,
  incluso con work orders en borrador.
- **Generate lots and serials when closing MOs**: siempre automático.
- **Lot/serial number transfers**: "Transfers" muestra delivery move lines en
  lugar del traslado completo.

### Costos y subcontratación

- **MO Cost**: costo provisional en curso y real al completar; en subcontratación
  de reposición contempla costos de componentes.
- **Subcontracting MO**: Component Status y MO overview también para producción
  subcontratada; pedir componentes faltantes desde ahí.
- **Subcontracting reception valuation**: sin OC vinculada, costo del subcontratista
  en la recepción según pricelist del proveedor.

### Reportes y vistas

- **Traceability report**: fechas de expiración.
- **Work and manufacturing order reporting** mejorado (métricas clave).
- **Work order views**: nuevo Kanban; Gantt con drag-and-drop, color coding y
  planificación por empleado; completadas visibles por defecto.
- **Work center overview** actualizado con links a work orders y planificación de
  mantenimiento.
- **To Replenish filter** en MO Overview.
- **Shop Floor demo sheet** `[E]`: hoja de prueba descargable para probar Barcode
  en Shop Floor.

---

## Purchase

> **Edición:** Community + Enterprise. `[E]`: ítems que dependen de Quality
> (Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Incoterm por defecto por proveedor**: se aplica automáticamente a todas las
  cotizaciones y OC del proveedor; revisar proveedores con Incoterm habitual.
- **Expected arrival date** editable desde la OC conservando la fecha original del
  proveedor: impacta el cálculo de on-time delivery.
- **Vendor quality rate** `[E]` depende de Quality: si no se usa la app, el dato
  no existe.

### Comparación y condiciones

- **Alternatives comparison** rediseñado para elegir mejor entre alternativas.
- **Default Incoterm per vendor**: en la ficha del proveedor, aplicado a todas sus
  cotizaciones y OC.
- **Product unit cost vs purchase unit cost**: al comprar en unidad/empaque distinto
  se muestra el costo en unidad de producto junto al de compra.
- **Purchase agreement structure**: secciones y notas en acuerdos/blanket orders.
- **Total amounts on purchase order sections**: totales en secciones y subsecciones.

### Plazos y seguimiento

- **Expected arrival date** editable en la OC conservando la fecha original.
- **Recompute Expected Arrival when deadline is in the past**: recalcular con un
  clic las fechas de llegada de productos pendientes.
- **End-customer address in portal**: dirección del cliente final visible en el
  portal de proveedores.
- **Vendor quality rate** `[E]`: desempeño de calidad del proveedor según checks
  de Quality.

---

## eCommerce

> **Edición:** Community + Enterprise. `[E]`: IA y WhatsApp (módulos `ai_*` y
> `whatsapp*` sólo existen en Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Inventario simplificado**: eCommerce puede operar sin la app Inventory (una
  sola cantidad on-hand, sin traslados). Cambia el modelo para tiendas que hoy
  instalan Inventory sólo por eCommerce.
- **Guest orders**: los contactos creados por pedidos de invitados quedan
  archivados por defecto; se desarchivan si el usuario crea cuenta.
- **Mondial Relay** (módulo propio de eCommerce) se elimina; sigue disponible vía
  Sendcloud.
- **Impuestos incluidos/excluidos a nivel pricelist** para convivir B2C y B2B en
  el mismo sitio: revisar pricelists de website.
- **Cantidad mínima** por producto y **publicación según stock**.

### IA y automatización

- **AI-assisted product editing** `[E]`: generar imágenes o cambiar nombre, precio
  o descripción del producto desde la página Shop.
- **Automated cross-sell suggestions**: accessories, optional y alternative
  generados automáticamente.
- **Automated review requests**: emails de reseña automáticos con delay configurable.
- **WhatsApp abandoned cart follow-up** `[E]`: seguimiento de carritos abandonados
  por WhatsApp.

### Catálogo y exhibición

- **Attribute filters**: excluye valores no relevantes para la página cargada.
- **External identifiers** en atributos (feeds y microdata).
- **Product features**: ribbons, comparison price, atributos e imágenes secundarias
  en bloques dinámicos.
- **Product variant thumbnails**: "Show Thumbnails" en atributos usa imagen de la
  variante.
- **Products grid building block** nuevo; **Dynamic product building block**
  rediseñado.
- **Range filter for attribute values**: slider de rango para atributos numéricos.
- **Ribbon filters**: "On Sale" e "In Stock".
- **Open attribute value on search**: buscar por valor de atributo abre el producto
  con ese valor seleccionado.
- **Product reference price** visible por defecto en todas las páginas.
- **Variant image management** centralizada en la pestaña eCommerce del producto.
- **Minimum product quantity** por producto.
- **Restrict packagings per website**; **Standalone categories** (ocultar categorías
  del Shop para armar secciones curadas); **Prevent sales by category** (mantiene
  el precio visible).
- **Stock-based product publishing**: publica/despublica automáticamente según stock.

### Checkout y ventas

- **Donations** integradas al carrito; donaciones recurrentes vía suscripciones.
- **Email gift card directly to recipient**: enviar gift card por email tras la compra.
- **Extra step granularity**: paso extra sólo si el carrito tiene categorías
  seleccionadas.
- **Guest orders: contact creation**: contactos archivados por defecto;
  desarchivar si el usuario crea cuenta.
- **Loyalty progress bar** en notificaciones y resumen del carrito.
- **Preferred delivery date**; **Pricelist selector** en todas las páginas.
- **Taxes included/excluded price display** a nivel pricelist (B2C y B2B juntos).
- **Pay Now button** editable y traducible en checkout.
- **Default journal for eCommerce orders**.
- **Order dashboard** con vista rápida de pedidos y estados.
- **Return management** desde el portal de cliente; **Withdrawal requests** en
  formularios de contacto.
- **Simplified inventory management**: opera sin app Inventory (on-hand único, sin
  traslados).
- **Location selector: country filter** en pickup points.
- **Gelato: variant images**: imagen de impresión por variante.
- **Google Analytics events**: cobertura GA4 y calidad de datos.
- **Mondial Relay handled via Sendcloud**: se retira el módulo propio de eCommerce.

---

## Point of Sale

> **Edición:** Community + Enterprise. `[E]`: plataformas de delivery
> (UrbanPiper, GoFood, GrabFood) y WhatsApp (módulos sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Niveles de acceso**: renombres + nuevo nivel "Supervised" muy restrictivo.
- **Cierre de sesión**: se genera una venta global y se eliminan asientos varios;
  los asientos de pago se generan automáticamente a la hora configurada sin
  cerrar sesión. Revisar cierres, contabilidad y conciliaciones.
- **Inventario simplificado**: POS puede operar sin la app Inventory.
- **Self-ordering**: cambios operativos (QR por pedido, notas, productos opcionales).

### Operación de caja

- **Employee access levels**: renombres + nuevo nivel "Supervised".
- **End of session**: venta global al cierre; payment journal entries automáticos
  a la hora configurada sin cerrar sesión.
- **Multiple currencies** en checkout del mismo POS.
- **Order search**: por número de factura o recibo en "Orders".
- **Simplified receipts**: subtotales e impuestos sin líneas de pedido.
- **Receipt printing**: tamaño de papel configurable en modo desarrollador.
- **Printer management**: varios printers por POS; elegir impresora al imprimir.
- **Label printing**: cualquier impresora de etiquetas vía USB proxy.
- **Print preparation tickets per product**: ticket por producto ("Split per product").
- **Service fees**: recargos por presets en pedidos y self-orders; visibles en facturas.
- **Expired product notification** al seleccionar productos vencidos.
- **Reorganizing products**: drag & drop en la interfaz del POS.
- **Snooze products**: productos temporalmente no disponibles en POS/self-ordering.

### Self-ordering y restaurantes

- **Self-ordering**: notas del cliente visibles en kitchen display; productos
  opcionales en móvil/kiosk; QR específico por pedido para ordenar y pagar después.
- **Booking Kanban and pivot views** para bookings.
- **Convert order lines into combos**: sugerencia de combos para simplificar mesas
  grandes.
- **GoFood** `[E]` y **GrabFood** `[E]`: órdenes y sync de menú (available from 19.0).
- **UrbanPiper** `[E]`: configuración desde POS; Didi Food, Enqueue, FoodZapp,
  InstaShop, Mandoob, RadYes, Smiles, Snoonu, Swiggy Bolt, Talabna, Zomato Express,
  Zyda.
- **Static QR code payment**: pagos con QR estático UPI.
- **Mercado Pago terminal**: QR terminal, refunds y cancelaciones vía Orders API;
  también para empresas chilenas.
- **WhatsApp and SMS self-order receipt**: recibo por WhatsApp `[E]` o SMS al
  finalizar un self-order.

### Inventario simplificado

- **Simplified inventory management**: POS sin app Inventory; cantidad on-hand
  única y sin traslados.

---

## Project

> **Edición:** Community + Enterprise. La capa Enterprise agrega grid, timer,
> reminders y validación de timesheets (Compare Editions).

### Impacto a revisar [EXPERIENCIA]

- **Profitability report** del dashboard de proyecto se elimina: pasa a reportes
  dedicados de presupuesto y márgenes reales/proyectados. Revisar enlaces,
  reportes propios o documentación que lo citen.
- **Collaborators separated from followers**: acceso al portal sin agregar como
  follower; cambia cómo se comparten proyectos con clientes.
- **Projects from opportunities** (módulo nuevo `crm_sale_project` en Community):
  crear proyecto desde una oportunidad de CRM.

### Colaboración y portal

- **Assign project roles**: asignar miembros del equipo a cada rol del proyecto.
- **Assign tasks to portal users**: asignar tareas a usuarios del portal que son
  followers del proyecto.
- **Collaborators separated from followers**: dar acceso al portal a proyectos sin
  agregar followers.
- **Task tracking in user portal**: los cambios del chatter de la tarea se ven en
  el portal de usuario.
- **Mobile: improved task header design**.

### Planificación y reportes

- **Printable task schedule**: imprimir cronograma de tareas desde el Gantt.
- **Profitability report** removido del dashboard; usar los nuevos reportes
  dedicados de budget, actual y projected margins.
- **Projects from opportunities**: crear proyectos desde oportunidades (`crm_sale_project`).

---

## CRM

> **Edición:** Community + Enterprise. `[E]`: "Upsells from lead" requiere
> Subscriptions (Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Lead generation** cambia de Clearbit a **Dun & Bradstreet**: revisar
  configuración, costos/planes y calidad de datos por país.
- **Hidden address info**: los datos de dirección se ocultan para fomentar la
  creación de un contacto; afecta formularios/flujos que los mostraban.
- **Lead distribution**: nuevas reglas de auto-asignación (rotación siempre, con
  límite, fuera de rotación).

### Pipeline y leads

- **Pipeline switcher**: cambiar entre pipelines de equipos con un dropdown.
- **Lead distribution**: auto-asignación de leads a miembros del equipo con reglas
  "Always in rotation", "In rotation with a limit" y "Out of rotation".
- **Lead generation**: más formas de generar leads; base **Dun & Bradstreet** en
  lugar de Clearbit (cobertura mundial y calidad).
- **Hidden address info**: dirección oculta para incentivar crear el contacto.

### Ventas desde el lead

- **Upsells from lead** `[E]`: ver suscripciones existentes del cliente desde el
  lead; crear upsells y cotizaciones de renovación desde las suscripciones y
  vincularlas automáticamente a la oportunidad/lead.

---

## Helpdesk

> **Edición:** **Enterprise** (Compare Editions; no hay módulo `helpdesk` en
> Community).

### Impacto a revisar [EXPERIENCIA]

- **Similar ticket detection** con IA: las respuestas sugeridas dependen de la
  capa Enterprise/IA y de la calidad de la base de tickets.
- **Reminder email before auto-closing**: nuevo aviso al cliente antes del cierre
  automático; revisar textos y expectativas de soporte.

### Tickets y soporte

- **Filter unanswered tickets**: filtrar tickets donde el último mensaje es del
  cliente.
- **Reminder email before auto-closing tickets**: aviso al cliente antes del
  cierre automático.
- **Similar ticket detection** `[E]` (IA): detectar tickets similares y sugerir
  respuestas al equipo.

---

## Field Service

> **Edición:** app **discontinuada** (Enterprise). Sus funcionalidades pasan a
> **Planning**.

### Impacto a revisar [EXPERIENCIA]

- Migrar configuraciones, reportes y accesos de Field Service a Planning; el
  detalle de cada función está en la sección [Planning](#planning).

---

## Planning

> **Edición:** **Enterprise** (Compare Editions; no hay módulo `planning` en
> Community).

### Impacto a revisar [EXPERIENCIA]

- **Planning absorbe Field Service**: auto plan con ubicaciones de cliente,
  equipos, ratings, mapa en vivo, ruteo, fees de viaje, worksheets, etc.
- **Worksheets** pasan de Studio fields a **property fields**: revisar plantillas
  y campos propios; hay que migrar.
- **Field Service report** muestra Studio fields: íntimamente ligado a Studio.
- **Send shifts via WhatsApp** depende de la app WhatsApp `[E]`.

### Field Service en Planning

- **Auto plan**: las ubicaciones de cliente se consideran en la planificación
  automática de turnos.
- **Customer equipment**: cobertura de contrato de mantenimiento vía
  Subscriptions; documentación del equipo instalado accesible desde el turno.
- **Customer ratings**: satisfacción del cliente por intervenciones onsite.
- **Intervention confirmation email**: elegir si se envía email automático al
  publicar el turno.
- **Live map**: ubicación de técnicos en mapa en vivo.
- **Map view**: ubicaciones de turnos y disponibilidad de técnicos en el mapa.
- **Product barcodes**: agregar productos al turno escaneando su barcode `[E]`.
- **Report**: Studio fields visibles en el reporte de field service.
- **Routing preferences**: modo ordenado (respeta orden de direcciones) vs
  optimizado (camino más corto).
- **Track customer history**: historial de equipos e intervenciones.
- **Travel fees**: facturar distancia o tarifa fija por tiempo de viaje.
- **Website form**: recibir solicitudes de servicio por formulario web en vez de
  reserva directa.
- **Worksheets**: plantillas con **property fields** en lugar de Studio fields;
  worksheets también en plantillas de turno.

### Planificación y recursos

- **Employee-specific materials**: materiales por empleado; al asignar un turno
  se agregan automáticamente sus recursos.
- **Multiple resource assignment**: varios recursos en un mismo turno.
- **Priority shifts**: prioridades en turnos; Auto Plan agenda primero los de
  mayor prioridad.
- **Schedule shifts from side panel**: arrastrar turnos desde el panel lateral al
  calendario o Gantt.
- **Gantt view: travel times** con integrador Mapbox.
- **Link shifts to tasks**: asignar una tarea específica a un turno.
- **Send shifts via WhatsApp** `[E]`: enviar la agenda al empleado por WhatsApp.

---

## Timesheets

> **Edición:** Community + Enterprise. Timer y Timesheet assistant dependen de la
> capa Enterprise (Compare Editions: grid, timer, reminders y validación ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **ActivityWatch integration**: seguimiento automático de actividad del
  dispositivo convertido en timesheets; verificar privacidad y consentimiento.
- **Timesheet assistant**: nuevas reglas de compartición, "Side Activity" y
  umbrales de tiempo: afecta qué actividades se sugieren.

### Registro y asistente

- **ActivityWatch integration**: la actividad del dispositivo se convierte en
  timesheets automáticamente, manteniendo los datos privados.
- **Log timesheets from anywhere** `[E]`: timer en el menú superior para registrar
  tiempo desde cualquier pantalla.
- **Timesheet assistant** `[E]`:
  - **Sharing rules**: reglas compartidas con todos, usuarios seleccionados o
    grupos, o privadas.
  - **Side activities**: reglas para interrupciones cortas (mensajes,
    notificaciones) sin afectar la timeline principal.
  - **Time thresholds**: umbral por regla para que la actividad aparezca en las
    sugerencias.

---

## Time Off

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Calendar day vs working day**: la deducción de tiempo libre puede configurarse
  por días hábiles o días calendario; revisar políticas, saldos y reportes.
- **Minimum amount for time-off requests**: nuevo mínimo por solicitud.
- **Prevent app use**: nuevo derecho de usuario "No" para bloquear el acceso a la
  app (además de los existentes).
- **Public holidays** por defecto en todas las localizaciones: revisar calendarios
  y festivos cargados si hoy son manuales.

### Configuración y operación

- **Calendar day vs working day deductions**: calcular el tiempo tomado por días
  hábiles o días calendario.
- **Minimum amount for time-off requests**: mínimo de tiempo por solicitud.
- **Overview: all employees**: el overview muestra todos los empleados, incluso
  sin solicitudes activas.
- **Prevent app use**: derecho de usuario "No" para impedir el acceso a Time Off.
- **Public holidays**: tipo "Public Holiday" disponible por defecto en todas las
  localizaciones; carga por año con sugerencia según país de la compañía.

---

## Expenses

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Expense limits per job position**: límites máximos por puesto; los managers
  pueden topear el gasto al límite autorizado antes de la aprobación final.
- **Salary rules for expense products**: los productos de gasto pueden asignarse a
  una regla salarial para el cálculo correcto dentro de nómina (Payroll `[E]`).
- **Consolidated expenses report**: nuevo reporte consolidado de varios gastos.

### Reportes, límites y nómina

- **Consolidated expenses report**: seleccionar e imprimir varios gastos en un
  único reporte consolidado.
- **Expense limits per job position**: montos máximos por puesto; el manager puede
  limitar el gasto antes de la aprobación final.
- **Salary rules for expense products**: regla salarial asignable a productos de
  gasto para el cálculo correcto en nómina.

---

## Documents

> **Edición:** **Enterprise** (Compare Editions: Documents ✗ C / ✓ E; no hay
> módulo `documents` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Employee documents**: la integración Employees–Documents queda habilitada por
  defecto y las nóminas van a una carpeta dedicada con shortcut en "My Drive" de
  cada empleado: revisar estructura de carpetas y permisos existentes.
- **Bank statement attachments** compartidos con Accounting: verificar visibilidad
  y permisos de archivos.
- **Rename files with AI** `[E]`: los nombres de archivo pueden cambiar
  automáticamente; revisar convenciones propias de nombrado.

### Accesos y organización

- **Access right management**: grupos de usuarios para simplificar permisos de
  archivos y carpetas.
- **Branch management**: las sucursales (branch) se gestionan en el puente
  Accounting–Documents.
- **Auto-sort fleet documents**: ordenar documentos de flota y vincularlos al
  vehículo según patente.
- **Markdown previews and thumbnails**: vista previa y miniaturas de archivos
  markdown.

### Integraciones y solicitudes

- **Bank statement attachments**: adjuntos de extractos bancarios disponibles en
  Accounting y Documents.
- **Employee documents**: estructura mejorada; nóminas en carpeta dedicada;
  integración con Employees activada por defecto.
- **Document request upload notification**: notificación al solicitante cuando se
  suben los documentos pedidos.
- **Multi-file document request**: pedir varios archivos en una sola solicitud.
- **Rename files with AI** `[E]`: renombrar archivos subidos usando IA.

---

## Sign

> **Edición:** **Enterprise** (Compare Editions: Sign ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **Record updates**: los campos de Sign pueden actualizar campos del registro de
  Odoo con lo escrito al firmar; revisar mapeos y validaciones.
- **Automated signature requests** y **actividades**: la firma puede iniciarse
  desde automated actions y desde actividades/planes de actividad; revisar flujos
  de aprobación existentes.
- **itsme®** (identidad y QES) sólo aplica en Europa (30+ países); verificar
  disponibilidad por país antes de ofrecerla.
- **Plantillas**: ahora se pueden actualizar sin recrear (campos preservados),
  exportar respuestas a planilla y guardar cualquier documento enviado como
  plantilla.

### Flujo de firma

- **Automated signature requests**: enviar solicitudes por automated actions; firmantes
  fijos y dinámicos por rol (cliente, vendedor, etc.).
- **Send signature requests from activities**: iniciar desde actividades y planes
  de actividad; aparece en el chatter con acciones y se registra la nota al firmar.
- **Sign mode options menu**: print, delegate o refuse mientras se visualiza el
  documento.
- **Improved progress tracking**: con más de 3 firmantes, lista completa y estado
  por firmante en un dropdown.
- **Reorder signers**: reordenar firmantes en el editor.
- **Mobile and touchscreen support** / **Touchscreen support**: app responsive y
  edición con dedo o lápiz.
- **Non-latin alphabets**: nuevos alfabetos (cirílico, devanagari, árabe) y 40+
  países.
- **Create new fields on the go**: crear campos Sign al preparar el documento y
  definir su disponibilidad para otros usuarios.
- **Easier tag management**: etiquetas en plantillas, listas, Kanban y detalles
  de la solicitud.

### Identidad, plantillas y PDF

- **Identity verification via itsme®**: verificación del firmante en 30+ países
  europeos.
- **Qualified Electronic Signature via itsme®**: QES con equivalencia legal a
  firma manuscrita bajo eIDAS (30+ países europeos).
- **Record updates**: los campos Sign actualizan campos del registro de Odoo.
- **Sign templates**: CC predefinidos y reasignación de titularidad; guardar
  cualquier documento enviado como plantilla o enviarlo a otro contacto; exportar
  respuestas en lote a planilla de Odoo; actualizar el documento base sin recrear
  la plantilla (campos preservados).
- **Signed PDFs: bookmarks and settings**: se preservan bookmarks y metadatos del
  PDF original (available from 18.0).

---

## Discuss

> **Edición:** Community + Enterprise. `[E]`: estado "on a call" depende de Phone
> (Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Polls** en conversaciones: nuevo tipo de mensaje; revisar notificaciones y
  permisos si se usan canales con clientes.
- **Mark notifications as unread**: cambio de UX del inbox; puede afectar
  expectativas de usuarios.
- **Channel categories** y **favorite channels**: organizar canales; revisar
  planes de capacitación.

### Canales y mensajería

- **Channel categories**: organizar canales por categorías.
- **Favorite channels**: marcar canales favoritos.
- **Mark notifications as unread**: marcar notificaciones como no leídas.
- **Polls**: crear encuestas en conversaciones.
- **"On a call" status** `[E]`: ver si un usuario está en llamada (Phone app) en su
  estado de Discuss.
- **Call transcripts**: grabar llamadas de Discuss y obtener resúmenes.

---

## Appointments

> **Edición:** **Enterprise** (Compare Editions; módulo `appointment` sólo en
> Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Booking capacity control** y **Maximum capacity override**: control de cupos
  por franja; revisar configuración de tipos de turno.
- **Consistent booking page design**: las páginas de reserva usan el estilo
  default de Website aunque Website no esté instalado; revisar estilos/temas
  propios.
- **Website editor blocks** en páginas de Appointment; **Customer feedback**
  post-turno; **Accessory products** en checkout.

### Reserva y experiencia

- **Appointment booking flow**: elegir usuario o recurso en la misma página que
  fecha y hora.
- **Appointment page design** / **Web page redesign**: páginas más limpias y
  consistentes (mobile y desktop).
- **Appointment rescheduling**: reprogramar turnos en pocos clics.
- **Appointments calendar view**: crear bookings y asignar recursos/usuarios desde
  cualquier vista de calendario.
- **Appointment names**: nombre del cliente, tipo de turno y asientos visibles en
  Gantt y calendario.
- **Attendance at a glance**: cuánta gente se espera por franja en el Gantt.
- **Automatic resource assignment**: tiene en cuenta la cantidad de participantes.
- **Availability display**: disponibilidad exacta en Gantt/calendario entre tipos
  de turno (incluye eventos privados marcados como busy).
- **Booking shortcuts**: accesos desde el Kanban a pendientes de confirmar,
  próximos y agenda de hoy.
- **Closed days management**: gestión de días cerrados más simple.
- **Default party size**: preselecciona 2 invitados en turnos con varios asistentes.
- **Performance improvements**: optimización de cálculo de disponibilidad.
- **Booking capacity control** / **Maximum capacity override**.
- **Customer feedback**: pedir feedback al cliente tras el turno.
- **Accessory products for appointments**: productos accesorios en el checkout.
- **Website editor blocks**: bloques de Website insertables en páginas de Appointment.

---

## Calendar

> **Edición:** Community + Enterprise. Booking Pages integra con Appointments
> (`[E]`).

### Impacto a revisar [EXPERIENCIA]

- **Meeting title time detection**: si el título incluye la hora (p. ej. "2 PM
  Meeting") el evento se agenda automáticamente a esa hora; revisar títulos
  engañosos o plantillas.
- **Multiple calendars** y **Sync multiple Google calendars**: cambio en el modelo
  de calendarios (calendarios de equipo compartidos y sync bidireccional).
- **Booking Pages** requieren Appointments `[E]` para ciertas acciones.

### Sincronización y calendarios

- **Google and Outlook synchronization**: sync con Google Calendar y Microsoft
  Outlook más rápida y confiable.
- **Google Calendar sync**: los work locations de Google se reflejan en Calendar.
- **Sync multiple Google calendars**: varios calendarios de Google con cambios en
  ambos sentidos.
- **Multiple calendars in one place**: crear y gestionar varios calendarios,
  incluidos calendarios de equipo compartidos.
- **View other people's calendars**: "Meet with" en el sidebar y crear eventos
  agregando automáticamente a los participantes.
- **Mobile calendar redesign**.
- **Booking Pages** (sidebar): crear eventos para un tipo de turno, copiar link de
  invitación y modificar franjas/opciones.
- **Meeting title time detection**.

### Eventos y actividades

- **Linked records**: vincular un evento de Calendar a cualquier registro de Odoo.
- **Manage pending activities**: visualizar y gestionar actividades pendientes
  desde Calendar.

---

## Email Marketing

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **UTM reference**: la gestión de UTM se alinea con el estándar de la industria
  (mapeo por campo "Reference" en lugar de crear sources al vuelo). Revisar
  UTMs/reportes de campañas.
- **Dynamic mailing lists**: destinatarios calculados al procesar el envío; revisar
  tamaños y rendimiento.
- **Conditional content**: bloques condicionales por destinatario; probar en
  clientes de correo reales.
- **New fonts** con fallback: revisar diseño en clientes sin la fuente.

### Diseño y contenido

- **Conditional content**: mostrar bloques según condiciones por destinatario.
- **Favorite blocks**, **New templates and blocks**, **Mailing template library**
  (guardar mailings como plantillas con menú propio).
- **Full-screen editing**: edición de diseño siempre a pantalla completa.
- **New fonts**: más fuentes con fallback para clientes de correo.
- **Product and event snippets**: arrastrar snippets de producto/evento y elegir
  registros para autocompletar.
- **Social media accounts**: conectar cuentas de redes y personalizar su
  apariencia en los mailings.

### Envío, seguimiento y contactos

- **Click tracking**: ver qué destinatarios clicaron qué links.
- **Link tracking**: deshabilitar tracking de links desde el editor HTML.
- **UTM reference**: mapeo por campo "Reference" (estándar de la industria).
- **Dynamic mailing lists**: listas dinámicas calculadas al procesar el envío.
- **Contact management**: agregar contactos a listas más fácil y permitirles
  gestionar sus suscripciones.
- **Employee/supplier mailings**: enviar mailings a empleados y proveedores.

---

## Marketing Automation

> **Edición:** **Enterprise** (Compare Editions; no hay módulo
> `marketing_automation` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Workflow builder** drag-and-drop: cambia la forma de armar y leer campañas;
  documentar y capacitar.
- **Webhook integration** y nuevos triggers (evento, fecha, aniversario, webhook,
  on demand): revisar integraciones externas y sistemas que disparan campañas.
- **AI-assisted campaign creation** `[E]`: asistente IA para configurar campañas.

### Campañas y automatización

- **Workflow builder**: editor visual drag-and-drop de journeys.
- **New triggers and actions**: trigger por evento, fecha, aniversario, webhook o
  on demand; acciones "Collect new activity" y "Wait for a value".
- **Event-based triggers**: campañas disparadas por visitas a páginas,
  suscripciones a listas, etc.
- **Webhook integration**: conectar sistemas externos y agregar participantes en
  tiempo real.
- **AI-assisted campaign creation** `[E]`: pedir al asistente IA ayuda para
  configurar campañas.
- **Mailing template library**: guardar mailings como plantillas con menú propio.

---

## Events

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Event combos**: combinar inscripción al evento con comida/bebida en un combo
  con IVA distinto; revisar productos, impuestos y facturación.

### Entradas

- **Event combos**: combo ticket con inscripción + food/beverages y tasas de IVA
  distintas.

---

## Social Marketing

> **Edición:** **Enterprise** (Compare Editions; `social_*` sólo en Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Personal LinkedIn account**: publicar desde la cuenta personal de LinkedIn;
  revisar permisos, política de marca y quién publica.
- **Platform-specific post scheduling** y **Schedule first comment**: cambia la
  planificación y la conversación (primer comentario programado).
- **AI assistant** `[E]`: redacción de posts con IA.

### Publicación y contenido

- **Platform-specific post scheduling**: horario distinto por plataforma.
- **Facebook and Instagram stories**: publicar historias desde Odoo.
- **Image display order**: orden de imágenes al publicar varias.
- **Add mentions in social media posts**: mencionar cuentas/etiquetar personas.
- **Personal LinkedIn account**: vincular la cuenta personal y publicar desde Odoo.
- **Schedule first comment**: programar comentario en el propio post.
- **AI assistant** `[E]`: escribir posts con IA.

---

## WhatsApp

> **Edición:** **Enterprise** (no hay módulos `whatsapp*` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Interactive message templates** y **named parameters**: las plantillas de
  WhatsApp cambian a mensajes interactivos y parámetros con nombre; revisar
  plantillas y automatizaciones existentes.

### Plantillas y mensajería

- **Default recipients on templates**: destinatarios por defecto en plantillas.
- **Interactive message templates**: crear plantillas de mensajes interactivos.
- **Named parameters in templates**: parámetros con nombre en plantillas.
- **Number blocking**: bloqueo de números.

---

## Payroll

> **Edición:** **Enterprise** (Compare Editions: Payroll ✗ C / ✓ E; no hay
> `hr_payroll` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Work entries removal**: se eliminan las work entries y la integración
  Planning–Payroll; los work entry types y time off types se fusionan. Revisar
  configuraciones, reportes y flujos que usaban work entries.
- **Contract date modification**: ya no se pueden modificar fechas de contrato si
  impactan payslips existentes; primero hay que revertir esos payslips.
- **Working schedules**: se definen horas por día sin hora de inicio/fin; revisar
  planificación y cálculo de horas.
- **Payslip sending options** (al confirmar, al pagar o manual) y **Dashboard**
  reenfocado en warnings.
- **Salary rules** ahora multi-categoría y multi-estructura.

### Flujo de nómina

- **Chatter on pay runs**: chatter habilitado en las corridas de pago.
- **Pay run workflow**: proceso paso a paso para crear y validar pay runs.
- **Test print pay runs**: probar una corrida con un clic y payslips impresos.
- **Payslip sending options**: envío al confirmar, al pagar o manual.
- **Payslip UX**: pestaña "Salary Computation" muestra sólo lo relevante.
- **Dashboard** renovado: warnings de configuración y control diario.
- **Net to gross simulation**: simulación de salario desde un monto neto.
- **Salary indexation**: aumento por porcentaje y/o monto fijo.
- **Time entry exports**: todos los exports de time entries con formato estándar.
- **Contract date modification**: bloqueo si impacta payslips existentes (revertir primero).
- **Working schedules**: horas por día sin especificar inicio/fin.

### Reglas, tipos y organización

- **Salary rules**: pueden pertenecer a varias categorías y usarse en varias
  estructuras.
- **Employee type per company or branch**: restringir tipo de empleado a compañía
  o sucursal.
- **Work entries removal**: se quitan work entries y la integración
  Planning–Payroll; work entry types y time off types fusionados.
- **Driver assignment**: al asignar/cambiar auto se actualiza el driver en Fleet.

---

## Recruitment

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Matching score filter**: filtrar postulantes por "Matching Score" (skills/IA
  según edición); revisar cómo se calcula y su peso en la selección.
- **Job form visibility conditions**: visibilidad de campos según títulos del
  puesto; revisar formularios de postulación por puesto.
- **Talent pool**: mejor sincronización talentos ↔ postulaciones; revisar
  duplicados/histórico.

### Postulaciones y talentos

- **Improved integration**: applicants, talent pool y job positions con mejor
  interfaz, sincronización y matching talento–puesto.
- **Job form visibility conditions**: mostrar/ocultar campos en el formulario
  online según títulos del puesto (selección múltiple).
- **Matching score filter**: filtrar postulantes por puntaje de matching.
- **View talents from job position**: ver talentos con buen match desde el puesto.

---

## Employees

> **Edición:** Community + Enterprise. `[E]`: firma de documentos (Sign) y
> Payroll.

### Impacto a revisar [EXPERIENCIA]

- **Remote Work** queda fusionado en Employees: revisar configuraciones y menús
  de trabajo remoto existentes.
- **Employee directory** multi-compañía: todos los usuarios ven empleados de todas
  las compañías; revisar privacidad/permisos.
- **Variable working schedule**: horarios variables definidos en modo calendario;
  revisar cálculo de asistencia y horas.
- **Single-signer HR documents** depende de Sign `[E]`; **Salary simulation** se
  apoya en Payroll `[E]`.

### Perfil y organización

- **Employee directory**: en multi-compañía, todos los usuarios ven los empleados
  de todas las compañías.
- **Salary simulation**: simular salario desde el perfil con la información
  precargada.
- **Remote Work**: módulo fusionado en Employees.
- **Single-signer HR documents** `[E]`: firmar documentos de un firmante con datos
  del empleado autocompletados y enviarlos al empleado.
- **Variable working schedule**: horarios variables desde modo calendario para
  codificar períodos de trabajo variable.

---

## Appraisals

> **Edición:** **Enterprise** (Compare Editions: Appraisals ✗ C / ✓ E; módulo
> `hr_appraisal` sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Next appraisal date**: los managers pueden editar la próxima fecha de
  evaluación en el perfil sin permisos específicos; revisar control de acceso.
- **External 360 feedbacks**: feedback a cualquier contacto (no sólo empleados);
  revisar privacidad y expectativas.
- **Smart template selection**: la plantilla por defecto depende del departamento;
  revisar plantillas y su orden.

### Evaluaciones y objetivos

- **Bulk actions**: confirmar, enviar por email, marcar como hecha o resetear
  varias evaluaciones en lote.
- **External 360 feedbacks**: enviar feedback 360 a cualquier contacto.
- **Next appraisal date**: editable por managers en el perfil del empleado.
- **Parent goal progression**: progreso de objetivo padre en función de sus
  sub-objetivos.
- **Smart template selection**: plantilla según departamento del empleado o la
  primera plantilla sin departamento.

---

## Attendances

> **Edición:** Community + Enterprise. `[E]`: Gantt (`hr_attendance_gantt`) e
> integraciones biométricas (eSSL, Mantra).

### Impacto a revisar [EXPERIENCIA]

- **Prevent app use**: usuarios sin permisos de Attendances ya no pueden usar la
  app; revisar accesos.
- **Single check-in mode** y **automatic check-out time**: nuevos modos de fichaje
  para empleados flexibles; revisar reglas y reportes.
- **eSSL / Mantra** `[E]`: integración directa con dispositivos biométricos;
  revisar modelo de datos y privacidad (foto en check-in).
- **Overtime rulesets** y reporte de horas extra: validar reglas por país.

### Fichaje y control

- **Automatic check-out time**: empleados sin horario fijo (flexibles) definen
  hora de salida automática.
- **Photo at check-in**: si el dispositivo tiene cámara, toma foto al fichar.
- **Single check-in mode**: registrar sólo el primer check-in dentro del horario
  programado (junto a automatic check-out).
- **Prevent app use**: sin derechos de Attendances no se usa la app.
- **Time-based filters**: filtrar y agrupar registros por horario y día.

### Horas extra y dispositivos

- **Overtime analysis report**: análisis de horas extra y reglas aplicadas.
- **Overtime rulesets**: smart button para vincular empleados nuevos a un ruleset.
- **Public holiday option ruleset**: definir y calcular tasas de horas extra para
  feriados.
- **Color-coded indicators in Gantt view** `[E]`: horas trabajadas vs esperadas
  vs extra.
- **eSSL and Mantra integration** `[E]`: dispositivos biométricos integrados
  directamente.

---

## Online Payments

> **Edición:** Community + Enterprise (proveedores en Community; algunos
> proveedores/métodos son Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **SOFORT** deja de estar soportado por cualquier proveedor: migrar a otro método
  alemán (p. ej. Klarna, Wero según proveedor).
- **Pay on Invoice**: nuevo proveedor para confirmar pedidos sin pago inmediato.
- **Pricelist and amount restriction**: restringir proveedor según pricelist y
  montos mínimos/máximos; revisar reglas de checkout.
- **Wire transfers** se confirman automáticamente según transacciones bancarias;
  revisar conciliación.
- **Tokenización** extendida (ACH, Mollie, Redsys): revisar suscripciones/cobros
  recurrentes.

### Proveedores y métodos

- **ACH payments**: tokenización disponible.
- **Authorize.net**: webhooks para confirmaciones de pago diferidas.
- **ECPay**: proveedor para Taiwán (available from 19.0).
- **Mollie**: Apple Pay, Blik, in3, Google Pay, Klarna, MB WAY, Multibanco, Swish;
  tokenización para pagos recurrentes.
- **PayPal**: tarjetas, métodos alternativos, tokenización y OAuth para
  autenticación de comercio.
- **PayU**: proveedor para India.
- **Redsys**: tokenización para pagos recurrentes.
- **SOFORT**: ya no soportado por ningún proveedor.
- **Stripe**: Alma, Apple Pay, ACSS Debit (Canadá), Google Pay, Satispay, Swish.
- **Toss Payments**: proveedor para Corea del Sur.
- **Wero**: soportado para Buckaroo y Worldline.
- **Xendit**: pagos en Malasia, Tailandia y Vietnam (available from 18.0).

### Configuración

- **Pay on Invoice provider**: nuevo proveedor para confirmar sin pago inmediato.
- **Payment provider views**: vistas refinadas y simplificadas.
- **Pricelist and amount restriction**: restricción por pricelist y montos.
- **Wire transfers**: confirmación automática por transacciones bancarias.

---

## Subscriptions

> **Edición:** **Enterprise** (Compare Editions: Subscriptions ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **Loyalty programs**: reglas y recompensas de fidelidad aplicables a
  suscripciones; revisar programa de fidelidad actual.

### Fidelidad

- **Loyalty programs**: crear reglas y recompensas para suscripciones.

---

## Studio

> **Edición:** **Enterprise** (Compare Editions: Studio ✗ C / ✓ E; `web_studio`
> sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Report editor** con nueva interfaz y warning cuando un elemento es compartido
  con otros reportes PDF; **Report translations** cambian la forma de traducir
  reportes: revisar reportes personalizados.
- **User-friendly technical names**: los nombres técnicos de campos creados con
  Studio cambian a nombres más legibles; revisar referencias, exports y
  automatizaciones que los usen.
- **Kanban stage customization** y reordenamiento de campos/acciones: cambios de
  UI en vistas personalizadas.

### Vistas y automatizaciones

- **Automation rules: activity plans**: disparar planes de actividad desde
  automatizaciones.
- **Form view customization**: reordenar botones/smart buttons y solapas
  (drag & drop).
- **Kanban stage customization**: personalizar el status bar desde el form.
- **List view column width**: ancho mínimo/máximo de columnas.
- **Warning for past or future dates**: propiedad "Warning" en campos Date/Datetime
  para mostrar ícono de advertencia.

### Reportes y campos

- **Report editor**: nueva interfaz; warning si el elemento es compartido con
  otros reportes PDF.
- **Many2Many fields in PDF reports**: agregables desde el selector de campos.
- **Report translations**: traducción del código del reporte en un bloque con
  contexto técnico.
- **User-friendly technical names**: nombres técnicos más legibles en campos
  creados con Studio.

---

## Phone

> **Edición:** **Enterprise** (Compare Editions: Phone ✗ C / ✓ E; módulo `voip`
> sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Call flow designer**: flujos de llamadas entrantes con extensiones, menús y
  pasos por hora/ubicación; requiere configurar el PBX/telefonía.
- **Auto-fill and auto-log**: el softphone completa el número del registro y
  registra la llamada si coincide; revisar duplicados y logs.
- **Push notifications** para llamadas entrantes; revisar permisos/notificaciones.
- **Choose outgoing number**: varios números por usuario (caller ID).

### Llamadas y telefonía

- **Call flow designer**: diseño de flujo de llamadas entrantes (extensiones,
  call menus, pasos por hora y ubicación, funciones PBX).
- **Audio settings during a call**: elegir micrófono y parlante durante la llamada.
- **Call transfer to another device**: mover llamadas en curso sin cortar.
- **Simultaneous calling**: iniciar o recibir otra llamada durante una activa.
- **Choose outgoing number**: múltiples números por usuario y selección de caller ID.
- **Push notifications**: notificaciones push de llamadas entrantes.
- **Floating widget**: softphone como widget flotante y arrastrable.
- **Auto-fill and auto-log**: llenar el marcador con el teléfono del registro y
  registrar la llamada si coincide.
- **Call logging in chatter**: registrar llamadas en el chatter durante o después.
- **Linphone**: provisioning vía código QR.

---

## Live Chat

> **Edición:** Community + Enterprise (`im_livechat` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Connect social media messaging**: Messenger e Instagram DMs llegan a los
  equipos de live chat; revisar canales, tiempos de respuesta y asignación.

### Canales

- **Connect social media messaging**: conectar Messenger e Instagram DMs
  directamente a los equipos de live chat para responder desde Odoo.

---

## Barcode

> **Edición:** **Enterprise** (Compare Editions: Barcode ✗ C / ✓ E; módulos
> `stock_barcode*` sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Backorders**: ahora se elige si crear backorder desde la app Barcode; revisar
  operativa de recepciones parciales.
- **Packages: pre-encoded contents / untracked goods**: contenidos de paquetes
  pre-codificados en Inventory y mercadería no rastreada incluida al escanear;
  revisar flujos de recepción con paquetes.
- **Light users**: restricción de acceso de usuarios light a sólo Barcode.
- **Botones fijos**: los botones Barcode quedan en posición fija; mejora UX pero
  cambia ubicación respecto de versiones previas.

### Recepción y paquetes

- **Backorders**: elegir si se crea backorder desde Barcode.
- **Batch receipts**: sugerencia de lotes al recibir productos del mismo proveedor
  con varias recepciones esperadas.
- **Packages: pre-encoded contents**: paquetes y contenidos informados por el
  proveedor pre-codificados en Inventory; al recibir, escanear el paquete marca
  paquete y contenidos como recibidos.
- **Packages: untracked goods**: mercadería no rastreada registrada en un paso
  previo se incluye en el contenido del paquete al escanearlo en Barcode.

### Operación y productividad

- **Barcode product creation**: crear productos escaneando el código vía Barcode
  Lookup en toda la app.
- **Inventory count**: lápiz para ingresar manualmente la cantidad total contada
  de un producto.
- **Manual entry**: ingresar manualmente lote y cantidad cuando no se puede escanear.
- **Bulk lot/serial number generation**: generar lotes/series en lote.
- **Manufacturing operations**: ajustes para producción (lotes reservados de
  componentes sólo con el setting activo; escaneos obligatorios no impiden editar
  subproductos).
- **Fixed button positions**: botones en posición fija, independiente de la
  cantidad ingresada.
- **Light users**: acceso restringido al módulo Barcode.
- **Mobile: user login button**: botón de login de usuario en la vista móvil.

---

## Blog

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Blog module redesign**: más estilos/opciones para posts, landing y categorías;
  revisar temas y personalizaciones de blog.
- **Scheduled blog posts**: notificación por email a followers al publicarse un
  post programado; revisar expectativas y frecuencia de avisos.

### Diseño y publicación

- **Blog module redesign**: más estilos y opciones para posts, landing pages y
  páginas de categoría.
- **Recommended post**: mostrar un "Recommended Post" al final de un post.
- **Scheduled blog posts**: aviso por email a followers al publicar un post
  programado.

---

## Contacts

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Contact enrichment**: enriquecer uno o varios contactos con datos externos;
  revisar proveedor, costos y privacidad.
- **Hierarchical view**: nueva vista jerárquica de contactos; revisar duplicados y
  estructura empresa–contactos.

### Datos y vista

- **Contact enrichment**: enriquecer información de uno o varios contactos.
- **Hierarchical view**: visualizar contactos en nueva vista jerárquica.

---

## Dashboards

> **Edición:** Community + Enterprise (`spreadsheet_dashboard` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Private dashboards** y **Frozen share links**: nuevos controles de
  privacidad/compartición; revisar dashboards compartidos y accesos.
- **Favorite filters**: filtros globales favoritos y filtro global por defecto;
  revisar filtros guardados.
- **Billing targets vs billable time** en el dashboard de Timesheets: métrica
  nueva a validar.

### Dashboards y filtros

- **Private dashboards**: crear dashboards privados y dar acceso a usuarios
  específicos.
- **Frozen share links**: gestionar links de compartición congelados desde un menú
  dedicado.
- **Favorite filters**: guardar filtros globales como favoritos y definir uno por
  defecto.
- **Fiscal year date filter**: filtro de fecha por año fiscal.
- **Region selector for geo charts**: cuando la región por defecto es "World",
  selector para ver datos de una región específica.
- **Carousel data layer**: incluir un rango de celdas en un carousel con data
  layer (contenido responsive y visible en móvil).
- **Billing targets vs billable time**: comparación de objetivos de facturación vs
  tiempo facturable en el dashboard de Timesheets.

---

## eLearning

> **Edición:** Community + Enterprise.

### Impacto a revisar [EXPERIENCIA]

- **Course access from portal**: los clientes acceden a sus cursos desde el portal
  de cliente; revisar permisos y visibilidad de contenido.

### Portal

- **Course access from portal**: los clientes ven y acceden a sus cursos de
  eLearning desde el portal de cliente.

---

## ESG

> **Edición:** **Enterprise** (Compare Editions: ESG ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **Assign emission factors with AI**: la asignación de factores de emisión usa IA
  (créditos IAP); revisar datos maestros y validación humana de la asignación.

### Emisiones

- **Assign emission factors with AI** `[E]` (IA): asignar automáticamente el
  factor de emisión más apropiado a las emisiones.

---

## Fleet

> **Edición:** Community + Enterprise (`fleet` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Driver assignment** con Payroll `[E]`: al asignar o cambiar el auto de un
  empleado en Payroll, el driver del vehículo se actualiza en Fleet; revisar
  sincronización de conductores.

### Vehículos y conductores

- **Driver assignment** `[E Payroll]`: al seleccionar o cambiar auto para un
  empleado en Payroll, se actualiza automáticamente el driver asignado del
  vehículo en Fleet.

---

## Frontdesk

> **Edición:** **Enterprise** (`frontdesk` y variantes sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Member entry management**: check-in restringido a visitantes miembros y a
  niveles de membresía específicos; revisar reglas de acceso a la recepción.

### Acceso de visitantes

- **Member entry management**: limitar el check-in a visitantes miembros, con
  opción de restringir a uno o más niveles de membresía.

---

## Knowledge

> **Edición:** **Enterprise** (Compare Editions: Knowledge ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **Article settings quick access**: menú contextual (clic derecho) en el árbol
  lateral; cambio menor de UX para autores.

### Artículos

- **Article settings quick access**: clic derecho sobre un artículo del árbol
  lateral para cambiar su configuración.

---

## Maintenance

> **Edición:** Community + Enterprise (`maintenance` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Maintenance teams on stages**: etapas de mantenimiento personalizables por
  equipo; revisar etapas existentes y reportes.
- **Gantt views** para requests de equipos y work centers; nuevo widget "Status".

### Planificación y etapas

- **Maintenance requests: Gantt views**: solicitudes de equipos y work centers en
  vistas Gantt dedicadas.
- **Maintenance teams on stages**: personalizar etapas de mantenimiento por equipo.
- **UX improvements**: mejoras de UX, incluido un nuevo widget "Status".

---

## Marketing Card

> **Edición:** Community (módulos `marketing_card` y `marketing_card_event` en
> Community).

### Impacto a revisar [EXPERIENCIA]

- **Event app integration**: envío de tarjetas desde el evento con botón "Send
  cards" y destinatarios por condiciones; revisar plantillas y segmentos.
- **Language support**: elegir idioma de envío de la tarjeta.

### Tarjetas y eventos

- **Default target URLs**: para campañas de eventos se sugiere URL de evento por
  defecto.
- **Event app integration**: enviar tarjetas directamente desde un evento (botón
  "Send cards"); en el wizard, destinatarios definidos por condiciones.
- **Language support**: seleccionar el idioma de envío de la tarjeta.

---

## PLM

> **Edición:** **Enterprise** (Compare Editions: PLM ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **Optional ECO version update**: la actualización de versión al aplicar un ECO
  pasa a ser opcional; revisar control de versiones de productos/BoM.
- **Universal ECO report**: cambios de BoM en un reporte único con comparación de
  costos; revisar reportes propios.
- **BoM comparison** y versiones de producto en el form.

### ECO y versiones

- **BoM comparison**: comparar BoMs para visualizar cambios.
- **Optional ECO version update**: actualización de versión opcional al aplicar un
  ECO a producto o BoM.
- **Product updates**: introducir productos nuevos más fácilmente al aplicar un
  ECO; versiones de producto visibles en el form.
- **Universal ECO report**: todos los cambios de BoM en un reporte integral con
  comparación de costos.

---

## Quality

> **Edición:** **Enterprise** (Compare Editions: Quality ✗ C / ✓ E; módulos
> `quality*` sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Bypass quality checks**: los administradores de Quality pueden validar
  traslados sin realizar los checks; revisar control interno y auditoría.
- **Failure location**: nueva ubicación de falla definible en el form del check.

### Checks y traslados

- **Bypass quality checks**: administradores de Quality pueden validar traslados
  de inventario sin realizar los checks.
- **Failure location**: definir "Failure Location" desde el form del check cuando
  falla.

---

## Referrals

> **Edición:** **Enterprise** (Compare Editions: Referrals ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **Contact outreach tracking**: seguimiento de a cuántas personas se contactó para
  promocionar un puesto; revisar métricas de referidos.

### Seguimiento

- **Contact outreach tracking**: rastrear la cantidad de personas contactadas para
  promocionar un puesto.

---

## Rental

> **Edición:** **Enterprise** (Compare Editions: Rental ✗ C / ✓ E; módulos
> `sale_renting*` sólo Enterprise).

### Impacto a revisar [EXPERIENCIA]

- **Working schedules**: "Unavailability days" se reemplazan por working
  schedules; revisar disponibilidad y calendarios de alquiler.
- **Simplified and unified pricelists**: precios de Sales, Subscriptions y Rental
  unificados en una pestaña "Prices" con el motor estándar de pricelists; revisar
  pricelists y listas existentes.
- **Automatic price update**: cambiar pricelist o período en el SO actualiza
  precios de líneas existentes; revisar pedidos abiertos.
- **Rental order creation**: productos de alquiler agregados a un SO crean campo
  "Rental period"; para convertir a venta, quitar fechas de inicio/retorno.

### Alquiler y precios

- **Automatic price update**: cambios de pricelist o período de alquiler en el SO
  impactan automáticamente en precios de líneas existentes.
- **Rental order creation**: agregar productos de alquiler a un SO crea el campo
  "Rental period"; convertir a pedido de venta quitando fechas de inicio y
  retorno.
- **Rental orders dashboard**: dashboard al inicio de list y Kanban con resumen de
  actividad y filtros por estado.
- **Simplified and unified pricelists**: precios de Sales, Subscription y Rental
  unificados en una pestaña "Prices" con el motor estándar.
- **Strikethrough pricing**: con descuento por pricelist, Shop y página de
  producto muestran precio original tachado junto al descontado.
- **Working schedules**: "Unavailability days" reemplazadas por working schedules.

---

## Repairs

> **Edición:** Community + Enterprise (`repair` en Community).

### Impacto a revisar [EXPERIENCIA]

- **Repair order status**: se elimina "Under Repair"; revisar reportes, filtros y
  automatizaciones que usen ese estado.
- **Invoice creation** directa desde repair orders y **services** en la orden;
  revisar flujo de cotización/facturación.

### Reparaciones

- **Invoice creation**: crear facturas directamente desde repair orders si no se
  necesita cotización.
- **Repair order status**: se elimina el estado "Under Repair".
- **Repair-related services**: agregar servicios a la repair order.

---

## Shop Floor

> **Edición:** **Enterprise** (Compare Editions: Shopfloor ✗ C / ✓ E).

### Impacto a revisar [EXPERIENCIA]

- **HTML note field**: la nota de las MO ahora es HTML en Manufacturing y Shop
  Floor; revisar instrucciones y su renderizado.
- **Work center barcode**: escanear código del work center para seleccionarlo;
  revisar etiquetas.

### Operación

- **HTML note field**: nota de la MO como campo HTML en backend y Shop Floor
  (instrucciones más flexibles).
- **Instruction updates**: al actualizar instrucciones se precarga la instrucción
  actual.
- **Work center barcode**: escanear el código de barras del work center para
  seleccionarlo.

---

## AI

> **Edición:** **Enterprise** (`ai_*` sólo Enterprise; no hay módulos `ai_*` en
> Community). Todas las funciones de IA requieren créditos IAP.

### Impacto a revisar [EXPERIENCIA]

- **IAP credits required**: todas las funciones de IA consumen créditos comprados
  por IAP; revisar presupuesto/consumo y si el costo se traslada al cliente.
- **Connect Odoo to anything (MCP)**: conexión a la base vía Model Context
  Protocol; revisar permisos y exposición de datos.
- **Agentes que crean/actualizan registros**: revisar permisos y auditoría;
  "Interactive agent responses" agrega confirmaciones por botones.
- **Topics renamed to skills**: renombre de "Topics" a "skills"; actualizar
  documentación/capacitación.
- **Stored conversations**: conversaciones guardadas hasta 30 días tras el último
  mensaje; revisar política de privacidad/retención.
- **Tool call limit confirmation**: al llegar al límite de tool calls el agente
  pide confirmación antes de seguir.

### Costos, configuración y permisos

- **IAP credits required**: todas las funciones IA requieren créditos comprables
  vía IAP.
- **Connect Odoo to anything**: conectar la base vía MCP (model context protocol).
- **Topics renamed to skills**: los "Topics" pasan a llamarse "skills".
- **Stored conversations**: conversaciones almacenadas hasta 30 días después del
  último mensaje.
- **Tool call limit confirmation**: confirmación del usuario antes de exceder el
  límite de tool calls.
- **Default prompts**: contexto y valores dinámicos en prompts por defecto.
- **AI chat request options**: menú "+" para agregar opciones extra a un pedido.
- **Model-bound agents**: al pedir interacción con un modelo, el agente sugiere
  ser el agente por defecto de ese modelo.

### Agentes y automatización

- **Agentic automation**: agentes que se actualizan; invocables por acciones
  automatizadas y programadas; chats de automatización auditables; avatares según
  rol.
- **AI agents: create records**: pedir al agente que cree registros (incluye
  subir un archivo de instrucciones, p. ej. PDF).
- **AI agents: update records** y **ask questions about a file** (preguntar sobre
  un archivo en vista previa).
- **AI agents: feedback**: actualizaciones en vivo de lo que hace el agente (en
  lugar de "AI is thinking").
- **AI agents: filter by time period**: filtros por período (semanas, trimestres).
- **AI agents: image generation**: generar imágenes y botones enriquecidos para
  websites y mailings.
- **AI agents: reprocess sources**: reprocesar fuentes manualmente a la versión
  más actual.
- **AI agents: send files**: subir archivos y vincular documentos en chats.
- **Interactive agent responses**: responder preguntas, pedidos de permiso y
  sugerencias con botones.
- **Voice interaction**: dictar pedidos al agente.
- **Preview cards in live chat**: registros mencionados en chat muestran tarjetas
  clickeables.

---

## Cobertura de secciones de la release notes

General (ver 01/02) · Technical (ver 01/02) · Industries (no app) · Accounting ✅ ·
Localizations (no app) · AI ✅ · Appointments ✅ · Appraisals ✅ · Attendances ✅ · Barcode ✅ ·
Blog ✅ · Calendar ✅ · Contacts ✅ · CRM ✅ · Dashboards ✅ · Discuss ✅ · Documents ✅ ·
eCommerce ✅ · eLearning ✅ · Email Marketing ✅ · Employees ✅ · ESG ✅ · Events ✅ ·
Expenses ✅ · Field Service ✅ · Fleet ✅ · Frontdesk ✅ · Helpdesk ✅ · Inventory ✅ ·
Knowledge ✅ · Live Chat ✅ · Maintenance ✅ · Manufacturing ✅ · Marketing Automation ✅ ·
Marketing Card ✅ · Online Payments ✅ · Payroll ✅ · Phone ✅ · Planning ✅ · PLM ✅ ·
Point of Sale ✅ · Project ✅ · Purchase ✅ · Quality ✅ · Recruitment ✅ · Referrals ✅ ·
Rental ✅ · Repairs ✅ · Sales ✅ · Shop Floor ✅ · Sign ✅ · Social Marketing ✅ ·
Spreadsheet ✅ · Studio ✅ · Subscriptions ✅ · Time Off ✅ · Timesheets ✅ · Website ✅ ·
WhatsApp ✅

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
