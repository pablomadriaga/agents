# Análisis de redes territoriales con NetworkX

[Volver a geo-cono](../SKILL.md) · [Geometría y accesibilidad](geometria.md#rutas-y-accesibilidad) · [Calidad de las relaciones](calidad-relaciones.md)

## Prepará la red

1. **Definí qué representa cada vínculo.** Fijá universo, período, cobertura y unidad de observación. Una red de tramos transitables y una red de flujos origen-destino pueden compartir nodos y representar relaciones diferentes. Conservá la fuente, la revisión y el significado de cada vínculo.
2. **Elegí la clase del grafo.** Usá `Graph` para relaciones simétricas y `DiGraph` cuando el orden origen-destino tenga significado. Usá `MultiGraph` o `MultiDiGraph` si hay vínculos paralelos que deben conservar identidad. Antes de cargar aristas, verificá IDs, nodos aislados, duplicados, sentidos y extremos válidos. Fijá una regla explícita para agregar observaciones si usás un grafo simple.
3. **Nombrá cada atributo por su función.** El costo es una magnitud acumulable que se minimiza. El flujo es un volumen observado o estimado por unidad y período. Para comunidades, el peso representa intensidad de vínculo. Conservá coordenadas y CRS por nodo y asigná la geometría del tramo a su arista cuando corresponda. [Clases de grafos de NetworkX](https://networkx.org/documentation/stable/reference/classes/index.html)

## Rutas de menor costo

| Pregunta | Función de NetworkX | Condición |
| --- | --- | --- |
| Menor costo entre un origen y un destino | `bidirectional_dijkstra` devuelve el costo total y la secuencia de nodos | Costos numéricos, finitos y no negativos. |
| Alcance desde un origen con un límite de costo | `single_source_dijkstra` con `cutoff` calcula costos y rutas a nodos alcanzables | Expresá el límite en la misma unidad que el costo. |
| Menor costo desde el más cercano de varios orígenes | `multi_source_dijkstra` calcula el mínimo desde el conjunto de orígenes | En una red dirigida, invertí el grafo para calcular cuánto cuesta **llegar a** cualquiera de esos destinos. Interpretá los caminos resultantes en el sentido original. |

Antes de correr Dijkstra, filtrá la red por sentido, modo, vigencia y restricciones, y verificá los anclajes. Confirmá que cada arista habilitada tenga el atributo de costo y la unidad acordada. Al pasar el nombre del atributo en `weight`, un valor ausente se trata como `1`. Si la disponibilidad o el costo dependen de la hora de llegada o del tramo previo, representá ese estado y verificá que el algoritmo admita esas reglas.

En multigrafos, Dijkstra con un atributo como peso usa el costo mínimo entre aristas paralelas habilitadas y devuelve nodos. Recuperá las claves de las aristas con la misma regla de costo y un desempate explícito. Recalculá la suma sobre los tramos elegidos y verificá sentido y restricciones. Tratá por separado un extremo fuera de la red, un destino inalcanzable bajo las restricciones y un acceso indeterminado por cobertura o vigencia. Entregá tramos, costo, unidad, fecha, modo, anclajes y revisión. [Caminos mínimos en NetworkX](https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html) · [Dijkstra ponderado y aristas paralelas](https://networkx.org/documentation/stable/_modules/networkx/algorithms/shortest_paths/weighted.html)

## Mapas de flujos

1. **Prepará la tabla origen-destino.** Conservá origen, destino, volumen, unidad, período, cobertura y procedencia. Agregá solo observaciones comparables y mantené el sentido de cada par. Identificá ceros observados, datos faltantes y enlaces fuera de cobertura.
2. **Ubicá los nodos con las coordenadas del territorio.** Pasá a `pos` las coordenadas de cada nodo en el CRS de la base cartográfica. En el dibujo con Matplotlib, usá `draw_networkx_nodes` para asignar tamaños según la magnitud elegida y `draw_networkx_edges` con `edgelist`, `width` y flechas para representar selección, volumen y sentido. Prepará anchos en el mismo orden que `edgelist` y tamaños en el de `nodelist`. Reservá `spring_layout` con semilla para un diagrama de relaciones.
3. **Elegí la geometría según la evidencia.** Rotulá las líneas entre orígenes y destinos como conexiones entre esos puntos. Para mostrar flujos sobre tramos, dibujá las geometrías de la red y documentá cómo se observó o asignó el flujo a cada tramo. Hacé visibles los dos sentidos cuando ambos importen.
4. **Verificá qué queda visible.** Aplicá el umbral de dibujo después de calcular el total del universo comparable. Guardá la tabla previa al filtro e indicá qué proporción del volumen muestra el mapa cuando pueda calcularse. Documentá en la leyenda el período, la unidad, el umbral y las escalas de ancho y tamaño. Usá escalas comparables entre mapas de una serie. [Dibujo en NetworkX](https://networkx.org/documentation/stable/reference/drawing.html) · [Diseño de mapas temáticos](ciclo-analisis.md#diseño-de-mapas-temáticos)

## Métricas de red

| Qué medir | Función o atributo | Cómo interpretarlo |
| --- | --- | --- |
| Tamaño y grado | `number_of_nodes`, `number_of_edges`, `degree`, `in_degree`, `out_degree` | Informá recuentos, media y mediana del grado sobre un universo definido, con su política de aislados y lazos. En redes dirigidas, distinguí entradas y salidas. Con `weight`, el grado suma los pesos incidentes. |
| Densidad | `density` | Compará con igual definición de nodos y aristas, dirección y tratamiento de lazos. Para interpretar la densidad como proporción de vínculos posibles, usá un grafo simple sin lazos y documentá cualquier reducción. |
| Componentes | `connected_components`, `weakly_connected_components`, `strongly_connected_components` | En grafos dirigidos, las componentes débiles ignoran el sentido y las fuertes requieren caminos en ambos sentidos entre sus nodos. Informá cantidad y tamaños. |
| Diámetro | `diameter` | Es el mayor de los costos mínimos entre pares. Para medirlo en tramos usá pesos unitarios. Para medirlo en distancia o tiempo, indicá el atributo en `weight` y verificá que sus valores sean positivos. Calculalo sobre una red conexa, o fuertemente conexa si es dirigida. Si calculás por componente, indicá qué fracción de nodos cubre cada valor. |
| Intermediación | `betweenness_centrality`, `edge_betweenness_centrality` | Mide participación en caminos mínimos. Para ponderarla, usá costos estrictamente positivos. Registrá normalización y, si estimás por muestreo, tamaño de muestra y semilla. La estimación depende del grafo y del costo definidos. |

Interpretá los cambios junto con la cobertura, el recorte, el período y las reglas de construcción. Cuando necesites identificar tramos críticos para el acceso, simulá su interrupción y volvé a calcular las rutas y costos relevantes. [Algoritmos de NetworkX](https://networkx.org/documentation/stable/reference/algorithms/index.html) · [Diámetro](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.distance_measures.diameter.html) · [Intermediación](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html)

## Detección de comunidades

1. **Declará qué vínculo debe unir un grupo.** Elegí la intensidad que responde a la pregunta y conservá la dirección si tiene significado. Para aplicar Louvain a flujos, validá pesos no negativos y volumen total positivo. Revisá los lazos, porque Louvain trata los lazos fuertes como agrupaciones ya condensadas.
2. **Calculá la partición.** `community.louvain_communities` admite grafos dirigidos y no dirigidos. Fijá `weight`, `resolution` y `seed`. Una resolución mayor tiende a producir grupos más chicos. Conservá la asignación por ID y verificá que cada nodo del universo aparezca una sola vez.
3. **Comprobá estabilidad e interpretación.** Repetí con varias semillas y resoluciones razonables. Revisá qué nodos permanecen juntos y cuáles cambian. Compará `community.modularity` manteniendo grafo, pesos y resolución fijos. Contrastá los grupos con otra cobertura o período si el hallazgo lo requiere. Si importa la continuidad territorial, comprobala por separado con geometrías o una red de adyacencia.
4. **Entregá la partición con su alcance.** Guardá tamaños, flujos internos y externos, parámetros, versión de NetworkX, regla de preparación, revisión y evidencia del contraste. Describí las comunidades como agrupaciones estimadas para esa red y ese período. [Louvain en NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html) · [Modularidad](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.quality.modularity.html) · [Método de Blondel y colaboradores](https://arxiv.org/abs/0803.0476)
