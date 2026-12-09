"""Pruebas del módulo de la Copa Sudamericana 2026. Ver docs/fuentes.md.

Las pruebas unitarias usan partidos y equipos ficticios, identificados como tales.
"""

from pathlib import Path

import pandas as pd
import pytest

from conmebol_analytics.sudamericana import (
    COLUMNAS,
    apellidos,
    contar_goleadores,
    cotejar_con_conmebol,
    cotejar_fichas_conmebol,
    inconsistencias_internas,
    leer_partidos_sudamericana,
    leer_resultados_conmebol,
    normalizar_nombre,
)


RAIZ = Path(__file__).resolve().parents[1]
CARPETA_FUENTES = RAIZ / "data" / "raw" / "sudamericana_2026"


def _partidos_ficticios() -> pd.DataFrame:
    """Una serie de ida y vuelta definida por penales y una final ficticias."""
    return pd.DataFrame({
        "partido": [1, 2, 3],
        "fase": ["Octavos", "Octavos", "Final"],
        "ida_vuelta": ["Ida", "Vuelta", "Única"],
        "fecha": pd.to_datetime(["2026-01-01", "2026-01-08", "2026-01-15"]),
        "gf": [1, 0, 2],
        "gc": [0, 1, 0],
        "resultado": ["G", "P", "G"],
        "penales": [None, "4-3", None],
        "goleadores_boca": ["Ficticio 10'", None, "Ficticio 5'; Ficticio 90+2'"],
        "goleadores_rival": [None, "Rival Ficticio 70'", None],
    })


# --- Pruebas unitarias -------------------------------------------------------

def test_normalizacion_y_conteo_de_goleadores():
    assert normalizar_nombre("O\u2019Higgins") == "O'Higgins"
    assert normalizar_nombre("Ascacíbar") == "Ascacibar"
    assert contar_goleadores(None) == 0
    assert contar_goleadores("Ficticio 10'; Otro 20'") == 2
    assert apellidos("Di Lollo 4'; Ficticio 90+3'") == ["Di Lollo", "Ficticio"]


def test_partidos_coherentes_no_generan_inconsistencias():
    assert inconsistencias_internas(_partidos_ficticios()).empty


def test_detecta_cada_tipo_de_inconsistencia():
    partidos = _partidos_ficticios()
    partidos.loc[0, "gf"] = 2                       # 2 goles con un solo goleador
    partidos.loc[2, "resultado"] = "E"              # 2-0 cargado como empate
    partidos.loc[2, "fecha"] = pd.Timestamp("2025-12-31")  # fuera de orden

    controles = set(inconsistencias_internas(partidos)["control"])

    # El 2-0 en la ida rompe el empate global de la serie que fue a penales.
    assert controles == {"goleadores_boca", "resultado", "penales", "fecha"}


def test_lectura_rechaza_goles_faltantes(tmp_path):
    fila = {columna: None for columna in COLUMNAS}
    fila.update(partido=1, fecha="2026-01-01", gf=1, gc=0)
    ruta = tmp_path / "partidos_ficticios.csv"
    pd.DataFrame([fila, {**fila, "partido": 2, "gf": None}]).to_csv(
        ruta, index=False, encoding="utf-8-sig"
    )

    with pytest.raises(ValueError, match="gf"):
        leer_partidos_sudamericana(ruta)


def test_articulo_invierte_goles_cuando_boca_es_visitante(tmp_path):
    ruta = tmp_path / "articulo_ficticio.html"
    ruta.write_text(
        "<p>First leg: Boca Juniors 2-1 Rival Ficticio (Uno / Dos and Tres).</p>"
        "<p>Second leg: Rival Ficticio 0-3 Boca Juniors (Cuatro, Cinco and Seis).</p>"
        "<p>Otro Club 1-0 Tercer Club (Siete).</p>",
        encoding="utf-8",
    )

    referencia = leer_resultados_conmebol(ruta).set_index("condicion")

    assert len(referencia) == 2
    assert referencia.loc["Local", ["gf_conmebol", "gc_conmebol"]].tolist() == [2, 1]
    assert referencia.loc["Visitante", ["gf_conmebol", "gc_conmebol"]].tolist() == [3, 0]


def test_ficha_se_lee_desde_el_punto_de_vista_de_boca(tmp_path):
    (tmp_path / "conmebol_ficha_9999_ficticia.html").write_text(
        "<title>Rival Ficticio vs Boca Juniors</title>"
        "<span>Marcador del primer tiempo</span>\n<span class='v'>\n 0 - 1\n</span>"
        "<span>Marcador final</span>\n<span class='v'>\n 0 - 2\n</span>",
        encoding="utf-8",
    )
    partidos = pd.DataFrame({"partido": [1], "gf": [2], "gc": [0]})

    control = cotejar_fichas_conmebol(partidos, tmp_path, {"9999": 1}).iloc[0]

    assert (control["gf_conmebol"], control["gc_conmebol"]) == (2, 0)
    assert (control["pt_gf_conmebol"], control["pt_gc_conmebol"]) == (1, 0)
    assert control["marcador_ok"]


# --- Pruebas sobre archivos reales -------------------------------------------

@pytest.fixture(scope="module")
def partidos_reales():
    ruta = RAIZ / "data" / "processed" / "boca_sudamericana_2026.csv"
    if not ruta.is_file():
        pytest.skip("Falta data/processed/boca_sudamericana_2026.csv.")
    return leer_partidos_sudamericana(ruta)


@pytest.fixture(scope="module")
def articulo_conmebol():
    ruta = CARPETA_FUENTES / "conmebol_boca_sudamericana_2026.html"
    if not ruta.is_file():
        pytest.skip("Falta la copia del artículo de CONMEBOL en data/raw/sudamericana_2026.")
    return leer_resultados_conmebol(ruta)


def test_csv_real_es_coherente(partidos_reales):
    assert len(partidos_reales) == 9
    assert inconsistencias_internas(partidos_reales).empty
    assert partidos_reales["gf"].sum() == 15
    assert partidos_reales["gc"].sum() == 5


def test_los_8_partidos_coinciden_con_el_articulo_de_conmebol(partidos_reales, articulo_conmebol):
    control = cotejar_con_conmebol(partidos_reales, articulo_conmebol)

    assert sorted(control["partido"]) == list(range(1, 9))
    assert control["marcador_ok"].all()
    assert control["goleadores_ok"].all()


def test_las_5_fichas_oficiales_coinciden(partidos_reales):
    if not CARPETA_FUENTES.is_dir():
        pytest.skip("Falta la carpeta data/raw/sudamericana_2026.")

    control = cotejar_fichas_conmebol(partidos_reales, CARPETA_FUENTES)

    assert sorted(control["partido"]) == [5, 6, 7, 8, 9]
    assert control["marcador_ok"].all()