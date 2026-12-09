# Boca Juniors | Copa Sudamericana 2026

Boca, campeón de la Sudamericana 2026: más ocasiones en casa, más goles afuera.

## Hallazgo principal

- **De local** generó 8,69 xG e hizo 5 goles en 83 remates (6 % de conversión).
- **De visitante** generó 4,89 xG e hizo 8 goles en 47 remates (17 % de conversión).
- **Miguel Merentiel** marcó en los cinco cruces. Martín Palermo también convirtió en cada cruce del título de 2005.

<p>
  <img src="reports/carrusel_v3_portada.png" width="45%" alt="Portada del carrusel. Boca marcó cinco goles de local y ocho de visitante.">
  <img src="reports/carrusel_v3_local_visitante.png" width="45%" alt="Comparación de xG, remates y posesión de Boca como local y visitante.">
</p>

## Qué hice

- Validé los marcadores y goleadores de **9 partidos** contra CONMEBOL y ESPN.
- Incorporé xG, remates y posesión de OrcaScore al [CSV de la campaña](data/processed/boca_sudamericana_2026.csv).
- Analicé la campaña con pandas y Matplotlib en el [notebook](notebooks/analisis_sudamericana.ipynb) y automaticé controles con pytest.
- Diseñé un carrusel de siete láminas para LinkedIn.

## Camino al título

| Fase | Rival | Global para Boca | Gol de Merentiel |
| --- | --- | --- | --- |
| Playoff | O’Higgins | 1–1, 4–3 por penales | 44′, ida |
| Octavos | Deportivo Recoleta | 7–1 | 52′, vuelta |
| Cuartos | São Paulo | 2–1 | 52′, ida |
| Semifinal | Vasco da Gama | 3–2 | 34′, vuelta |
| Final | Atlético Mineiro | 2–0 | 48′ |

## Estructura y pruebas

```text
data/processed/  CSV de partidos
docs/            Fuentes y validación
notebooks/       Análisis
reports/         Gráficos y carrusel
src/             Carga y controles
tests/           Pruebas automatizadas
```

Corré estos comandos desde la raíz del repo con tu entorno de Python activo.

```powershell
python -m pip install -e ".[test]"
python -m pytest
```

Dos pruebas de cotejo requieren los HTML locales de CONMEBOL.

## Fuentes y carrusel

[Fuentes de los partidos y las métricas](docs/fuentes.md) · [Sudamericana 2005 en RSSSF](https://www.rsssf.org/sacups/sudamcup05.html) · [Carrusel para LinkedIn (PDF v3)](reports/carrusel_boca_sudamericana_2026_v3.pdf)
