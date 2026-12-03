# Ferretería Libertad — notas técnicas

Contexto del cliente: ficha `claude/clientes/ferreteria-libertad.md` en el proyecto "Asesor Sebas".

## Qué es

- Sitio estático (HTML/CSS/JS sin compilación) en `public/`, servido por Cloudflare Workers con `assets` (`wrangler.jsonc`). Modelo Luigi's Clean.
- `public/index.html`: página de inicio. Los botones de WhatsApp toman el número de la constante `WA` (hoy el WhatsApp de Lizeth, 526141199136) y el mensaje de `data-msg`.
- `public/panel/index.html`: **panel de muestra** con datos inventados en memoria (inventario, pedidos a proveedores, clientes, cotizaciones; caja y factura como etapa 3). No guarda nada. Cuando se construya de verdad: Worker + D1 + login por código (Resend) o Access.
- `marca/`: logo original (PDF de CorelDRAW, vector), exportes PNG transparente y SVG. El logo **no se cambia**. Colores: rojo #ED1C24, negro #231F20, blanco; fondos grandes en rojo profundo (#a8191e → #8e1418).
- `public/pj-llave.png`, `public/pj-tornillo.png`: personajes recortados del logo para el encabezado.

## Publicación

- Worker `ferreterialibertad`. Cloudflare: Import a repository, build command vacío, deploy `npx wrangler deploy`, producción en `main`.
- Mientras es vista previa: `ferreterialibertad.asesorsebas.com` y `<meta name="robots" content="noindex">` en `index.html`. **Quitar el noindex** cuando tenga su dominio propio.

## Imagen para compartir

- `diseno/og.html` (1200×630, Anton + Archivo Black) → captura a `public/og.jpg` (~80 KB). Etiquetas OG en `index.html` con URL absoluta de `ferreterialibertad.asesorsebas.com`: **cambiarla al dominio propio** cuando exista y pasar la liga por el Depurador de Facebook (Volver a extraer). Si se cambia la imagen, versionarla (`og.jpg?v=2`).

## Pendiente (estándar de sitios)

- Favicon e íconos, datos estructurados `LocalBusiness`, dominio propio.
- Horario completo, departamentos reales, foto del local, textos de la historia con el audio de Lizeth.
