# Rutas de menor costo

[Análisis de redes territoriales con NetworkX](../../../../vigente/references/analisis-redes-networkx.md)


| Pregunta | Función de NetworkX | Condición |
| --- | --- | --- |
| Menor costo entre un origen y un destino | `bidirectional_dijkstra` devuelve el costo total y la secuencia de nodos | Costos numéricos, finitos y no negativos. |
| Alcance desde un origen con un límite de costo | `single_source_dijkstra` con `cutoff` calcula costos y rutas a nodos alcanzables | Expresá el límite en la misma unidad que el costo. |
| Menor costo desde el más cercano de varios orígenes | `multi_source_dijkstra` calcula el mínimo desde el conjunto de orígenes | En una red dirigida, invertí el grafo para calcular cuánto cuesta **llegar a** cualquiera de esos destinos. Interpretá los caminos resultantes en el sentido original. |

Antes de correr Dijkstra, filtrá la red por sentido, modo, vigencia y restricciones, y verificá los anclajes. Confirmá que cada arista habilitada tenga el atributo de costo y la unidad acordada. Al pasar el nombre del atributo en `weight`, un valor ausente se trata como `1`. Si la disponibilidad o el costo dependen de la hora de llegada o del tramo previo, representá ese estado y verificá que el algoritmo admita esas reglas.

En multigrafos, Dijkstra con un atributo como peso usa el costo mínimo entre aristas paralelas habilitadas y devuelve nodos. Recuperá las claves de las aristas con la misma regla de costo y un desempate explícito. Recalculá la suma sobre los tramos elegidos y verificá sentido y restricciones. Tratá por separado un extremo fuera de la red, un destino inalcanzable bajo las restricciones y un acceso indeterminado por cobertura o vigencia. Entregá tramos, costo, unidad, fecha, modo, anclajes y revisión. [Caminos mínimos en NetworkX](https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html) · [Dijkstra ponderado y aristas paralelas](https://networkx.org/documentation/stable/_modules/networkx/algorithms/shortest_paths/weighted.html)

---

[Mapa](../../../../MAPA.md) · doc.ac1d3bea2b6999
