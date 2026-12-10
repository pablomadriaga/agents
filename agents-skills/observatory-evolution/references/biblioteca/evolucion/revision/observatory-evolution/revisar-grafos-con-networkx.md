# Revisar grafos con NetworkX

[Observatory Evolution](../../../../operacion/observatory-evolution.md)


Abrí esta ruta si una revisión afecta el modelo de red, sus métricas, una ruta, las comunidades o una visualización. En la 03 congelá las entradas y prepará el contraste. En la 04 ejecutalo y decidí qué se sostiene. En la 05 recalculá y seguí las salidas afectadas.

### Reconstruir y analizar control y candidata

1. Recuperá o armá tablas de nodos con ID y atributos, y de aristas con ID, origen, destino, tipo, vigencia, peso, unidad y evidencia cuando correspondan. Fijá el corte, universo y reglas de inclusión. Elegí `nx.Graph` para vínculos simétricos o `nx.DiGraph` para dirigidos. Usá `nx.MultiGraph` o `nx.MultiDiGraph` con claves si se necesitan vínculos paralelos. Cargá nodos con `add_nodes_from` antes de aristas con `add_edges_from`. Dejá explícitos los aislados, extremos ausentes, bucles, duplicados y cualquier agregación. [Tipos de grafos en NetworkX](https://networkx.org/documentation/stable/reference/classes/index.html)
2. Registrá qué insumos comparten control y candidata. Compará sobre el mismo conjunto de registros para aislar un cambio de construcción o algoritmo, y con la misma regla para aislar un cambio de datos. Prepará un contraste sobre evidencia independiente si comparten fuente o sesgo capaz de afectar toda la red.
3. Elegí medidas por afirmación. Reconciliá nodos y aristas por IDs. Usá `number_of_nodes`, `number_of_edges`, `degree`, `in_degree` y `out_degree` para resumir tamaño y conectividad local. Declará las componentes y el universo del diámetro. Para caminos, usá `nx.shortest_path` y un costo no negativo explícito por arista si elegís Dijkstra. Para comunidades, registrá peso, resolución y semilla de `nx.community.louvain_communities`. Para un recorrido con varios destinos, conservá objetivo, retorno, restricciones y estado de optimalidad. [Caminos mínimos](https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html) · [Louvain](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html)

### Visualizar, contrastar y decidir

Prepará vistas comparables con Matplotlib, `nx.draw_networkx` y posiciones calculadas mediante `nx.spring_layout` con semilla y parámetros registrados o con coordenadas geográficas documentadas. Conservá posiciones comunes, escalas, leyenda, sentido de las flechas, significado de los pesos e IDs visibles. Para aislar un efecto del dibujo, cambiá posiciones con la misma red. Para aislar un cambio estructural, fijá representación y contraste por IDs. [Dibujo con NetworkX](https://networkx.org/documentation/stable/reference/drawing.html)

En la **04**, reconciliá membresía de nodos y aristas, pesos y procedencia antes de interpretar diferencias de métricas. Evaluá la objeción más fuerte, como pérdida sesgada de vínculos, un duplicado que cambia la centralidad o un peso usado con significado equivocado. Variá por separado fuentes, corte, umbral, dirección, peso o semillas según la objeción. Contrastá rankings con la métrica fijada, rutas por costo y factibilidad y comunidades por pertenencia de nodos, aunque cambien los nombres de los grupos. Verificá la vuelta desde la vista o el hallazgo a los registros. Declará qué resiste, qué cambia y qué productos deben reabrirse. Si la evidencia compartida es insuficiente, conservá la objeción y qué observación podría resolverla.

---

[Mapa](../../../../MAPA.md) · doc.cbb9cb2d3e5057
