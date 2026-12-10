# Vistas coordinadas

[Visual Intelligence](../../../../../investigacion-observatorios/inteligencia-visual.md)


**Coordinated Multiple Views** describe un sistema con vistas relacionadas que pueden compartir un estado de selección o responder a eventos de otras vistas. El laboratorio ficticio muestra un filtro global por sector. **Brushing and linking** añade la selección directa dentro de una representación, por ejemplo dibujar un rectángulo en el mapa y resaltar los mismos establecimientos en la serie y el grafo. Elegir entre resaltar y filtrar debe ser parte del diseño del caso. [Roberts, revisión de CMV](https://www.cs.kent.ac.uk/pubs/2007/2559/) · [Becker y Cleveland, brushing](https://www.tandfonline.com/doi/abs/10.1080/00401706.1987.10488204) · [Vega-Lite, selecciones](https://vega.github.io/vega-lite/docs/selection.html)

Para probar una vista coordinada hay que fijar el universo de referencia, qué IDs selecciona cada gesto, cómo se proyecta de un nivel agregado al dato base y cómo se combinan o limpian las selecciones. Un área puede seleccionar establecimientos para el mapa y períodos para una serie. La vista debe explicar esa relación si opera con granularidades distintas. Conviene probar también selección con teclado o controles equivalentes, y registrar filtros activos, recuentos y denominadores para poder revisar una observación después. [Percepción gráfica](https://faculty.washington.edu/aragon/classes/hcde411/w13/readings/cleveland84.pdf) · [WCAG, contraste no textual](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

**Alternativas pendientes.** Las vistas estáticas permiten comparar situaciones con bajo costo de operación. La coordinación declarativa facilita guardar selección, transformaciones y codificaciones en un artefacto. Un motor de vistas con consultas sobre la base puede ser útil cuando crecen los datos o cambia su granularidad. Compararlas con el mismo caso antes de decidir. Guardar la especificación visual y también la versión de datos, parámetros, selección, transformaciones y runtime que permitan reconstruir la observación. [Vega-Lite, gramática interactiva](https://idl.uw.edu/papers/vega-lite) · [Mosaic, coordinación sobre datos consultables](https://idl.uw.edu/papers/mosaic)

---

[Mapa](../../../../../MAPA.md) · doc.0faa0d1326d5d3
