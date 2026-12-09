# Ferretería Libertad — notas técnicas

Contexto del cliente: ficha `claude/clientes/ferreteria-libertad.md` en el proyecto "Asesor Sebas".

## Qué es

- Sitio estático (HTML/CSS/JS sin compilación) en `public/`, servido por Cloudflare Workers con `assets` (`wrangler.jsonc`). Modelo Luigi's Clean.
- `public/index.html`: página de inicio. Los botones de WhatsApp toman el número de la constante `WA` (hoy el WhatsApp de Lizeth, 526141199136) y el mensaje de `data-msg`.
- `public/panel/index.html`: **panel de muestra** con datos inventados en memoria (inventario, pedidos a proveedores, clientes, cotizaciones; caja y factura como etapa 3). No guarda nada. Cuando se construya de verdad: Worker + D1 + login por código (Resend) o Access.
- `marca/`: logo original (PDF de CorelDRAW, vector), exportes PNG transparente y SVG. El logo **no se cambia**. Colores: rojo #ED1C24, negro #231F20, blanco; fondos grandes en rojo profundo (#a8191e → #8e1418).
- `public/pj-llave.png`, `public/pj-tornillo.png`: personajes recortados del logo para el encabezado.

## Reglas de contenido

- **Entrega a domicilio: solo cerca de la ferretería y sin costo** (el papá no cobra flete; dicho por Liz el 3 dic). Nunca escribir "entrega a domicilio" a secas ni prometer envíos lejos; usar "entrega sin costo en la zona" / "si estás cerca, te lo llevamos".

## Otras páginas

- `public/negro.html`: **versión negra** del inicio para comparar (héroe #161415 con línea roja; botón principal rojo). Si la eligen, se pasan sus cambios de CSS a `index.html` y se borra este archivo.
- `diseno/carta.html` + `diseno/carta-pdf.py`: carta de acuerdo y confidencialidad (8 dic 2026), membretada Asesor Sebas (logo en encabezado, línea menta, pie con contacto y página). PDF con Playwright `display_header_footer`, márgenes 34/20/22 mm. No se publica.
- `public/propuesta/`: propuesta comercial **v3 del 8 dic 2026** (aceptada): "Plan Completo 4 meses", **$32,480 IVA incluido en 4 pagos de $8,120**; Facturama anual pagado directo por el cliente; caja reemplaza Microsip por completo (v1 y v2 en el historial de git) (8 páginas carta, marca Asesor Sebas: Fraunces + Inter, colores Oasis). `index.html` se ve en el sitio (se escala solo en celular, botón "Descargar PDF") y `propuesta-ferreteria-libertad.pdf` es la versión para WhatsApp. Fuente también en `diseno/propuesta.html`; el PDF se genera con Playwright `page.pdf()` (Letter, márgenes 0, fondos impresos). noindex.

## Publicación

- Worker `ferreterialibertad`. Cloudflare: Import a repository, build command vacío, deploy `npx wrangler deploy`, producción en `main`.
- Mientras es vista previa: `ferreterialibertad.asesorsebas.com` y `<meta name="robots" content="noindex">` en `index.html`. **Quitar el noindex** cuando tenga su dominio propio.

## Imagen para compartir

- `diseno/og.html` (1200×630, Anton + Archivo Black) → captura a `public/og.jpg` (~80 KB). Etiquetas OG en `index.html` con URL absoluta de `ferreterialibertad.asesorsebas.com`: **cambiarla al dominio propio** cuando exista y pasar la liga por el Depurador de Facebook (Volver a extraer). Si se cambia la imagen, versionarla (hoy `og.jpg?v=2`, desde el 3 dic por el cambio de entrega).

## Pendiente (estándar de sitios)

- Favicon e íconos, datos estructurados `LocalBusiness`, dominio propio.
- Horario completo, departamentos reales, foto del local, textos de la historia con el audio de Lizeth.
