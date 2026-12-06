"""Pruebas del enrutado por voz.

Lo que de verdad protegen: `resolve_locale` en Python es un CALCO de
`resolveLocale` en src/lib/i18n/locale.ts. Si una de las dos cambia y la otra
no, el frontend siembra las tiendas de un idioma y la voz añade productos de
otro — y el usuario acaba con items cuyo producto su app no conoce. Es un fallo
silencioso: nada peta, simplemente aparecen listas raras.

Se ejecutan en CI (ver .github/workflows/validate.yml). No necesitan Home
Assistant: routing.py no lo importa, a propósito.
"""
from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_routing():
    spec = importlib.util.spec_from_file_location(
        "routing", ROOT / "custom_components" / "tucompra" / "routing.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


routing = _load_routing()


# --- resolve_locale ------------------------------------------------------

def test_espanol_y_cooficiales():
    # eu/ca/gl van al catálogo español a propósito: el proyecto nace en Euskadi
    # y un HA en euskera no espera ver Tesco.
    for lang in ("es", "eu", "ca", "gl"):
        assert routing.resolve_locale(lang, None) == "es", lang
    assert routing.resolve_locale("es-ES", "ES") == "es"


def test_ingles_britanico_vs_americano():
    assert routing.resolve_locale("en", "GB") == "en"
    assert routing.resolve_locale("en", "US") == "us"
    assert routing.resolve_locale("en-US", "US") == "us"
    # Sin país reportado por HA cae al británico. Es lo mismo que hace el
    # frontend, y que coincidan importa más que acertar.
    assert routing.resolve_locale("en", None) == "en"


def test_ingles_australia():
    # en+AU no es el catálogo británico: la cesta (capsicum, mince, Vegemite)
    # y las tiendas (Woolworths, Coles) son otras.
    assert routing.resolve_locale("en", "AU") == "au"
    assert routing.resolve_locale("en-AU", "AU") == "au"
    # Sin país sigue siendo Reino Unido.
    assert routing.resolve_locale("en", None) == "en"


def test_resto_de_idiomas():
    assert routing.resolve_locale("fr", "FR") == "fr"
    assert routing.resolve_locale("de", "DE") == "de"
    assert routing.resolve_locale("de-CH", None) == "de"
    assert routing.resolve_locale("pt", "BR") == "br"
    assert routing.resolve_locale("pt-BR", None) == "br"
    assert routing.resolve_locale("tr", "TR") == "tr"
    assert routing.resolve_locale("tr-TR", None) == "tr"


def test_idioma_no_soportado_cae_al_ingles():
    for lang in ("it", "nl", "pl", "zz", "", None):
        assert routing.resolve_locale(lang, None) == "en", lang


def test_default_locale_coincide_con_el_frontend():
    """DEFAULT_LOCALE debe ser el mismo en Python y en TypeScript."""
    ts = (ROOT / "src" / "lib" / "i18n" / "locale.ts").read_text(encoding="utf-8")
    m = re.search(r"DEFAULT_LOCALE:\s*Locale\s*=\s*'([a-z]+)'", ts)
    assert m, "no se encontró DEFAULT_LOCALE en locale.ts"
    assert routing.DEFAULT_LOCALE == m.group(1), (
        f"Python usa {routing.DEFAULT_LOCALE!r} y el frontend {m.group(1)!r}"
    )


# --- catalog_for ---------------------------------------------------------

CATALOG = {
    "categories": [
        {"id": "far-medicacion", "typeId": "farmacia"},
        {"id": "sup-lacteos", "typeId": "supermercado"},
    ],
    "locales": {
        "es": {
            "products": [{"id": "p-para", "name": "Paracetamol", "categoryId": "far-medicacion"}],
            "stores": [{"id": "farmacia", "name": "Farmacia", "typeId": "farmacia"}],
        },
        "en": {
            "products": [{"id": "uk-p-paracetamol", "name": "Paracetamol", "categoryId": "far-medicacion"}],
            "stores": [{"id": "uk-boots", "name": "Boots", "typeId": "farmacia"}],
        },
    },
}


def test_aplana_al_locale_pedido():
    flat = routing.catalog_for(CATALOG, "en", "GB")
    assert [s["id"] for s in flat["stores"]] == ["uk-boots"]
    assert [p["id"] for p in flat["products"]] == ["uk-p-paracetamol"]
    # Las categorías son comunes: no dependen del idioma.
    assert flat["categories"] == CATALOG["categories"]

    flat_es = routing.catalog_for(CATALOG, "es", "ES")
    assert [s["id"] for s in flat_es["stores"]] == ["farmacia"]


def test_locale_ausente_cae_al_default():
    # 'fr' no está en este catálogo de prueba → debe caer al inglés, no petar.
    flat = routing.catalog_for(CATALOG, "fr", "FR")
    assert [s["id"] for s in flat["stores"]] == ["uk-boots"]


def test_formato_plano_antiguo_no_revienta():
    viejo = {"products": [], "categories": [], "stores": []}
    assert routing.catalog_for(viejo, "en", "GB") == viejo


# --- resolve con el catálogo del idioma ----------------------------------

def test_la_voz_enruta_al_catalogo_de_su_idioma():
    """"Paracetamol" en un HA inglés debe ir a Boots, no a la Farmacia española.

    Es el fallo original: el backend solo llevaba el catálogo español, así que
    un usuario inglés no obtenía nada.
    """
    snap = {"lists": {}, "customProducts": [], "customStores": [], "defaultStores": {}}
    res = routing.resolve("paracetamol", snap, routing.catalog_for(CATALOG, "en", "GB"))
    assert res["product"]["id"] == "uk-p-paracetamol"
    assert res["type_id"] == "farmacia"
    assert res["store_id"] == "uk-boots"

    res_es = routing.resolve("paracetamol", snap, routing.catalog_for(CATALOG, "es", "ES"))
    assert res_es["store_id"] == "farmacia"


def test_producto_desconocido_va_a_la_bandeja():
    snap = {"lists": {}, "customProducts": [], "customStores": [], "defaultStores": {}}
    res = routing.resolve("zzzz-no-existe", snap, routing.catalog_for(CATALOG, "en", "GB"))
    assert res["product"] is None
    assert res["store_id"] is None       # → el llamante lo manda a inbox


# --- el catálogo exportado (si el build lo ha generado) -------------------

def test_exacto_gana_a_empieza_por():
    """Pedir "pan" por voz daba "Panceta".

    Ambos empiezan por "pan" (score 4) y ganaba el primero del catálogo. El
    tramo exacto (5) es lo que lo arregla. Si alguien lo quita, esto salta.
    """
    assert routing._score("pan", "pan") == routing.MatchScore(5, 0)
    assert routing._score("panceta", "pan") == routing.MatchScore(4, 0)
    productos = [
        {"id": "panceta", "name": "Panceta", "categoryId": "car-cerdo"},
        {"id": "pan", "name": "Pan", "categoryId": "pan-pan"},
    ]
    assert routing.match_product("pan", productos)["id"] == "pan"
    # Y con el catálogo al revés, para que no dependa del orden.
    assert routing.match_product("pan", list(reversed(productos)))["id"] == "pan"


def test_a_igual_puntuacion_gana_el_nombre_mas_corto():
    productos = [
        {"id": "largo", "name": "Leche condensada azucarada", "categoryId": "sup-lacteos"},
        {"id": "corto", "name": "Leche entera", "categoryId": "sup-lacteos"},
    ]
    # Los dos empiezan por "leche": debe ganar el más corto, no el orden.
    assert routing.match_product("leche", productos)["id"] == "corto"


def _cat(productos):
    return {"categories": [{"id": "pan-pan", "typeId": "panaderia"}],
            "locales": {"en": {"products": productos, "stores": []}}}


def test_tomate_fresco_reutiliza_tomate():
    """Lo dicho puede ser más largo que el producto que ya existe.

    "tomate fresco" no cabe dentro de "Tomate", pero "Tomate" es el principio
    de lo dicho. La línea tiene que quedarse con ese id, que es el que ya
    tiene el emoji o la foto.
    """
    productos = [
        {"id": "rosa", "name": "Tomate rosa", "categoryId": "pan-pan"},
        {"id": "tomate-casa", "name": "Tomate", "categoryId": "pan-pan"},
        {"id": "cherry", "name": "Tomate cherry", "categoryId": "pan-pan"},
        {"id": "zumo", "name": "Zumo de tomate", "categoryId": "pan-pan"},
    ]
    snap = {"customProducts": [{"id": "tomate-casa", "name": "Tomate"}]}
    catalogo = _cat(productos)
    fresco = routing.resolve("tomate fresco", snap, routing.catalog_for(catalogo, "en", "GB"))
    assert fresco["product"]["id"] == "tomate-casa"
    assert fresco["alternatives"] == []
    cherry = routing.resolve("Tomate cherry", snap, routing.catalog_for(catalogo, "en", "GB"))
    assert cherry["product"]["id"] == "cherry"
    zumo = routing.resolve("zumo de tomate", snap, routing.catalog_for(catalogo, "en", "GB"))
    assert zumo["product"]["id"] == "zumo"
    solo_tomate = routing.resolve(
        "zumo de tomate",
        {"customProducts": [{"id": "tomate-casa", "name": "Tomate"}]},
        routing.catalog_for(_cat([]), "en", "GB"),
    )
    assert solo_tomate["product"] is None
    # Sin un "Tomate" suelto, no se cuelga del rosa.
    solo_semilla = routing.resolve(
        "tomate fresco", {}, routing.catalog_for(_cat(productos[0:1] + productos[2:]), "en", "GB")
    )
    assert solo_semilla["product"] is None
    # El nombre exacto le gana a los que solo empiezan por "tomate".
    corto = routing.match_product("tomate", productos)
    assert corto["id"] == "tomate-casa"
    empatados = routing.match_scored("tomate", productos[0:1] + productos[2:3])
    assert routing.reuse_name(empatados) is None
    uno = routing.match_scored("tomate fresco", [{"id": "t", "name": "Tomate"}])
    assert routing.reuse_name(uno) == "Tomate"


def test_prefijo_mas_largo_gana_al_corto():
    productos = [
        {"id": "corto", "name": "Tomate", "categoryId": "pan-pan"},
        {"id": "rosa", "name": "Tomate rosa", "categoryId": "pan-pan"},
    ]
    assert routing.match_product("tomate rosa maduro", productos)["id"] == "rosa"
    assert routing._score("tomate", "tomate fresco") == routing.MatchScore(1, 1)
    assert routing._score("tomate rosa", "tomate fresco") == routing.MatchScore(-1, 0)
    assert routing._score("pan", "panceta") == routing.MatchScore(-1, 0)


def test_solo_es_ambiguo_si_hay_empate():
    """Alternativas = las que EMPATAN con el ganador, no cualquier coincidencia.

    Si valiera cualquiera, "leche" (exacta) saldría ambigua por "Chocolate con
    leche" y Assist recitaría alternativas en cada frase. Comprobado con el
    catálogo real: "milk" traía ['Milk chocolate bar', 'Oat milk'].
    """
    productos = [
        {"id": "pan", "name": "Pan", "categoryId": "pan-pan"},
        {"id": "panceta", "name": "Panceta", "categoryId": "pan-pan"},
    ]
    res = routing.resolve("pan", {}, routing.catalog_for(_cat(productos), "en", "GB"))
    assert res["product"]["id"] == "pan"
    # "Pan" es exacto (5) y "Panceta" solo empieza por (4): no hay duda.
    assert res["alternatives"] == []


def test_alternativas_cuando_empatan_de_verdad():
    productos = [
        {"id": "entera", "name": "Leche entera", "categoryId": "pan-pan"},
        {"id": "desnatada", "name": "Leche desnatada", "categoryId": "pan-pan"},
    ]
    res = routing.resolve("leche", {}, routing.catalog_for(_cat(productos), "en", "GB"))
    # Ninguna es exacta y ambas empiezan por "leche" (4): duda real.
    assert res["product"]["id"] == "entera"          # gana la más corta
    assert res["alternatives"] == ["Leche desnatada"]


def test_tienda_nombrada_manda_sobre_la_por_defecto():
    cat = {
        "categories": [{"id": "sup-lacteos", "typeId": "supermercado"}],
        "products": [{"id": "leche", "name": "Leche", "categoryId": "sup-lacteos"}],
        "stores": [
            {"id": "eroski", "name": "Eroski", "typeId": "supermercado"},
            {"id": "amazon", "name": "Amazon", "typeId": "supermercado"},
        ],
    }
    snap = {"defaultStores": {"supermercado": "eroski"}, "customStores": [], "customProducts": []}
    res = routing.resolve("leche", snap, cat, store_name="Amazon")
    assert res["store_id"] == "amazon"
    assert res["store_alternatives"] == []


def test_tienda_desconocida_no_elige_otra():
    cat = {
        "categories": [{"id": "sup-lacteos", "typeId": "supermercado"}],
        "products": [{"id": "leche", "name": "Leche", "categoryId": "sup-lacteos"}],
        "stores": [{"id": "eroski", "name": "Eroski", "typeId": "supermercado"}],
    }
    res = routing.resolve("leche", {}, cat, store_name="Amazon")
    assert res["store_id"] is None
    assert res["store_alternatives"] == []


def test_las_alternativas_no_repiten_nombre():
    """El mismo nombre puede estar en dos secciones (súper y panadería). Assist
    diciendo "también encontré Bread rolls, Bread rolls" queda a medio hacer."""
    productos = [
        {"id": "a", "name": "Bread rolls", "categoryId": "pan-pan"},
        {"id": "b", "name": "Bread rolls", "categoryId": "pan-pan"},
        {"id": "c", "name": "Bread sticks", "categoryId": "pan-pan"},
    ]
    res = routing.resolve("bread", {}, routing.catalog_for(_cat(productos), "en", "GB"))
    assert res["alternatives"].count("Bread rolls") <= 1


def test_el_pan_generico_existe_en_todos_los_idiomas():
    """Había una docena de tipos de pan pero ninguno genérico, así que pedir
    "pan" acababa en cualquier otra cosa."""
    path = ROOT / "custom_components" / "tucompra" / "catalog.json"
    if not path.exists():
        return
    cat = json.loads(path.read_text(encoding="utf-8"))
    snap = {"lists": {}, "customProducts": [], "customStores": [], "defaultStores": {}}
    for lang, cc, termino, esperado in [
        ("es", "ES", "pan", "Pan"), ("en", "GB", "bread", "Bread"),
        ("en", "AU", "bread", "Bread"),
        ("fr", "FR", "pain", "Pain"), ("de", "DE", "brot", "Brot"),
        ("pt", "BR", "pão", "Pão"),
        ("tr", "TR", "ekmek", "Ekmek"),
    ]:
        res = routing.resolve(termino, snap, routing.catalog_for(cat, lang, cc))
        assert res["product"] is not None, f"{termino!r} no casa en {lang}"
        assert res["product"]["name"] == esperado, (
            f"{lang}: {termino!r} → {res['product']['name']!r}, se esperaba {esperado!r}"
        )


def test_el_ejemplo_del_readme_existe_en_todos_los_idiomas():
    """El README documenta `name: milk`. Que exista de verdad.

    El ejemplo era "toilet paper" y NO estaba en el catálogo británico —ahí es
    "toilet roll"—, siendo el británico justo el idioma por defecto. O sea que
    el ejemplo documentado no funcionaba para quien lo copiara tal cual.
    """
    path = ROOT / "custom_components" / "tucompra" / "catalog.json"
    if not path.exists():
        return
    cat = json.loads(path.read_text(encoding="utf-8"))
    snap = {"lists": {}, "customProducts": [], "customStores": [], "defaultStores": {}}
    for lang, cc, termino in [
        ("en", "GB", "milk"), ("en", "US", "milk"), ("en", "AU", "milk"), ("es", "ES", "leche"),
    ]:
        res = routing.resolve(termino, snap, routing.catalog_for(cat, lang, cc))
        assert res["product"] is not None, f"{termino!r} no existe en el catálogo {lang}-{cc}"


def test_catalogo_exportado_tiene_todos_los_idiomas():
    path = ROOT / "custom_components" / "tucompra" / "catalog.json"
    if not path.exists():
        return  # no se ha corrido `npm run export:catalog`; en CI sí
    cat = json.loads(path.read_text(encoding="utf-8"))
    assert "locales" in cat, "catalog.json sigue en formato plano (solo español)"
    for loc in ("es", "en", "us", "fr", "de", "br", "tr", "au"):
        assert loc in cat["locales"], f"falta el catálogo de {loc}"
        assert cat["locales"][loc]["products"], f"{loc} sin productos"
        assert cat["locales"][loc]["stores"], f"{loc} sin tiendas"
        names = {store["name"] for store in cat["locales"][loc]["stores"]}
        assert "Amazon" in names, f"{loc} sin Amazon"
        assert "IKEA" in names or "Ikea" in names, f"{loc} sin IKEA"


def _super():
    return {
        "categories": [{"id": "sup-lacteos", "typeId": "supermercado"}],
        "products": [{"id": "leche", "name": "Leche", "categoryId": "sup-lacteos"}],
        "stores": [
            {"id": "eroski", "name": "Eroski", "typeId": "supermercado"},
            {"id": "farmacia", "name": "Farmacia", "typeId": "farmacia"},
        ],
    }


def test_la_tienda_por_defecto_tiene_que_ser_del_tipo():
    """Un default guardado de otro tipo no se usa: se cae a la única del tipo."""
    cat = _super()
    snap = {"defaultStores": {"supermercado": "farmacia"}, "customStores": [], "customProducts": []}
    res = routing.resolve("leche", snap, cat)
    assert res["store_id"] == "eroski"


def test_producto_exclusivo_apagado_no_va_a_otra_tienda():
    cat = _super()
    cat["products"] = [{
        "id": "hacendado", "name": "Leche Hacendado", "categoryId": "sup-lacteos",
        "storeId": "mercadona",
    }]
    cat["stores"] = [
        {"id": "mercadona", "name": "Mercadona", "typeId": "supermercado", "enabled": False},
        {"id": "eroski", "name": "Eroski", "typeId": "supermercado"},
    ]
    res = routing.resolve("leche hacendado", {}, cat)
    assert res["product"]["id"] == "hacendado"
    assert res["store_id"] is None


def test_la_subsecuencia_no_elige_producto():
    """'mlk' aparece en orden dentro de 'Milk' y no es ese producto."""
    cat = {
        "categories": [{"id": "sup-lacteos", "typeId": "supermercado"}],
        "products": [{"id": "milk", "name": "Milk", "categoryId": "sup-lacteos"}],
        "stores": [{"id": "tesco", "name": "Tesco", "typeId": "supermercado"}],
    }
    debil = routing.resolve("mlk", {}, cat)
    assert debil["product"] is None
    assert debil["store_id"] is None
    fuerte = routing.resolve("milk", {}, cat)
    assert fuerte["product"]["id"] == "milk"
    assert fuerte["store_id"] == "tesco"


def test_off_prefiere_el_nombre_del_locale():
    producto = {
        "product_name": "Leche",
        "product_name_es": "Leche entera",
        "product_name_en": "Whole milk",
    }
    assert routing.off_product_name(producto, "en") == "Whole milk"
    assert routing.off_product_name(producto, "us") == "Whole milk"
    assert routing.off_product_name(producto, "es") == "Leche entera"
    # Sin nombre en francés, queda el genérico, no el español.
    assert routing.off_product_name(producto, "fr") == "Leche"
