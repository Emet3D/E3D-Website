# emet3d — kit de marca

Identidad visual de **emet3d**, taller de diseño e impresión 3D.
El logo es el **badge circular E3D**: anillo fino rosa, la E y la D en crema, el 3 en
rosa, el guion inferior y tipografía geométrica Bahnschrift con cortes en la E y la D.
El nombre `emet3d` se escribe aparte, como texto, y nunca se integra al logo.

Todo el material es vectorial (SVG) salvo las exportaciones PNG y el ícono `.ico`.

---

## Contenido

```
marca/
├── svg/
│   ├── logo-e3d.svg                 Badge principal
│   ├── logo-e3d-compacto.svg        Versión para tamaños chicos
│   ├── logo-e3d-mono-crema.svg      Monocromo rosa claro
│   ├── logo-e3d-mono-rosa.svg       Monocromo rosa
│   ├── logo-e3d-mono-negro.svg      Monocromo negro (para fondos claros)
│   └── icono.svg                    Ícono de app / favicon
├── png/                             Exportaciones transparentes
├── favicon.ico                      Ícono multiuso (16 a 256 px)
├── logo-original.png                Imagen original aportada
├── presentacion.png                 Lámina de identidad (1600 × 1060)
├── presentacion.html                La lámina, editable
└── README.md
```

No hay versiones con el nombre `emet3d` ni con la bajada "diseño e impresión 3D"
dentro del logo: el badge se usa solo.

---

## Paleta

| Uso | Color |
|---|---|
| Fondo | `#000000` |
| Rosa principal: anillo, **3**, guion, títulos, botones | `#F5C9C6` |
| Rosa muy claro: E, D, texto general | `#F7EEEC` |
| Negro secundario: bloques | `#292929` |

El **3**, el anillo y el guion siempre van en rosa; la **E** y la **D**, en rosa muy claro
(o negro en las versiones para fondos claros). El badge tiene un degradé muy sutil para
dar volumen; no se usan colores fuera de esta paleta.

---

## Tipografía

- **Bahnschrift Light** para el badge (E3D) y **Bahnschrift** para títulos, números y
  botones.
- **Segoe UI** para textos largos.
- El nombre `emet3d`, cuando se escribe, usa Bahnschrift con tracking amplio.

---

## Uso

- **Badge principal**: hero, portadas y piezas grandes. Mínimo 24 px de alto.
- **Badge compacto**: navbar, pie y tamaños chicos. Tiene los trazos más gruesos para
  que el anillo y las letras se lean.
- **Ícono**: app, favicon, avatar.
- **Monocromos**: para fondos claros o piezas de un solo color.

Reglas:

1. El logo es el **badge E3D**: no agregar el nombre, la bajada ni leyendas dentro.
2. No estirar, rotar, inclinar ni cambiar las proporciones.
3. No cambiar el orden E-3-D ni separar el guion del 3.
4. Sobre fondos claros usar `mono-negro`; sobre fondos oscuros, el badge principal.
5. En tamaños chicos usar el **badge compacto**; por debajo de 24 px, el ícono.
6. No agregar sombras, biseles ni contornos que no estén en estos archivos.

---

## Exportar

Con Inkscape instalado:

```bat
inkscape svg\logo-e3d.svg --export-type=png --export-filename=png\logo.png --export-width=2048 --export-background-opacity=0
```

El sitio ya usa:

- `assets/img/logo-e3d.svg` (hero)
- `assets/img/logo-e3d-compacto.svg` (navbar y pie)
- `assets/img/favicon.svg` y `favicon.ico`

Si cambiás el badge, actualizá esas copias y volvé a exportar los PNG.
