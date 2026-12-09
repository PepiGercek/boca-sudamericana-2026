"""Carga y controles de los partidos de Boca en la Copa Sudamericana 2026."""

import re
import unicodedata
from pathlib import Path

import pandas as pd


EQUIPO = "Boca Juniors"

COLUMNAS = [
    "partido", "fase", "ida_vuelta", "fecha", "rival", "condicion",
    "estadio", "ciudad", "gf", "gc", "resultado", "penales",
    "goleadores_boca", "goleadores_rival", "xg_favor", "xg_contra",
    "remates_favor", "remates_contra", "posesion_boca", "fuente_resultado",
]

# Relación explícita entre cada ficha oficial de CONMEBOL y el número de partido del CSV.
FICHAS_CONMEBOL_BOCA_2026 = {"1685": 5, "1686": 6, "1725": 7, "1719": 8, "1727": 9}

PATRON_ARTICULO = re.compile(
    r"([A-Z][\w\u2019' ]{2,25}) (\d+)-(\d+) ([^<(]{2,25})\(([^)]*)\)"
)


def normalizar_nombre(texto: str) -> str:
    """Quita tildes y unifica apóstrofos para comparar nombres entre fuentes."""
    texto = unicodedata.normalize("NFKD", texto.replace("\u2019", "'"))
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()


def leer_partidos_sudamericana(ruta_csv: str | Path) -> pd.DataFrame:
    """Lee el CSV de partidos de Boca y comprueba su estructura.

    GF y GC corresponden siempre a Boca. Las celdas vacías se conservan como
    faltantes: un xG vacío significa que el dato no está cargado, no que valga 0.
    """
    partidos = pd.read_csv(ruta_csv, encoding="utf-8-sig")

    faltantes = sorted(set(COLUMNAS) - set(partidos.columns))
    if faltantes:
        raise ValueError(f"Faltan columnas en el CSV: {faltantes}")

    for columna in ("gf", "gc"):
        if not pd.api.types.is_integer_dtype(partidos[columna]):
            raise ValueError(f"La columna {columna} debe tener enteros completos.")
        if partidos[columna].lt(0).any():
            raise ValueError(f"La columna {columna} tiene valores negativos.")

    if not partidos["partido"].is_unique:
        raise ValueError("Hay números de partido repetidos.")

    partidos["fecha"] = pd.to_datetime(partidos["fecha"], format="%Y-%m-%d")
    return partidos


def contar_goleadores(celda) -> int:
    """Cuenta los goleadores de una celda separada por punto y coma."""
    if pd.isna(celda):
        return 0
    return sum(1 for nombre in str(celda).split(";") if nombre.strip())


def apellidos(celda) -> list[str]:
    """Convierte «Merentiel 44'; Villa 43'» en ['Merentiel', 'Villa'] normalizados."""
    if pd.isna(celda):
        return []
    return [
        normalizar_nombre(re.sub(r"\s*\d+(?:\+\d+)?'$", "", nombre.strip()))
        for nombre in str(celda).split(";")
        if nombre.strip()
    ]


def inconsistencias_internas(partidos: pd.DataFrame) -> pd.DataFrame:
    """Devuelve las contradicciones entre campos del CSV. Vacía si no hay ninguna.

    Controla goles contra goleadores, resultado contra marcador, penales solo
    con global empatado en series de ida y vuelta, y orden cronológico.
    """
    problemas = []

    for fila in partidos.itertuples(index=False):
        for columna, goles in (("goleadores_boca", fila.gf), ("goleadores_rival", fila.gc)):
            nombres = contar_goleadores(getattr(fila, columna))
            if nombres != goles:
                problemas.append(
                    (fila.partido, columna, f"{nombres} goleadores para {goles} goles")
                )

        esperado = "G" if fila.gf > fila.gc else "E" if fila.gf == fila.gc else "P"
        if fila.resultado != esperado:
            problemas.append(
                (fila.partido, "resultado", f"dice {fila.resultado}, corresponde {esperado}")
            )

    series = partidos.loc[partidos["ida_vuelta"].isin(["Ida", "Vuelta"])]
    for fase, serie in series.groupby("fase", sort=False):
        ultimo = int(serie["partido"].max())
        if len(serie) != 2:
            problemas.append((ultimo, "serie", f"{fase} tiene {len(serie)} partidos"))
            continue
        empate = serie["gf"].sum() == serie["gc"].sum()
        hubo_penales = serie["penales"].notna().any()
        if empate != hubo_penales:
            problemas.append(
                (ultimo, "penales", f"{fase}: global empatado={empate}, penales={hubo_penales}")
            )

    if not partidos["fecha"].is_monotonic_increasing:
        problemas.append((None, "fecha", "los partidos no están en orden cronológico"))

    return pd.DataFrame(problemas, columns=["partido", "control", "detalle"])


def leer_resultados_conmebol(ruta_html: str | Path) -> pd.DataFrame:
    """Extrae los partidos de Boca del artículo de CONMEBOL sobre su campaña.

    El artículo escribe cada partido como «Local X-Y Visitante (goleadores)».
    GF y GC se expresan desde el punto de vista de Boca. También aparecen los
    partidos de la Libertadores: el cruce con el CSV los deja afuera.
    """
    texto = Path(ruta_html).read_text(encoding="utf-8")
    filas = []

    for local, gl, gv, visitante, goles in PATRON_ARTICULO.findall(texto):
        local, visitante = normalizar_nombre(local), normalizar_nombre(visitante)
        if EQUIPO not in (local, visitante):
            continue
        boca_local = local == EQUIPO
        filas.append({
            "rival_normalizado": visitante if boca_local else local,
            "condicion": "Local" if boca_local else "Visitante",
            "gf_conmebol": int(gl if boca_local else gv),
            "gc_conmebol": int(gv if boca_local else gl),
            "goleadores_conmebol": normalizar_nombre(goles),
        })

    if not filas:
        raise ValueError("No se encontraron partidos de Boca en el artículo.")
    return pd.DataFrame(filas).drop_duplicates(ignore_index=True)


def cotejar_con_conmebol(partidos: pd.DataFrame, referencia: pd.DataFrame) -> pd.DataFrame:
    """Cruza el CSV con el artículo de CONMEBOL por rival y condición.

    goleadores_ok indica que cada apellido del CSV aparece en el texto de
    CONMEBOL. Es un control de presencia: no verifica los minutos.
    """
    base = partidos.assign(rival_normalizado=partidos["rival"].map(normalizar_nombre))
    cruce = base.merge(
        referencia, on=["rival_normalizado", "condicion"], how="inner", validate="one_to_one"
    )
    cruce["marcador_ok"] = cruce["gf"].eq(cruce["gf_conmebol"]) & cruce["gc"].eq(cruce["gc_conmebol"])
    cruce["goleadores_ok"] = [
        all(apellido in texto for apellido in apellidos(boca) + apellidos(rival))
        for boca, rival, texto in zip(
            cruce["goleadores_boca"], cruce["goleadores_rival"], cruce["goleadores_conmebol"]
        )
    ]
    return cruce[[
        "partido", "fase", "ida_vuelta", "rival", "gf", "gf_conmebol",
        "gc", "gc_conmebol", "marcador_ok", "goleadores_ok",
    ]]


def leer_ficha_conmebol(ruta_html: str | Path) -> dict:
    """Lee equipos, marcador final y marcador del primer tiempo de una ficha oficial."""
    html = Path(ruta_html).read_text(encoding="utf-8")
    titulo = re.search(r"<title>\s*(.*?) vs (.*?)\s*</title>", html)
    final = re.search(r"Marcador final</span>\s*<span[^>]*>\s*(\d+) - (\d+)", html)
    medio = re.search(r"Marcador del primer tiempo</span>\s*<span[^>]*>\s*(\d+) - (\d+)", html)

    if titulo is None or final is None or medio is None:
        raise ValueError(f"La ficha {Path(ruta_html).name} no tiene el formato esperado.")

    return {
        "local": titulo.group(1).strip(),
        "visitante": titulo.group(2).strip(),
        "goles_local": int(final.group(1)),
        "goles_visitante": int(final.group(2)),
        "pt_local": int(medio.group(1)),
        "pt_visitante": int(medio.group(2)),
    }


def cotejar_fichas_conmebol(
    partidos: pd.DataFrame,
    carpeta: str | Path,
    fichas: dict[str, int] = FICHAS_CONMEBOL_BOCA_2026,
) -> pd.DataFrame:
    """Compara el marcador del CSV con las fichas oficiales, desde el punto de vista de Boca."""
    filas = []

    for ficha, numero in fichas.items():
        rutas = sorted(Path(carpeta).glob(f"conmebol_ficha_{ficha}_*.html"))
        if len(rutas) != 1:
            raise ValueError(f"Se esperaba una copia de la ficha {ficha} y hay {len(rutas)}.")
        datos = leer_ficha_conmebol(rutas[0])

        boca_local = normalizar_nombre(datos["local"]) == EQUIPO
        lado_boca, lado_rival = ("local", "visitante") if boca_local else ("visitante", "local")

        fila = partidos.loc[partidos["partido"].eq(numero)]
        if len(fila) != 1:
            raise ValueError(f"El partido {numero} no aparece una sola vez en el CSV.")
        fila = fila.iloc[0]

        gf, gc = datos[f"goles_{lado_boca}"], datos[f"goles_{lado_rival}"]
        filas.append({
            "partido": numero,
            "ficha": ficha,
            "gf": int(fila["gf"]),
            "gf_conmebol": gf,
            "gc": int(fila["gc"]),
            "gc_conmebol": gc,
            "pt_gf_conmebol": datos[f"pt_{lado_boca}"],
            "pt_gc_conmebol": datos[f"pt_{lado_rival}"],
            "marcador_ok": gf == fila["gf"] and gc == fila["gc"],
        })

    return pd.DataFrame(filas)