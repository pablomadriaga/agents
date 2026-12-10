# Análisis, cierre y entrega

[Observatory Intelligence](../../../../operacion/observatory-intelligence.md)


Elegí método y software por insumos y pregunta. Usá **SQL** para cortes y denominadores, **R** para inferencia, **Python/pandas** para preparación y minería tabular, **NetworkX** para redes y centralidad, **Julia** con **DifferentialEquations.jl/SciML** para dinámica y **JuMP** con un solucionador adecuado para optimización de ubicaciones, cobertura, distancias o restricciones. Usá **RCall.jl** cuando una ejecución en Julia necesite invocar R. Para escenarios, guardá supuestos, unidades, restricciones, incertidumbre y costo de la decisión.

Medí elegibles, observables, capturados e interpretables por estrato. Si los faltantes pueden cambiar el sentido del resultado, registrá qué mecanismo MCAR, MAR o MNAR estás suponiendo y reportá sensibilidad o cotas de identificación. Si dos mecanismos producen la misma evidencia, especificá qué observación ayudaría a decidir. Distinguí fenómeno, publicación, instrumento, método, interpretación y propósito. Para afirmaciones causales fijá unidad, estimando, tiempo, asignación, soporte y supuestos. Usá controles negativos, ajuste por causas comunes o sensibilidad a confusión omitida si el diseño lo sostiene. Separá exploración y confirmación por tiempo, entidad, origen o red según dependencia.

En la 08, registrá qué se pudo reconstruir, qué cambios se confirmaron, qué explicaciones resistieron y qué sigue abierto. Verificá en el cierre la cobertura y membresía por estrato, los deltas contra el corte equivalente, los contrastes reservados o independientes y la reproducción de vistas e informes desde sus entradas. Para conclusiones sensibles documentá qué supuesto o magnitud haría cambiar la decisión. Entregá el artefacto solicitado y su ubicación, versiones, IDs de evidencia, incertidumbre, objeciones, límites y próximo paso de investigación.

| Pregunta visual | Instrumento y referencia |
| --- | --- |
| Comparar concentración o similitud | Heatmaps, con unidad por celda y denominador. [Vega-Lite](https://vega.github.io/vega-lite/examples/rect_heatmap.html) |
| Examinar relaciones o comunidades | Grafos con ID, tipo, fecha, dirección y respaldo por arista. [Cytoscape.js](https://js.cytoscape.org/) |
| Investigar concentración espacial | Mapas de puntos, densidad o tasas con geometría y denominador versionados. [deck.gl](https://deck.gl/docs) |
| Examinar flujos | Sankey con dirección, unidad, balance y membresía si se afirman trayectorias. [D3 Sankey](https://github.com/d3/d3-sankey) |
| Explorar series o agrupamientos | Series con incertidumbre o proyecciones con variables originales recuperables. Enlazá filtros y selecciones mediante los mismos IDs. [Galería de Vega-Lite](https://vega.github.io/vega-lite/examples/) |

Usá Superset o Tableau cuando haga falta exploración interactiva operativa. Para informes, tableros, sitios o libros reproducibles, usá **Quarto** con el motor que corresponda, el archivo fuente, versiones de entradas, código y entorno. [Quarto](https://quarto.org/docs/guide/)

---

[Mapa](../../../../MAPA.md) · doc.39aa06ff58ea5d
