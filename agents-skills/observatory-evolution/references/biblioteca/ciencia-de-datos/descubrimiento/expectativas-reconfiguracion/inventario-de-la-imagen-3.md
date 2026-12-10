# Inventario de la imagen 3

[Expectativas para la reconfiguración de Observatory Skills](../../../../investigacion-observatorios/expectativas-reconfiguracion.md)


La galería reúne doce ejemplos. Algunos son representaciones, otros son métodos analíticos o patrones de interacción. La distinción permite que el agente navegue desde el problema y llegue al instrumento adecuado.

| Elemento de la imagen | Qué clase de instrumento es | Pregunta y comprobación principal |
|---|---|---|
| **Heatmaps** | Representación matricial | ¿Dónde se concentran valores o similitudes? Identificar escalas, filas, columnas y medida de cada celda. |
| **Grafos temporales** | Representación de relaciones con tiempo | ¿Cuándo aparecen o desaparecen vínculos? Requiere aristas fechadas o cortes comparables. Un grafo estático muestra un solo estado. |
| **Sankey** | Representación de flujos dirigidos con magnitud | ¿Cuánto se transfiere entre etapas, sectores o lugares? Definir unidades, orígenes, destinos y tratamiento de faltantes. Verificar que el ancho represente la magnitud declarada. [d3-sankey](https://github.com/d3/d3-sankey) |
| **Clustering** | Método de agrupamiento | ¿Qué observaciones forman grupos según una distancia o criterio? Evaluar sensibilidad con distintas escalas, parámetros y bases. |
| **Análisis espacial** | Familia metodológica | ¿Dónde hay concentración, dispersión o cobertura insuficiente? Verificar escala, denominadores, geocodificación y frontera del análisis. |
| **Radar multidimensional** | Representación de perfiles por ejes | ¿En qué dimensiones difieren unos pocos perfiles? Fijar escalas y orden de ejes. Para comparar diferencias precisas, evaluar puntos o barras alineadas. [Radar y sus limitaciones](https://www.data-to-viz.com/caveat/spider.html) |
| **UMAP y t-SNE** | Algoritmos de proyección exploratoria | ¿Qué vecindades aparecen al reducir dimensiones? Verificar la señal en las variables originales y revisar parámetros y semillas. |
| **Series temporales** | Representación de valores ordenados en el tiempo | ¿Qué cambió, cuándo y durante cuánto tiempo? Definir qué representa cualquier banda y comprobar cobertura, estacionalidad y revisiones. |
| **Coordenadas paralelas** | Representación multivariable | ¿Qué perfiles o valores se apartan del resto? Registrar el orden y escala de ejes y recuperar las observaciones seleccionadas. |
| **Ridgeline plots** | Representación de distribuciones superpuestas | ¿Cómo se desplazan o cambian las distribuciones entre períodos o grupos? Revisar tamaño de muestra, escala y suavizado. |
| **Simulaciones** | Metodología de evaluación de escenarios | ¿Qué resultados son posibles bajo distintos supuestos? Registrar el modelo, escenarios, parámetros y significado de la variación. |
| **Vistas coordinadas** | Patrón de interacción | ¿Cómo se ve el mismo subconjunto en un mapa, una serie y una tabla? Verificar identidades, equivalencia de filtros y granularidad. |

El desarrollo previo documenta métodos, alternativas y pruebas para varias de estas capacidades. Sankey y radar aparecen acá como capacidades que conviene hacer explícitas. Su valor para un caso concreto depende de la pregunta, de los datos y de la alternativa de comparación. [Mapa de Visual Intelligence](../../../analisis/visual-y-redes/representaciones/inteligencia-visual/instrumentos-segun-la-pregunta.md)

---

[Mapa](../../../../MAPA.md) · doc.695e4172f65553
