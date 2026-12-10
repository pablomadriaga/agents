# Grafos con NetworkX

[Observatory Intelligence](../../../../operacion/observatory-intelligence.md)


Aplicá esta ruta en la 05 para construir el grafo, la 06 para analizarlo, la 07 para visualizarlo y la 08 para comprobar el hallazgo.

### Construir el grafo

- Definí qué entidad representa un nodo y qué hecho representa una arista. Fijá población, corte, vigencia y tipos de vínculo. Prepará una tabla de nodos con ID estable y atributos, y otra de aristas con ID, origen, destino, relación, peso y unidad cuando correspondan, vigencia y evidencia. Conservá los aislados del universo observado y marcá la cobertura desconocida.
- Elegí `nx.Graph` para vínculos simétricos y `nx.DiGraph` si importa el sentido. Usá `nx.MultiGraph` o `nx.MultiDiGraph` si hay aristas paralelas que deben conservar su propia clave. Fijá cómo tratar duplicados, bucles y aristas paralelas antes de cargar. Registrá por separado distancia o costo, fuerza del vínculo y volumen cuando tengan significados distintos.
- Cargá nodos y atributos con `add_nodes_from` y después aristas con `add_edges_from`. Resolvé explícitamente los extremos ausentes de la tabla de nodos, porque la carga de aristas puede incorporarlos. Conservá las tablas, sus versiones y las reglas de construcción para repetir el grafo. [Tipos de grafos en NetworkX](https://networkx.org/documentation/stable/reference/classes/index.html)

### Analizar por pregunta

| Pregunta | Procedimiento |
| --- | --- |
| ¿Qué estructura tiene la red? | Registrá cantidad de nodos y aristas con `number_of_nodes` y `number_of_edges`. Resumí el grado con `degree` y su distribución, media y mediana. En redes dirigidas separá `in_degree` y `out_degree`. Para pesos, distinguí cantidad de vínculos de suma de pesos. Calculá componentes conexas o, en dirigidos, débiles o fuertes según el alcance. Si calculás `nx.diameter`, declaralo para una componente conexa o fuertemente conexa y explicitá la distancia y cuántos nodos incluye. |
| ¿Quién ocupa una posición relevante? | Elegí grado para contactos directos o intermediación para participación en caminos mínimos. Declará dirección, peso y universo. Interpretá el indicador como propiedad de la red observada. |
| ¿Qué camino minimiza el costo? | Usá `nx.shortest_path` sin peso para minimizar saltos o con Dijkstra y un costo no negativo explícito en cada arista para minimizar distancia, tiempo u otro costo definido. Registrá secuencia, costo y pares inalcanzables. Si la pregunta pide visitar varios destinos, formulá el viajante con puntos a visitar, retorno y restricciones. Considerá `nx.approximation.traveling_salesman_problem` cuando una aproximación alcance y los destinos sean alcanzables entre sí. Si usás un grafo dirigido, exige conectividad fuerte. Verificá al cierre el recorrido expandido, las visitas repetidas y las restricciones. [Caminos mínimos](https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html) · [Problema del viajante](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.approximation.traveling_salesman.traveling_salesman_problem.html) |
| ¿Qué comunidades aparecen? | Usá `nx.community.louvain_communities` cuando la pregunta y la definición del vínculo lo justifiquen. Registrá peso, resolución, semilla y membresía por ID. Conservá el alcance y las decisiones sobre bucles, vínculos paralelos y subgrafos. [Louvain](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html) |

### Visualizar y comprobar al cierre

Prepará una vista estática con Matplotlib y `nx.draw_networkx`. Para explorar topología, calculá `nx.spring_layout` con semilla, método y parámetros registrados. Usá como atracción un peso que represente fuerza del vínculo o usá atracción uniforme. Para una vista geográfica, usá coordenadas y proyección documentadas. Dibujá flechas en redes dirigidas y elegí tamaños, colores y grosores con unidades y leyenda. Si las etiquetas de arista ayudan, usá `nx.draw_networkx_edge_labels` con las mismas posiciones. Guardá las posiciones y los IDs visibles. Para comparar cortes, mantené posiciones y escalas comunes para los nodos compartidos cuando sea posible. [Distribución de nodos](https://networkx.org/documentation/stable/reference/generated/networkx.drawing.layout.spring_layout.html) · [Dibujo con Matplotlib](https://networkx.org/documentation/stable/reference/generated/networkx.drawing.nx_pylab.draw_networkx.html)

En la **08**, reconstruí el grafo desde las tablas versionadas, reconciliá identidades y aristas y repetí las métricas. Rastreá las relaciones que sostienen el hallazgo hasta su evidencia. Contrastá la objeción más fuerte variando por separado corte, cobertura, umbral, dirección o definición del peso según la pregunta. Para rutas, recalculá el costo y la factibilidad. Para comunidades, compará membresías bajo semillas y resoluciones plausibles, aunque cambien sus etiquetas. Cambiá también la disposición visual con el grafo fijo si la señal nació en el dibujo. Entregá tablas, parámetros, versión de NetworkX, vista, resultado y las condiciones bajo las cuales cambia la conclusión.

---

[Mapa](../../../../MAPA.md) · doc.dda96640ee3e9a
