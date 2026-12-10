# Métricas de red

[Análisis de redes territoriales con NetworkX](../../../../vigente/references/analisis-redes-networkx.md)


| Qué medir | Función o atributo | Cómo interpretarlo |
| --- | --- | --- |
| Tamaño y grado | `number_of_nodes`, `number_of_edges`, `degree`, `in_degree`, `out_degree` | Informá recuentos, media y mediana del grado sobre un universo definido, con su política de aislados y lazos. En redes dirigidas, distinguí entradas y salidas. Con `weight`, el grado suma los pesos incidentes. |
| Densidad | `density` | Compará con igual definición de nodos y aristas, dirección y tratamiento de lazos. Para interpretar la densidad como proporción de vínculos posibles, usá un grafo simple sin lazos y documentá cualquier reducción. |
| Componentes | `connected_components`, `weakly_connected_components`, `strongly_connected_components` | En grafos dirigidos, las componentes débiles ignoran el sentido y las fuertes requieren caminos en ambos sentidos entre sus nodos. Informá cantidad y tamaños. |
| Diámetro | `diameter` | Es el mayor de los costos mínimos entre pares. Para medirlo en tramos usá pesos unitarios. Para medirlo en distancia o tiempo, indicá el atributo en `weight` y verificá que sus valores sean positivos. Calculalo sobre una red conexa, o fuertemente conexa si es dirigida. Si calculás por componente, indicá qué fracción de nodos cubre cada valor. |
| Intermediación | `betweenness_centrality`, `edge_betweenness_centrality` | Mide participación en caminos mínimos. Para ponderarla, usá costos estrictamente positivos. Registrá normalización y, si estimás por muestreo, tamaño de muestra y semilla. La estimación depende del grafo y del costo definidos. |

Interpretá los cambios junto con la cobertura, el recorte, el período y las reglas de construcción. Cuando necesites identificar tramos críticos para el acceso, simulá su interrupción y volvé a calcular las rutas y costos relevantes. [Algoritmos de NetworkX](https://networkx.org/documentation/stable/reference/algorithms/index.html) · [Diámetro](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.distance_measures.diameter.html) · [Intermediación](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.centrality.betweenness_centrality.html)

---

[Mapa](../../../../MAPA.md) · doc.6045b350e01bf1
