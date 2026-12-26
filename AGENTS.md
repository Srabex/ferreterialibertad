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

## Inventario y catálogo (9 dic 2026)

- Export de Microsip Punto de Venta 7.22 (2 licencias, red ligera): **3,639 artículos**, solo clave/nombre/U.med/línea (falta existencia, precio, costo, proveedor). 36% sin clave; 182 líneas (38% en "VARIAS"; la línea "ABRAZADERAS" es el default de altas sin clave: 373, solo 31 reales); 15 registros que no son producto (VENTA DIARIA, Z, ZZZ…: ¿factura global?).
- Catálogo limpio propuesto (familias por palabra clave, nombres corregidos, duplicados y pendientes marcados): "Catalogo Ferreteria Libertad 9 Dic - limpio v1.xlsx" (lo tiene Sebas; no está en el repo por ser dato del cliente). 14 familias.
- Cruce con etiquetas del anaquel 2 (97): ~30 exactas, ~40 existen sin marca/medida, ~25 no están en Microsip. El anaquel manda (marca, medida, ubicación); Microsip aporta clave e historial.
- Modelo de datos propuesto (variantes, unidades de venta metro/rollo, ubicaciones compartidas, existencias por ubicación bodega/piso, alias) y plan de captura: doc "Ferretería Libertad — plan del proyecto para Alonso" (https://claude.ai/artifact/2cRg5cSveC9piFFWnFekqd).
- Captura: cierran la tienda 2 días después del 26 dic; 2 parejas, foto + audio por entrepaño; procesamos la noche del día 1.

## Dominio propio (26 dic 2026)
- **ferreterialibertad.com** (comprado por Sebas en Cloudflare). `wrangler.jsonc` declara `routes` con `custom_domain` para la raíz, `www` y la vista previa vieja `ferreterialibertad.asesorsebas.com` (se deja para que las ligas viejas sigan sirviendo).
- `index.html` ya sin `noindex`: canonical a `https://ferreterialibertad.com/`, OG/Twitter con URLs del dominio nuevo, datos estructurados `HardwareStore` (sin calificación: Google no acepta reseñas propias de negocios locales). Se quitó la nota "Departamentos de muestra" y el enlace "Acceso equipo" al panel de muestra (cuando exista la app real de Alonso, se enlaza ahí).
- `negro.html`, `panel/` y `propuesta/` siguen con `noindex` y bloqueados en `robots.txt`. `sitemap.xml` solo con la portada.
- Íconos: `favicon.ico`, `favicon-32.png`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` y `site.webmanifest`, todos del personaje tornillo recortado del logo vector (`marca/logo-libertad.svg`), sobre círculo blanco y fondo rojo #ED1C24. Es el mismo ícono que usa la app de inventario de Alonso.
- Falta: Depurador de Facebook para la URL nueva, liga en Google Maps/Instagram/Facebook, horario completo y departamentos reales.

## Rojo profundo (26 dic 2026)
- Decisión de Sebas: el rojo de marca pasa de #ED1C24 a **#C8102E** (rojo profundo: menos chillante y mejor contraste con texto blanco). Se cambió en `index.html`, `negro.html` (`--red`, `theme-color`), `site.webmanifest`, y se recoloreó el rojo de `logo.webp`, `pj-llave.png`, `pj-tornillo.png` y todos los íconos del tornillo. El logo vector original (`marca/logo-libertad.svg`) se queda como archivo histórico.
- Redes (26 dic): página de Facebook "Ferretería Libertad" (facebook.com/profile.php?id=61598211836195, categoría Ferretería, correo ferreterialibertad85@gmail.com), foto de perfil del tornillo y portada en rojo profundo. Falta conectar WhatsApp (código al número de Liz) e Instagram.
- Redes en el sitio (26 dic): pie de página con botones a Instagram (instagram.com/ferreterialibertad85) y Facebook (facebook.com/profile.php?id=61598211836195), íconos `#ig` y `#fb` en el sprite, y `sameAs` en los datos estructurados. Instagram es cuenta de Negocio (Ferretería), conectada a la página y dentro del portafolio comercial "Ferretería Libertad" en Meta.
- WhatsApp oficial (26 dic): **+52 614 554 6562** (`const WA` en index.html y negro.html; `contactPoint` en datos estructurados). El fijo (614) 416 3777 es solo para llamadas locales. Antes se usaba el WhatsApp de Liz (614 119 9136).

## Historia corregida (26 dic 2026)
- Línea de tiempo oficial (igual en sitio, redes y manual): 1960 papá abre Ferretería Anchondo en el centro · 15 may 1985 nace Ferretería Libertad · oct 2006 llegan a Pekín y Mirador.
- "Papá" = el papá de Raúl (el abuelo de Liz); se dice "papá" porque Raúl sigue al mando. Ya no usar "abuelo" ni "hace cinco años"/2021.
