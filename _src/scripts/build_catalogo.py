# -*- coding: utf-8 -*-
"""Extrae el catálogo público del snapshot interno de Emet3D.

No vuelca precios, costos ni stock. Solo nombre, tipo, tema, descripción
pública y foto. Las fotos se recortan con rembg y se guardan como PNG
transparentes 4:3, para que se integren al fondo negro de la página.
"""
import base64
import json
import re
import unicodedata
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
from rembg import remove, new_session

SNAP = Path(r"C:\Users\Hashem\AppData\Local\Emet3D\cache\catalogo_snapshot.json")
WEB = Path(r"D:\Emet3D\web")
IMG_OUT = WEB / "assets" / "img" / "catalogo"
DATA_OUT = Path(r"C:\Users\Hashem\Documents\deepseek-harness\default-workspace\catalogo_data.json")

TIPO_ORDER = ["Macetas", "Clickers", "Llaveros", "Figuras", "Decoración", "Recipientes"]
TIPO_MAP = {
    "Macetas": "Macetas",
    "Clickers": "Clickers",
    "Llaveros": "Llaveros",
    "Llaveros navideños": "Llaveros",
    "Navidad": "Decoración",
    "Pokemon": "Figuras",
    "Recipientes": "Recipientes",
}
TEMA_ORDER = ["Navidad", "Pokémon", "Minecraft", "Marvel"]

TIPO_DESC = {
    "Macetas": "Maceta impresa en 3D, con drenaje y terminación cuidada. Ideal para suculentas y plantas chicas.",
    "Clickers": "Clicker articulado impreso en 3D: se acciona con el dedo y vuelve solo. Ideal para regalar o coleccionar.",
    "Llaveros": "Llavero impreso en 3D, liviano y resistente, con detalles a todo color.",
    "Figuras": "Figura coleccionable de 15 cm, impresa en 3D y terminada a mano.",
    "Decoración": "Pieza navideña impresa en 3D para decorar la mesa, el árbol o regalar.",
    "Recipientes": "Recipiente impreso en 3D, con tapa o sin tapa según el modelo. Ideal para regalo o escritorio.",
}
TIPO_SEC_DESC = {
    "Macetas": "Macetas y materos con drenaje, para suculentas y plantas chicas.",
    "Clickers": "Piezas articuladas que hacen click: se accionan con el dedo y vuelven solas.",
    "Llaveros": "Llaveros livianos y resistentes, incluidos los modelos navideños.",
    "Figuras": "Figuras coleccionables de 15 cm, impresas por partes y terminadas a mano.",
    "Decoración": "Piezas de Navidad para la mesa, el árbol y el regalo.",
    "Recipientes": "Cajas y recipientes con tapa para regalo o escritorio.",
}

NAME_FIX = {
    "maceta corazon": "Maceta corazón",
    "maceta torsion": "Maceta torsión",
    "maceta cafe con plato": "Maceta café con plato",
    "caja corazon minecraft": "Caja corazón Minecraft",
    "llavero corazon minecraft": "Llavero corazón Minecraft",
    "llavero pareja corazon": "Llavero pareja corazón",
    "corazon con tapa liso": "Corazón con tapa liso",
    "corazon con tapa moño": "Corazón con tapa moño",
    "corazon sin tapa": "Corazón sin tapa",
    "llavero dragon": "Llavero dragón",
    "llavero dragon esqueleto": "Llavero dragón esqueleto",
    "llavero dragon minecraft": "Llavero dragón Minecraft",
    "llavero totem minecraft": "Llavero tótem Minecraft",
    "llavero herramientas minecraft": "Llavero herramientas Minecraft",
    "llavero capitan america marvel": "Llavero Capitán América Marvel",
    "llavero ironman marvel": "Llavero Iron Man Marvel",
    "llavero spiderman marvel": "Llavero Spider-Man Marvel",
    "llavero logo marvel": "Llavero logo Marvel",
    "llavero martillo marvel": "Llavero martillo Marvel",
    "llavero pareja wally eva": "Llavero pareja Wally y Eva",
    "icono chimuelo/furia luminosa": "Ícono Chimuelo / Furia Luminosa",
    "arbol de navidad completo": "Árbol de Navidad completo",
    "hombre de nieve": "Hombre de nieve",
    "bulbasaur 15cm": "Bulbasaur 15 cm",
    "charmander 15cm": "Charmander 15 cm",
    "gengar 15cm": "Gengar 15 cm",
    "pikachu 15cm": "Pikachu 15 cm",
    "squirtle 15cm": "Squirtle 15 cm",
}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or ""))
    return s.encode("ascii", "ignore").decode().lower()


def clean(s):
    s = unicodedata.normalize("NFC", str(s or ""))
    s = s.replace("\u00a0", " ").replace("\ufffd", " ")
    return re.sub(r"\s+", " ", s).strip()


def pretty_name(n):
    n = clean(n)
    key = n.lower().strip()
    if key in NAME_FIX:
        return NAME_FIX[key]
    if n and n[0].islower():
        n = n[0].upper() + n[1:]
    return n


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or "pieza"


def tema_de(categoria, nombre):
    n = norm(nombre)
    if categoria in ("Navidad", "Llaveros navideños"):
        return "Navidad"
    if categoria == "Pokemon":
        return "Pokémon"
    if categoria == "Clickers" and any(k in n for k in ("pokeball", "masterball", "ultraball")):
        return "Pokémon"
    if "minecraft" in n:
        return "Minecraft"
    if "marvel" in n:
        return "Marvel"
    return ""


def main():
    data = json.loads(SNAP.read_text(encoding="utf-8"))
    items = data.get("items") or []
    IMG_OUT.mkdir(parents=True, exist_ok=True)
    session = new_session("u2net")
    productos = []
    usados = set()

    for it in items:
        b64 = it.get("foto_b64")
        cat_src = clean(it.get("categoria"))
        nombre = pretty_name(it.get("nombre"))
        if not b64 or not cat_src or not nombre or cat_src not in TIPO_MAP:
            continue
        tipo = TIPO_MAP[cat_src]
        tema = tema_de(cat_src, nombre)
        code = clean(it.get("codigo")) or slug(nombre)
        code = re.sub(r"[^a-zA-Z0-9_-]", "", code).lower()
        base = code
        n = 2
        while base in usados:
            base = f"{code}-{n}"
            n += 1
        usados.add(base)

        try:
            im = Image.open(BytesIO(base64.b64decode(b64))).convert("RGB")
        except Exception:
            continue

        cut = remove(im, session=session, post_process_mask=True).convert("RGBA")
        bbox = cut.getbbox()
        if bbox:
            cut = cut.crop(bbox)
        lienzo = Image.new("RGBA", (760, 570), (0, 0, 0, 0))
        contained = ImageOps.contain(cut, (700, 500), Image.LANCZOS)
        lienzo.paste(contained, ((760 - contained.width) // 2, (570 - contained.height) // 2), contained)
        destino = IMG_OUT / f"{base}.png"
        lienzo.save(destino, "PNG", optimize=True)

        etiqueta = f"{tipo} · {tema}" if tema else tipo
        productos.append({
            "slug": base,
            "nombre": nombre,
            "tipo": tipo,
            "tipo_slug": slug(tipo),
            "tema": tema,
            "tema_slug": slug(tema) if tema else "",
            "categoria": tipo,
            "categoria_label": tipo,
            "categoria_slug": slug(tipo),
            "descripcion": TIPO_DESC.get(tipo, "Pieza impresa en 3D, hecha a pedido."),
            "img": f"assets/img/catalogo/{base}.png",
            "alt": f"{nombre} — {etiqueta} · pieza impresa en 3D",
        })

    productos.sort(key=lambda p: (
        TIPO_ORDER.index(p["tipo"]) if p["tipo"] in TIPO_ORDER else 99,
        p["nombre"].lower(),
    ))
    DATA_OUT.write_text(json.dumps(productos, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Productos:", len(productos))
    for t in TIPO_ORDER:
        print(f"  {t:14s} {sum(1 for p in productos if p['tipo']==t):3d}")
    for t in TEMA_ORDER:
        print(f"  tema {t:10s} {sum(1 for p in productos if p['tema']==t):3d}")
    total = sum((IMG_OUT / f"{p['slug']}.png").stat().st_size for p in productos)
    print("Peso imágenes:", round(total / 1024 / 1024, 2), "MB")


if __name__ == "__main__":
    main()
