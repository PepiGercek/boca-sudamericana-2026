# Fuentes de la Copa Sudamericana 2026

## Archivo de partidos

- Archivo: `data/processed/boca_sudamericana_2026.csv`.
- Contenido: los 9 partidos de Boca en la Copa Sudamericana 2026, desde el playoff hasta la final, en 20 columnas.
- Armado: carga manual el 2026-12-08 a partir de Wikipedia, revisión 1389114373.
- GF y GC corresponden siempre a Boca, también cuando es visitante.
- Los goles de la definición por penales no se suman al marcador. La serie del playoff ante O'Higgins figura como 1-0 y 0-1, con `penales` igual a `4-3`.
- La final figura como `Neutral`: se jugó a partido único en Barranquilla. La ficha de CONMEBOL presenta a Atlético Mineiro como local.
- Boca llegó al playoff como tercero del Grupo D de la Copa Libertadores 2026.
- El CSV vigente usa [OrcaScore para los nueve partidos](#orcascore-en-el-csv-vigente). [FotMob y Sofascore por partido](#fotmob-y-sofascore-por-partido) documenta la carga previa.

## Copias de las fuentes

Las copias se guardan en `data/raw/sudamericana_2026/` y se descargaron el 2026-12-08.

| Archivo | Fuente | Bytes | SHA256 |
|---|---|---|---|
| `wikipedia_sudamericana_2026_fase_final.html` | [Wikipedia, 2026 Copa Sudamericana final stages](https://en.wikipedia.org/w/index.php?oldid=1389114373) | 854162 | `586E78DF0413D80A857676A3AAE7981AA81147814EE1083E685AFB9D4985AEBD` |
| `conmebol_boca_sudamericana_2026.html` | [CONMEBOL, Boca Juniors en la Sudamericana 2026](https://gol.conmebol.com/sudamericana/en/news/boca-juniors-en-la-conmebol-sudamericana-2026-resultados-plantel-y-calendario) | 144646 | `200F63CBD5F3DC6B654700D78676B5A818192214A6E59BD58DD02A5F017B0798` |
| `conmebol_ficha_1685_cuartos_ida.html` | [CONMEBOL, ficha 1685](https://gol.conmebol.com/sudamericana/es/fixture/view/1685) | 119690 | `5DBA650DEFB70A6EA6CF84B56B8C3A9468AAEBE75A3BBB50BE381E51E995471A` |
| `conmebol_ficha_1686_cuartos_vuelta.html` | [CONMEBOL, ficha 1686](https://gol.conmebol.com/sudamericana/es/fixture/view/1686) | 119637 | `F81AFA0941499408FCE74CDA7A5388C0255556DD127FCE51C7BD5449FD0F8776` |
| `conmebol_ficha_1725_semi_ida.html` | [CONMEBOL, ficha 1725](https://gol.conmebol.com/sudamericana/es/fixture/view/1725) | 121253 | `11A24305682908342689EC97039892CFC46B0A92AE0188908EB4BDE750E63847` |
| `conmebol_ficha_1719_semi_vuelta.html` | [CONMEBOL, ficha 1719](https://gol.conmebol.com/sudamericana/es/fixture/view/1719) | 119741 | `97945B81C3B712004043FE3A6BBBCE06B5B97BE5BD63E393B4B068716327693F` |
| `conmebol_ficha_1727_final.html` | [CONMEBOL, ficha 1727](https://gol.conmebol.com/sudamericana/es/fixture/view/1727) | 120983 | `CCED0B20E634016D60CA2A227591FCEA2511931C0A676FAD7FD55C90275C96C2` |
| `cronica_efe_cnn_final.html` | [EFE en CNN en Español](https://cnnespanol.cnn.com/2026/11/21/deportes/boca-juniors-campeon-copa-sudamericana-titulo-efe) | 4413844 | `DEA64BD2606C2113E88C127C8761595774DC10210FF677028346BB4F75BC1839` |
| `cronica_tudn_final.html` | [TUDN](https://www.tudn.com/futbol/copa-sudamericana/atletico-mineiro-vs-boca-juniors-goles-resultado-y-resumen-del-partido-de-la-final-de-la-copa-sudamericana-2026) | 357412 | `0AB5CDFEF83DEE7C14702B2A0CA89EC6CF489B2C8B0D5D87428F945300D208C4` |
| `cronica_baherald_final.html` | [Buenos Aires Herald](https://buenosairesherald.com/?p=1094209) | 286856 | `4A2311975F8FDA8B09963BA5FAD96B2F4A3711544985D91F30D9055E0DC3EDE3` |

La revisión 1389114373 de Wikipedia tiene fecha 2026-12-01T22:18:07Z. El número de revisión se consultó con la API de Wikipedia y coincide con el `wgRevisionId` de la copia.

El artículo de CONMEBOL es anterior a la final. Las fichas oficiales publican equipos, marcador final y marcador del primer tiempo. Las estadísticas de partido se cargan con JavaScript y no figuran en el HTML guardado.

## Permisos

- Wikipedia publica su texto con licencia [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). El crédito corresponde a los autores del artículo, con el enlace a la revisión utilizada.
- Los permisos de redistribución de CONMEBOL, EFE, TUDN y el Buenos Aires Herald quedan pendientes de revisión. En esta etapa se consultan para cotejar resultados.
- Las copias HTML se conservan localmente en `data/raw/`. El CSV se versiona con atribución a la revisión de Wikipedia citada arriba.

## Fuentes descartadas

- **OpenFootball.** El [directorio de la Sudamericana](https://github.com/openfootball/south-america/tree/master/copa-libertadores) lista archivos hasta 2025.
- **StrikerAPI.** Su lista de 17 competencias no incluye la Copa Sudamericana ni la Copa Libertadores. [Datos disponibles](https://strikerapi.com/data)
- **FBref.** Respondió HTTP 403 a la consulta automática.
- **FotMob y Sofascore.** No se usaron para descargas automáticas, porque sus términos de uso restringen la extracción de datos.

## Controles realizados

- Las nueve fechas y los marcadores, incluida la tanda ante O'Higgins, coinciden con el [recorrido oficial de la AFA](https://www.afa.com.ar/es/posts/boca-se-corono-campeon-de-la-conmebol-sudamericana).

- Estructura: 9 filas y 20 columnas. GF y GC son enteros completos. Las celdas vacías coinciden con los datos ausentes por diseño.
- Coherencia interna: la cantidad de goleadores coincide con GF y GC en los 9 partidos. El resultado coincide con el marcador. La única serie con global empatado, 1-1 ante O'Higgins, es la única con penales. Las fechas están en orden cronológico.
- Balance: 6 victorias, 1 empate y 2 derrotas, con 15 goles a favor y 5 en contra.
- Artículo de CONMEBOL: los partidos 1 a 8 coinciden en marcador. Los apellidos de todos los goleadores del CSV aparecen en el texto de CONMEBOL.
- Fichas de CONMEBOL: los partidos 5 a 9 coinciden en marcador final. Los marcadores del primer tiempo son coherentes con los minutos de los goles.
- Goleadores de la final: EFE y TUDN registran a Ascacíbar a los 16' y a Merentiel a los 48'. El Buenos Aires Herald ubica el primer gol «in the 15th minute». El CSV usa el minuto en curso, la convención de CONMEBOL: un gol a los 15:30 se anota 16'.
- Los controles se repiten con `tests/test_sudamericana.py`. El módulo `conmebol_analytics.sudamericana` contiene la lectura y los cotejos. El 2026-12-08 pasaron las 9 pruebas del proyecto de Boca.

## Datos con fuente única

- Estadios y ciudades. Provienen de Wikipedia y no se cotejaron con un control automático. El artículo de CONMEBOL confirma que la vuelta de octavos ante Deportivo Recoleta se jugó en Asunción.

## Métricas del carrusel

### OrcaScore en el CSV vigente

Las cinco columnas de xG, remates totales y posesión del CSV utilizan OrcaScore para los nueve partidos. La tabla de esta sección enlaza la ficha de origen de cada fila. La posesión por condición se calcula como promedio simple por partido. OrcaScore informa que los datos de fútbol provienen de proveedores externos. [Condiciones de uso de OrcaScore](https://orcascore.com/es/legal/terms)

Se transcribió el xG y el total de remates de cada equipo, además del porcentaje de posesión de Boca. El balance suma los valores de xG y remates de los nueve partidos. La posesión media usa un promedio simple por partido.

Las fichas se emparejaron con el CSV por fase, rival y marcador. La fecha del CSV corresponde al día local del partido.

| Partido en el CSV | Ficha de OrcaScore |
|---|---|
| 1 | [O'Higgins, ida](https://orcascore.com/en/match/boca-juniors-ohiggins-2026-07-24) |
| 2 | [O'Higgins, vuelta](https://orcascore.com/es/partido/ohiggins-boca-juniors-2026-07-31) |
| 3 | [Deportivo Recoleta, ida](https://orcascore.com/en/match/boca-juniors-recoleta-fc-2026-08-12) |
| 4 | [Deportivo Recoleta, vuelta](https://orcascore.com/en/match/recoleta-fc-boca-juniors-2026-08-19) |
| 5 | [São Paulo, ida](https://orcascore.com/en/match/boca-juniors-sao-paulo-2026-09-09) |
| 6 | [São Paulo, vuelta](https://orcascore.com/en/match/sao-paulo-boca-juniors-2026-09-16) |
| 7 | [Vasco da Gama, ida](https://orcascore.com/en/match/boca-juniors-vasco-da-gama-2026-10-14) |
| 8 | [Vasco da Gama, vuelta](https://orcascore.com/en/match/vasco-da-gama-boca-juniors-2026-10-21) |
| 9 | [Atlético Mineiro, final](https://orcascore.com/en/match/atletico-mineiro-boca-juniors-2026-11-22) |

## Controles pendientes

- Consultar el Manual de Clubes de CONMEBOL 2026 para documentar el formato del torneo.

## FotMob y Sofascore por partido

Esta sección documenta la versión previa de las métricas del CSV.

Los valores corresponden al partido completo. Cada fuente de xG o remates se aplica a las dos columnas de esa métrica. La posesión es el porcentaje de Boca. Una fuente vacía en la tabla indica que tampoco se verificó un valor para el CSV.

| Partido | xG a favor y en contra | Remates totales a favor y en contra | Posesión de Boca |
|---|---|---|---|
| 1. O'Higgins, ida | | | |
| 2. O'Higgins, vuelta | [Sofascore, crónica](https://www.sofascore.com/es/news/boca-juniors-avanza-por-penales-tras-el-1-0-de-ohiggins-en-rancagua) | [FotMob](https://www.fotmob.com/en-GB/matches/ohiggins-vs-boca-juniors/27t77z) | FotMob |
| 3. Deportivo Recoleta, ida | | | |
| 4. Deportivo Recoleta, vuelta | | [FotMob](https://www.fotmob.com/es/matches/boca-juniors-vs-recoleta/d6xko34w) | FotMob |
| 5. São Paulo, ida | | | |
| 6. São Paulo, vuelta | | [FotMob](https://www.fotmob.com/es-419/matches/boca-juniors-vs-sao-paulo/3fc82w) | FotMob |
| 7. Vasco da Gama, ida | | [Sofascore, crónica](https://www.sofascore.com/news/vasco-da-gama-hold-boca-1-0-in-sudamericana-semi) | Sofascore |
| 8. Vasco da Gama, vuelta | | [FotMob](https://www.fotmob.com/es-419/matches/boca-juniors-vs-vasco-da-gama/3fbsdh) | FotMob |
| 9. Atlético Mineiro, final | [Sofascore, crónica](https://www.sofascore.com/news/boca-juniors-win-sudamericana-final-2-0-over-atletico-mineiro) | [FotMob](https://www.fotmob.com/en-GB/matches/boca-juniors-vs-atletico-mg/3fa1k3) | FotMob |

`avanza` indica quién ganó el cruce y en la final identifica al campeón. En el playoff, Boca ganó 1-0 la ida y perdió 0-1 la vuelta. Con el global 1-1, avanzó 4-3 por penales. Por eso las dos filas indican `Boca` y la tanda figura en `penales` en la vuelta. [Recorrido oficial de la AFA](https://www.afa.com.ar/es/posts/boca-se-corono-campeon-de-la-conmebol-sudamericana)

## Cotejo de resultados, goleadores y minutos

Se revisaron los nueve marcadores y cada gol con CONMEBOL como fuente principal y ESPN como segunda fuente. La columna `fuente_resultado` registra la fuente principal. La carga original se hizo a partir de la revisión de Wikipedia indicada en este documento.

| Partido | CONMEBOL | ESPN |
|---|---|---|
| 1. O'Higgins, ida | [Ficha](https://gol.conmebol.com/es/fixture/view/1536) y [crónica](https://gol.conmebol.com/sudamericana/es/news/boca-ohiggins-conmebol-sudamericana-merentiel-paredes) | [Resumen](https://www.youtube.com/watch?v=Ail3KjtlsKQ) |
| 2. O'Higgins, vuelta | [Ficha](https://gol.conmebol.com/sudamericana/es/fixture/view/1512) y [crónica](https://gol.conmebol.com/sudamericana/es/news/boca-cayo-en-chile-pero-clasifico-por-penales-octavos-de-final) | [Ficha](https://www.espn.com.co/futbol/partido/_/juegoId/401874164/boca-juniors-ohiggins) |
| 3. Deportivo Recoleta, ida | [Ficha](https://gol.conmebol.com/es/fixture/view/1563) | [Resumen](https://www.youtube.com/watch?v=fVWgn_VTaO8) |
| 4. Deportivo Recoleta, vuelta | [Crónica](https://gol.conmebol.com/sudamericana/es/news/noche-completa-boca-goleo-en-paraguay-y-clasifico-los-cuartos-de-final) y [resumen de goles](https://www.youtube.com/watch?v=13Dp4MZZkpg) | [Resumen](https://www.youtube.com/watch?v=xIi-mAZ3-vA) |
| 5. São Paulo, ida | [Ficha](https://gol.conmebol.com/es/fixture/view/1685) | [Resumen](https://www.youtube.com/watch?v=kv5x3uZeWr4) |
| 6. São Paulo, vuelta | [Ficha](https://gol.conmebol.com/es/fixture/view/1686) y [crónica](https://gol.conmebol.com/sudamericana/es/news/boca-se-hizo-fuerte-en-brasil-y-alcanzo-las-semifinales-de-la-conmebol-sudamericana) | [Resumen](https://www.youtube.com/watch?v=693gSX80tkg) |
| 7. Vasco da Gama, ida | [Ficha](https://gol.conmebol.com/es/fixture/view/1725) y [repaso de Boca](https://gol.conmebol.com/sudamericana/en/news/boca-juniors-en-la-conmebol-sudamericana-2026-resultados-plantel-y-calendario) | [Resumen](https://www.youtube.com/watch?v=SHyy1D4Dn0E) |
| 8. Vasco da Gama, vuelta | [Ficha](https://gol.conmebol.com/es/fixture/view/1719) y [repaso de Boca](https://gol.conmebol.com/sudamericana/en/news/boca-juniors-en-la-conmebol-sudamericana-2026-resultados-plantel-y-calendario) | [Resumen](https://www.youtube.com/watch?v=EaTv1fsfWsg) |
| 9. Atlético Mineiro, final | [Ficha](https://gol.conmebol.com/es/fixture/view/1727) y [crónica](https://gol.conmebol.com/sudamericana/en/news/boca-juniors-beat-mineiro-become-conmebol-sudamericana-champions) | [Resumen](https://www.youtube.com/watch?v=1azwV9RZ0gs) |

| Partido y gol | Diferencia entre publicaciones | Minuto registrado |
|---|---|---|
| 4. Merentiel ante Recoleta | La crónica indica 6′ del segundo tiempo. El video oficial y ESPN coinciden en 52′. | 52′ |
| 7. Adson ante Boca | La [descripción del video oficial](https://www.youtube.com/watch?v=_h3TN16mJr4) indica 24′. El repaso de CONMEBOL y ESPN coinciden en 25′. | 25′ |
| 9. Ascacíbar ante Mineiro | El relato sitúa el gol unos tres minutos después de la anulación al 12′. Los datos de la misma crónica y ESPN coinciden en 16′. | 16′ |

La introducción de la crónica de la final menciona seis tantos de Merentiel y cuatro de Ascacíbar. El apartado estadístico de la misma publicación y el recuento gol por gol de los nueve partidos dan cinco y tres, respectivamente. [Crónica de CONMEBOL](https://gol.conmebol.com/sudamericana/en/news/boca-juniors-beat-mineiro-become-conmebol-sudamericana-champions)
