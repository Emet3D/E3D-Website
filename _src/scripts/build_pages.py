# -*- coding: utf-8 -*-
"""Genera catalogo.html a partir del catálogo público extraído del programa interno.

No incluye precios, costos ni stock: solo las piezas que hace el taller.
Filtros en dos ejes: tipo (macetas, clickers, llaveros, figuras, decoración,
recipientes) y tema (Navidad, Pokémon, Minecraft, Marvel). Cada pieza aparece
una sola vez; los ejes se combinan.
"""
import html
import json
from collections import Counter
from pathlib import Path

WEB = Path(r"D:\Emet3D\web")
DATA = Path(r"C:\Users\Hashem\Documents\deepseek-harness\default-workspace\catalogo_data.json")

TIPO_ORDER = ["Macetas", "Clickers", "Llaveros", "Figuras", "Decoración", "Recipientes"]
TEMA_ORDER = ["Navidad", "Pokémon", "Minecraft", "Marvel"]
TIPO_SEC_DESC = {
    "Macetas": "Macetas y materos con drenaje, para suculentas y plantas chicas.",
    "Clickers": "Piezas articuladas que hacen click: se accionan con el dedo y vuelven solas.",
    "Llaveros": "Llaveros livianos y resistentes, incluidos los modelos navideños.",
    "Figuras": "Figuras coleccionables de 15 cm, impresas por partes y terminadas a mano.",
    "Decoración": "Piezas de Navidad para la mesa, el árbol y el regalo.",
    "Recipientes": "Cajas y recipientes con tapa para regalo o escritorio.",
}


def e(v):
    return html.escape(str(v), quote=True)


def main():
    productos = json.loads(DATA.read_text(encoding="utf-8"))
    total = len(productos)
    por_tipo = Counter(p["tipo"] for p in productos)
    por_tema = Counter(p["tema"] for p in productos if p["tema"])
    tipo_slug = {p["tipo"]: p["tipo_slug"] for p in productos}
    tema_slug = {p["tema"]: p["tema_slug"] for p in productos if p["tema"]}

    # --- filtros, eje tipo ------------------------------------------------
    filtros_tipo = [
        f'<button class="filtro" type="button" data-filtro-tipo="todos" aria-pressed="true">'
        f'Todos<sup>{total}</sup></button>'
    ]
    for tipo in TIPO_ORDER:
        n = por_tipo.get(tipo, 0)
        if not n:
            continue
        filtros_tipo.append(
            f'<button class="filtro" type="button" data-filtro-tipo="{e(tipo_slug[tipo])}" aria-pressed="false">'
            f'{e(tipo)}<sup>{n}</sup></button>'
        )

    # --- filtros, eje tema ------------------------------------------------
    filtros_tema = [
        f'<button class="filtro" type="button" data-filtro-tema="todos" aria-pressed="true">'
        f'Todos<sup>{total}</sup></button>'
    ]
    for tema in TEMA_ORDER:
        n = por_tema.get(tema, 0)
        if not n:
            continue
        filtros_tema.append(
            f'<button class="filtro" type="button" data-filtro-tema="{e(tema_slug[tema])}" aria-pressed="false">'
            f'{e(tema)}<sup>{n}</sup></button>'
        )

    # --- secciones y tarjetas --------------------------------------------
    secciones = []
    for tipo in TIPO_ORDER:
        items = [p for p in productos if p["tipo"] == tipo]
        if not items:
            continue
        cards = []
        for p in items:
            tema = p["tema"]
            etiqueta = f'{tipo} · {tema}' if tema else tipo
            cards.append(f'''          <button class="pieza" type="button" data-tipo="{e(p['tipo_slug'])}" data-tema="{e(p['tema_slug'])}"
            data-tema-label="{e(tema)}" data-nombre="{e(p['nombre'])}"
            data-img="{e(p['img'])}"
            data-desc="{e(p['descripcion'])}"
            data-cat="{e(etiqueta)}"
            aria-label="Ver {e(p['nombre'])}">
            <figure class="pieza__foto">
              <img src="{e(p['img'])}" alt="{e(p['alt'])}" width="760" height="570" loading="lazy" decoding="async">
            </figure>
            <span class="pieza__cuerpo">
              <span><span class="pieza__nombre">{e(p['nombre'])}</span><span class="pieza__cat">{e(tipo)}{f' · {e(tema)}' if tema else ''}</span></span>
              <span class="pieza__flecha"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18L18 6M9 6h9v9"/></svg></span>
            </span>
          </button>''')
        secciones.append(f'''      <!-- Sección {e(tipo)} -->
      <section class="catalogo-seccion" data-reveal data-seccion="{e(tipo)}" data-tipo="{e(tipo_slug[tipo])}" id="seccion-{e(tipo_slug[tipo])}">
        <header class="catalogo-seccion__cabecera">
          <h2 class="catalogo-seccion__titulo">{e(tipo)} <sup data-seccion-cuenta>{len(items)}</sup></h2>
          <p class="catalogo-seccion__desc">{e(TIPO_SEC_DESC.get(tipo, "Piezas impresas en 3D, hechas a pedido."))}</p>
        </header>
        <div class="rejilla rejilla--catalogo">
{chr(10).join(cards)}
        </div>
      </section>''')

    html_doc = f'''<!DOCTYPE html>
<html lang="es-UY">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <!-- Seguridad: el sitio solo carga recursos propios; no hay scripts inline. -->
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>Catálogo — emet3d</title>
  <meta name="description" content="Catálogo de emet3d: macetas, clickers, llaveros, figuras, decoración navideña y recipientes impresos en 3D a pedido. Precios a consultar.">
  <meta name="theme-color" content="#000000">
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" href="assets/img/marca/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/estilos.css">
</head>
<body>
  <!-- Catálogo de emet3d. Lo genero con _src/scripts/build_pages.py;
       si toco una pieza a mano, después actualizo el contador. -->
  <a class="salto-contenido" href="#catalogo">Saltar al contenido</a>

  <div class="grano" aria-hidden="true"></div>
  <div class="vineta" aria-hidden="true"></div>
  <div class="luz-cursor" aria-hidden="true"></div>
  <div class="progreso" aria-hidden="true"><span class="progreso__barra"></span></div>

  <!-- Navegación principal -->
  <header class="nav">
    <a class="marca" href="index.html" aria-label="emet3d — inicio">
      <img class="marca__logo" src="assets/img/marca/logo-e3d-compacto.svg" alt="E3D" width="400" height="400">
    </a>
    <nav class="nav__links" aria-label="Navegación principal">
      <a href="index.html">Inicio</a>
      <a href="catalogo.html" aria-current="page">Catálogo</a>
      <a href="index.html#taller">El taller</a>
      <a class="nav__cta" href="index.html#contacto">Hablemos</a>
    </nav>
    <button class="nav__burger" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-movil">
      <span></span><span></span>
    </button>
  </header>

  <div class="menu-movil" id="menu-movil">
    <a href="index.html"><span>01</span>Inicio</a>
    <a href="catalogo.html"><span>02</span>Catálogo</a>
    <a href="index.html#taller"><span>03</span>El taller</a>
    <a href="index.html#organico"><span>04</span>Diseño</a>
    <a href="index.html#contacto"><span>05</span>Hablemos</a>
    <p class="menu-movil__pie">Diseño e impresión 3D · Uruguay</p>
  </div>

  <!-- Flecha flotante: avanza a la próxima sección del catálogo -->
  <button class="flecha-scroll" type="button" aria-label="Ir a la siguiente sección">
    <span class="flecha-scroll__aro" aria-hidden="true"></span>
    <span class="flecha-scroll__badge" data-flecha-badge>01 / 07</span>
    <svg class="flecha-scroll__icono" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v15M6 13l6 6 6-6"/></svg>
  </button>

  <main id="catalogo">
    <!-- Cabecera del catálogo -->
    <section class="cabecera-pagina">
      <div class="wrap cabecera-pagina__interior">
        <p class="eyebrow">Catálogo · Piezas a pedido</p>
        <div class="cabecera-pagina__fila">
          <h1 class="display">Piezas impresas,<br><em>una por una</em>.</h1>
          <p class="parrafo">
            Todo lo que ves se imprime cuando lo pedís. Elegí una pieza, tocá para ver el
            detalle y escribinos: ajustamos color, tamaño y terminación.
          </p>
        </div>
        <p class="catalogo-nota">
          Mostramos las piezas que hacemos. Los precios se cotizan según el modelo, el color
          y la cantidad: escribinos y te pasamos una propuesta.
        </p>

        <!-- Buscador, filtros por tipo/tema y contador -->
        <div class="catalogo-barra">
          <div class="buscador">
            <label class="visualmente-oculto" for="buscar">Buscar una pieza</label>
            <input id="buscar" type="search" placeholder="Buscar una pieza..." autocomplete="off" spellcheck="false">
          </div>
          <p class="cuenta" aria-live="polite"><b data-cuenta>{total}</b> <span data-cuenta-label>piezas en el catálogo</span></p>
          <div class="filtros">
            <div class="filtros__fila">
              <span class="filtros__rotulo">Tipo</span>
              <div class="filtros__grupo" role="group" aria-label="Filtrar por tipo">
                {' '.join(filtros_tipo)}
              </div>
            </div>
            <div class="filtros__fila">
              <span class="filtros__rotulo">Tema</span>
              <div class="filtros__grupo" role="group" aria-label="Filtrar por tema">
                {' '.join(filtros_tema)}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Secciones del catálogo -->
    <div class="wrap catalogo-lista" id="catalogo-lista">
{chr(10).join(secciones)}
      <p class="catalogo-vacio" hidden>No encontramos piezas con esa búsqueda o esos filtros. Probá con otra combinación o escribinos.</p>

      <div class="catalogo-cta" data-reveal>
        <div>
          <h2 class="display">¿No encontrás lo que buscás?</h2>
          <p>Diseñamos tu pieza desde cero: contanos qué necesitás y te pasamos una propuesta con plazo y opciones.</p>
          <p class="catalogo-ig-nota">Se abre el chat de Instagram con el mensaje copiado; solo pegalo.</p>
        </div>
        <a class="btn" href="https://ig.me/m/emet3d" target="_blank" rel="noopener noreferrer" data-ig-mensaje="¡Hola emet3d! Vengo del catálogo. Quería consultar por una pieza. ¿Me ayudás?">
          Pedir por Instagram
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
        </a>
      </div>
    </div>
  </main>

  <!-- Pie de página -->
  <footer class="pie">
    <div class="wrap">
      <div class="pie__fila">
        <a class="pie__marca" href="index.html" aria-label="emet3d">
          <img src="assets/img/marca/logo-e3d-compacto.svg" alt="E3D" width="400" height="400">
        </a>
        <nav class="pie__links" aria-label="Enlaces del pie">
          <a href="index.html">Inicio</a>
          <a href="catalogo.html">Catálogo</a>
          <a href="index.html#taller">El taller</a>
          <a href="index.html#organico">Diseño</a>
          <a href="index.html#contacto">Contacto</a>
          <a href="https://www.instagram.com/emet3d/" target="_blank" rel="noopener noreferrer">Instagram</a>
        </nav>
      </div>
      <div class="pie__legal">
        <span>© <span data-anio>2026</span> emet3d — Diseño e impresión 3D</span>
        <span>Hecho en Uruguay · Impreso capa por capa</span>
      </div>
    </div>
  </footer>

  <!-- Ficha ampliada de cada pieza (sin precios) -->
  <dialog class="dialogo" id="dialogo-pieza" aria-labelledby="dialogo-titulo">
    <button class="dialogo__cerrar" type="button" aria-label="Cerrar">
      <svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>
    </button>
    <div class="dialogo__grid">
      <div class="dialogo__foto"><img alt=""></div>
      <div class="dialogo__info">
        <span class="etiqueta" data-dialogo-cat></span>
        <h3 id="dialogo-titulo" data-dialogo-titulo></h3>
        <p data-dialogo-desc></p>
        <p class="dialogo__nota">Precio a consultar · Impresión FDM · PLA o PETG · Colores y tamaños a elección</p>
        <p class="dialogo__ig">Al tocar, se copia el mensaje y se abre el chat de Instagram: solo pegalo.</p>
        <a class="btn" data-dialogo-cta data-ig-mensaje="" href="https://ig.me/m/emet3d" target="_blank" rel="noopener noreferrer">Pedir por Instagram
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>
        </a>
      </div>
    </div>
  </dialog>

  <div class="aviso-copiado" data-aviso role="status" aria-live="polite"></div>

  <script src="assets/js/main.js" defer></script>
</body>
</html>
'''
    (WEB / "catalogo.html").write_text(html_doc, encoding="utf-8")
    print("catalogo.html generado:", total, "productos")
    for tipo in TIPO_ORDER:
        print(f"  {tipo:14s} {por_tipo.get(tipo, 0):3d}")
    for tema in TEMA_ORDER:
        print(f"  tema {tema:10s} {por_tema.get(tema, 0):3d}")


if __name__ == "__main__":
    main()
