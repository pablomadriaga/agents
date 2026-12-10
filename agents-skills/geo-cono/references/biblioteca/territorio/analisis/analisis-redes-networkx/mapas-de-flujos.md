# Mapas de flujos

[Análisis de redes territoriales con NetworkX](../../../../vigente/references/analisis-redes-networkx.md)


1. **Prepará la tabla origen-destino.** Conservá origen, destino, volumen, unidad, período, cobertura y procedencia. Agregá solo observaciones comparables y mantené el sentido de cada par. Identificá ceros observados, datos faltantes y enlaces fuera de cobertura.
2. **Ubicá los nodos con las coordenadas del territorio.** Pasá a `pos` las coordenadas de cada nodo en el CRS de la base cartográfica. En el dibujo con Matplotlib, usá `draw_networkx_nodes` para asignar tamaños según la magnitud elegida y `draw_networkx_edges` con `edgelist`, `width` y flechas para representar selección, volumen y sentido. Prepará anchos en el mismo orden que `edgelist` y tamaños en el de `nodelist`. Reservá `spring_layout` con semilla para un diagrama de relaciones.
3. **Elegí la geometría según la evidencia.** Rotulá las líneas entre orígenes y destinos como conexiones entre esos puntos. Para mostrar flujos sobre tramos, dibujá las geometrías de la red y documentá cómo se observó o asignó el flujo a cada tramo. Hacé visibles los dos sentidos cuando ambos importen.
4. **Verificá qué queda visible.** Aplicá el umbral de dibujo después de calcular el total del universo comparable. Guardá la tabla previa al filtro e indicá qué proporción del volumen muestra el mapa cuando pueda calcularse. Documentá en la leyenda el período, la unidad, el umbral y las escalas de ancho y tamaño. Usá escalas comparables entre mapas de una serie. [Dibujo en NetworkX](https://networkx.org/documentation/stable/reference/drawing.html) · [Diseño de mapas temáticos](../ciclo-analisis/diseno-de-mapas-tematicos.md)

---

[Mapa](../../../../MAPA.md) · doc.e4dd0595bd28e5
