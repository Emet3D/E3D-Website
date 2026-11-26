# emet3d — sitio web

Sitio estático de **emet3d**, taller de diseño e impresión 3D.
Hecho a medida, sin frameworks ni dependencias externas: se abre directamente en el
navegador y también funciona en cualquier hosting estático.

**Ubicación:** `D:\Emet3D\web`

---

## Cómo verlo

- Doble clic en `index.html`, o
- Doble clic en `abrir-sitio.bat`.

No hace falta instalar nada ni levantar un servidor. Para publicarlo, subí la raíz
(el HTML, `assets/`, `favicon.ico` y `_headers`) a Netlify, Vercel, Cloudflare Pages,
GitHub Pages o Hostinger. La carpeta `_src/` es material de trabajo y no se publica.

> Si el hosting soporta `_headers` (Netlify, Cloudflare Pages), tomá las cabeceras de
> seguridad de ese archivo. Si no, el CSP de cada HTML ya protege la página.

---

## Estructura

```
web/
├── index.html                  Home
├── catalogo.html               Catálogo: 74 piezas, filtros por tipo y tema
├── abrir-sitio.bat             Atajo para abrirlo en Windows
├── favicon.ico                 Ícono del sitio
├── _headers                    Cabeceras de seguridad (hosting estático)
├── README.md
├── .editorconfig
├── .gitignore
├── assets/
│   ├── css/estilos.css         Estilos, responsive y animaciones
│   ├── js/main.js              Interacciones y catálogo
│   └── img/
│       ├── inicio/             Hero, taller, orgánico y paramétrico
│       ├── marca/              Logos y favicon SVG
│       └── catalogo/           74 PNG transparentes 760 × 570
└── _src/                       Material de trabajo (no se publica)
    ├── diseno/                 Originales aportados
    ├── marca/                  Kit de marca completo
    ├── respaldo/               Catálogo anterior
    ├── scripts/                build_catalogo.py y build_pages.py
    └── README.md
```

---

## Catálogo

El catálogo público tiene **74 piezas** en 6 tipos y 4 temas:

| Tipo | Piezas |
|---|---:|
| Macetas | 14 |
| Clickers | 16 |
| Llaveros | 25 |
| Figuras | 5 |
| Decoración | 9 |
| Recipientes | 5 |

| Tema | Piezas |
|---|---:|
| Navidad | 14 |
| Pokémon | 8 |
| Minecraft | 8 |
| Marvel | 6 |

- **Filtros por tipo y por tema** (se combinan) y **búsqueda** por nombre,
  tipo, tema o descripción. Cada pieza aparece una sola vez.
- **Secciones por tipo** con título, descripción y contador; el filtro de tema
  reduce las piezas dentro de cada sección.
- **Ficha ampliada** al tocar una pieza: foto, categoría, descripción y botón para
  consultar por mail.
- **Sin precios**: el catálogo solo muestra lo que hace el taller. Cada ficha dice
  “Precio a consultar”. Cuando exista pasarela de pago se podrán agregar.
- **Instagram:** la ficha y el botón del catálogo abren el chat (https://ig.me/m/emet3d).
  El mensaje con el nombre de la pieza se copia al portapapeles, porque Instagram no
  permite precargar el texto: solo hay que pegarlo en la conversación.
- Si se entra desde un enlace del tipo `catalogo.html#seccion-macetas`, la página activa
  ese tipo automáticamente.

El catálogo se generó a partir del **snapshot del programa interno** de emet3d. Del
programa solo se exportaron **nombre, tipo, tema, descripción y foto**; no se copiaron
precios, costos, stock, credenciales ni datos de clientes.

---

## Responsive

Probado en Chrome/Edge headless en:

- **393 × 873** — POCO M7 Pro 5G (el objetivo principal).
- 360 × 800, 412 × 915, 768 × 1024, 1440 × 900.

Puntos resueltos:

- Navbar con menú móvil, hero y botones a ancho completo.
- Las **tarjetas de vista lateral** (orgánica y paramétrica) se ven también en celular:
  pasan a fluir debajo de la foto principal.
- Catálogo en **2 columnas** en celular y 3 en escritorio; filtros de tipo/tema que
  envuelven y buscador a ancho completo.
- Diálogo de producto con scroll interno y botón de cierre accesible.
- Sin scroll horizontal ni imágenes rotas en los anchos probados.

---

## Seguridad

Auditoría aplicada a esta carpeta:

- **CSP** en `index.html` y `catalogo.html`: solo recursos propios; scripts externos
  únicamente desde `assets/js/main.js` (no hay scripts inline).
- **Cabeceras** de seguridad en `_headers` (`nosniff`, `X-Frame-Options: DENY`,
  `Referrer-Policy`, `Permissions-Policy`).
- Los datos del catálogo se escriben con `textContent`, nunca con `innerHTML`.
- La ruta de la foto se valida contra `^assets/img/catalogo/[a-z0-9-]+\.png$` antes de
  abrir la ficha.
- Enlaces externos con `rel="noopener noreferrer"`.
- Sin formularios, cookies, analytics ni base de datos en el sitio: no hay superficie
  de entrada de usuario más allá del buscador (que no se refleja en el DOM).
- **No hay precios, costos, tokens ni archivos `.env`** en la carpeta publicada. El
  programa interno (`D:\Emet3D\app`) no forma parte del sitio y no se publica.

Recomendación: si el programa interno usa credenciales en `.env` o
`credentials.json`, no copies esos archivos a la web ni a un repositorio público.

---

## Paleta y logo

| Uso | Color |
|---|---|
| Fondo | `#000000` |
| Rosa principal (3, guion, títulos, botones) | `#F5C9C6` |
| Rosa muy claro (texto general) | `#F7EEEC` |
| Negro secundario (bloques) | `#292929` |

Los colores están una sola vez en `:root`, al principio de `assets/css/estilos.css`.

El logo es el **badge circular E3D**: anillo fino rosa, E y D en crema, 3 en rosa, guion
inferior y tipografía Bahnschrift con cortes. Hay una **versión compacta** para navbar,
pie y tamaños chicos. El nombre `emet3d` se escribe aparte, como texto. El kit completo
está en `_src/marca/`.

---

## Qué tiene la página

- **Inicio:** hero con el badge E3D, grilla en perspectiva, órbitas animadas y botones.
- **El taller:** una presentación directa: un año, una sola impresora y las
  condiciones de puntualidad, devolución y terminación. Sin fichas técnicas de la
  máquina.
- **Diseño orgánico:** ajolote frontal, vista lateral en tarjeta flotante.
- **Diseño paramétrico:** engranaje frontal, vista lateral en tarjeta flotante.
- **Altura de capa:** las medidas `0,16` y `0,20 mm` de las fichas son altura de capa,
  no diámetro de filamento. El PLA usado es de `1,75 mm`.
- **Catálogo destacado** con 4 piezas y accesos por categoría.
- **Catálogo completo** con filtros, búsqueda, secciones y ficha ampliada.
- **Flecha de secciones:** botón rosa fijo a la derecha. Avanza a la próxima sección
  con scroll animado y, en la última, se da vuelta para volver arriba. Centra el
  contenido debajo del navbar; si la sección es más alta que la pantalla, la alinea
  arriba. Muestra el contador (`01 / 06`) y, mientras viaja, el ícono gira y el botón
  se ilumina. En celular se oculta mientras estás en el hero para no tapar el botón
  “Conocer el taller”; aparece al scrollear. En el catálogo recorre las categorías
  visibles y se actualiza con los filtros.
- **Aparición al scrollear:** textos e imágenes entran con un fade, una subida suave
  y un zoom mínimo; el efecto se repite al volver a pasar por la sección.
- **Contacto:** mail e Instagram.

---

## Datos para personalizar

1. **Mail:** `hola@emet3d.com` (en `index.html` y `catalogo.html`). Reemplazalo por el real.
2. **Instagram:** `https://www.instagram.com/emet3d/`.
3. **Ubicación:** “Uruguay”.
4. **Textos:** todo el contenido está en los dos HTML.
5. **Productos:** el catálogo está generado en `catalogo.html` con atributos
   `data-cat`, `data-nombre`, `data-img` y `data-desc`.
6. **Precios:** no hay; cada ficha consulta. Se agregarán cuando haya pasarela de pago.

> Las figuras de Pokémon, Marvel, Minecraft y otros personajes se usan como fotos de
> productos existentes del taller. Si el sitio se publica, conviene revisar esos derechos
> de imagen.

---

## Cómo agregar o editar una pieza

**Opción manual (sin regenerar):**

1. Guardá la foto en `assets/img/catalogo/mi-pieza.png`, ideal 760 × 570 px, 4:3 y
   con fondo transparente.
2. En `catalogo.html`, dentro de la sección que corresponda, copiá un bloque
   `<button class="pieza" …>` y cambiá `data-tipo`, `data-tema`, `data-nombre`,
   `data-img`, `data-desc`, `data-cat`, el `src`/`alt` y los textos visibles.
3. Actualizá el `<sup>` del filtro, el contador de la sección, el total de “Todos”, el
   `data-cuenta` y el texto de la home (74 piezas).

**Opción recomendada (regenerar):** el catálogo se armó desde el snapshot interno con
los scripts `_src/scripts/build_catalogo.py` y `_src/scripts/build_pages.py`. Volver a
correrlos actualiza fotos, secciones y contadores sin editar a mano.

No hace falta tocar CSS ni JavaScript para una pieza nueva.

---

## Kit de marca (`_src/marca/`)

- `svg/logo-e3d.svg` — badge principal.
- `svg/logo-e3d-compacto.svg` — versión para tamaños chicos.
- `svg/logo-e3d-mono-crema|rosa|negro.svg` — monocromos.
- `svg/icono.svg` — ícono de app/favicon.
- `png/` — exportaciones con fondo transparente hasta 2048 px.
- `favicon.ico`, `logo-original.png`, `presentacion.png`, `presentacion.html`.
- Reglas de uso en `_src/marca/README.md`.

---

## Notas técnicas

- Sin CDN, sin fuentes externas, sin cookies: funciona offline.
- Tipografías del sistema (Bahnschrift para títulos, Segoe UI para texto).
- Imágenes con `loading="lazy"` salvo las críticas.
- El único JavaScript es `assets/js/main.js`, comentado en español.
- El ajolote y el engranaje son los diseños aportados por el taller; el catálogo usa
  fotos reales optimizadas del programa interno.
- La carpeta `_src/diseno/` guarda los originales y **no se publica**.
- El catálogo no muestra precios: solo piezas y una vía de consulta.
