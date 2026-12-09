# Boca Juniors | Copa Sudamericana 2026

**¿Cómo rindió Boca de local y de visitante en el camino al título?**

Boca salió campeón con **6 victorias, 1 empate y 2 derrotas**. Marcó **15 goles** y recibió **5** en nueve partidos. Ganó más veces de local y marcó más goles de visitante. Miguel Merentiel fue el goleador de Boca y convirtió en las cinco fases que disputó el equipo.

## Boca de local y de visitante

| Condición | Partidos | Victorias | Empates | Derrotas | Goles a favor | Goles en contra |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Local | 4 | 3 | 0 | 1 | 5 | 2 |
| Visitante | 4 | 2 | 1 | 1 | 8 | 3 |
| Neutral | 1 | 1 | 0 | 0 | 2 | 0 |

Siete de los ocho goles de visitante llegaron en el 4–0 ante Deportivo Recoleta y en el 3–1 ante Vasco da Gama. En cuartos, Boca sostuvo en São Paulo la ventaja de la ida con un 1–1. En semifinales, perdió el primer partido y Leandro Paredes definió la serie en el Maracanã a los 88 minutos, cuando el global estaba 2–2.

## El camino al título

| Fase | Rival | Cómo se resolvió | Gol de Merentiel |
| --- | --- | --- | --- |
| Playoff | O’Higgins | 1–1 en el global y 4–3 por penales | Ida, 1–0 de local |
| Octavos | Deportivo Recoleta | 7–1 en el global | Vuelta, 4–0 de visitante |
| Cuartos | São Paulo | 2–1 en el global | Ida, 1–0 de local |
| Semifinal | Vasco da Gama | 3–2 en el global | Vuelta, 3–1 de visitante |
| Final | Atlético Mineiro | 2–0 en Barranquilla | Final, 2–0 en cancha neutral |

Lautaro Blanco convirtió el penal que selló el 4–3 ante O’Higgins. [Crónica oficial de CONMEBOL](https://gol.conmebol.com/sudamericana/es/news/boca-cayo-en-chile-pero-clasifico-por-penales-octavos-de-final)

## Goleadores

| Jugador | Goles | Instancias |
| --- | ---: | --- |
| Miguel Merentiel | 5 | Playoff, octavos, cuartos, semifinal y final |
| Santiago Ascacíbar | 3 | Octavos (2) y final |
| Milton Delgado | 1 | Octavos |
| Lautaro Di Lollo | 1 | Semifinal |
| Leonel Flores | 1 | Octavos |
| Leandro Lozano | 1 | Cuartos |
| Leandro Paredes | 1 | Semifinal |
| Alan Velasco | 1 | Octavos |
| Sebastián Villa | 1 | Octavos |

Las conversiones en la tanda ante O’Higgins se registran aparte. [CSV de los nueve partidos](data/processed/boca_sudamericana_2026.csv) · [Fuentes y cotejos](docs/fuentes.md)

### Merentiel, un gol en cada cruce

Merentiel marcó en **cinco de los nueve partidos**, uno por fase. El recorrido tiene dos antecedentes en Boca. Martín Palermo anotó en los cuatro cruces del título de la Sudamericana 2005. Juan Román Riquelme convirtió en la fase de grupos y en las cuatro rondas eliminatorias de la Libertadores 2007. [Sudamericana 2005 en RSSSF](https://www.rsssf.org/sacups/sudamcup05.html) · [Goles de Riquelme en la Libertadores](https://www.infobae.com/deportes/2020/04/08/de-coleccion-los-25-goles-de-juan-roman-riquelme-en-boca-por-copa-libertadores/)

## Remates, posesión y goles esperados

**Boca generó más xG y remató más de local, pero marcó más goles de visitante.**

| Condición | PJ | Goles a favor–en contra | xG a favor–en contra | Remates a favor–en contra | Posesión media |
| --- | ---: | ---: | ---: | ---: | ---: |
| Local | 4 | 5–2 | 8,69–2,14 | 83–33 | 62,0 % |
| Visitante | 4 | 8–3 | 4,89–3,53 | 47–53 | 43,0 % |
| Neutral | 1 | 2–0 | 2,83–0,41 | 16–9 | 57,0 % |

Boca registró **16,41 xG a favor y 6,08 en contra**. Generó más xG que el rival en **6 de los nueve partidos**.

Los goles, el xG y los remates se suman por condición. La posesión es el promedio simple por partido. Las cinco métricas provienen de OrcaScore. [Fichas de los nueve partidos](docs/fuentes.md#orcascore-en-el-csv-vigente)

## Explorá el proyecto

- Consultá fechas, localías, marcadores y goleadores. [CSV de la campaña](data/processed/boca_sudamericana_2026.csv)
- Revisá el cotejo con CONMEBOL y ESPN y las fichas de OrcaScore. [Fuentes y trazabilidad](docs/fuentes.md)
- Revisá la lectura del CSV y la validación de resultados. [Código de análisis](src/conmebol_analytics/) · [Pruebas](tests/)
- Explorá las nueve fichas, el análisis de goles esperados y los goleadores. [Notebook de análisis](notebooks/analisis_sudamericana.ipynb)
- Compará las ocasiones y los goles en los partidos con cobertura. [xG por partido](reports/xg_por_partido.png) · [Goles vs. xG](reports/goles_vs_xg_por_partido.png)
- Descargá la versión de ocho láminas. [Carrusel de LinkedIn (PDF)](reports/carrusel_boca_sudamericana_2026_v2.pdf)

## Reproducí los controles

Desde la raíz del proyecto, con el entorno virtual activo:

1. Instalá el proyecto y las dependencias de prueba con `python -m pip install -e ".[test]"`.
2. Corré las pruebas con `python -m pytest`.

Con el CSV incluido se esperan 7 pruebas aprobadas. Las otras 2 requieren las copias del artículo y las cinco fichas de CONMEBOL en `data/raw/sudamericana_2026/`. [Nombres de los archivos y fuentes](docs/fuentes.md)
