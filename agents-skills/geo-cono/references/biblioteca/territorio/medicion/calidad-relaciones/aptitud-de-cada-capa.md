# Aptitud de cada capa

[Calidad de capas y relaciones derivadas](../../../../vigente/references/calidad-relaciones.md)


Trabajá con un original identificable y una revisión de trabajo. Para la pregunta concreta, registrá cómo se comprobó la aptitud y qué parte del universo quedó fuera. Usá estas dimensiones cuando correspondan al producto. [ISO 19157‑1, calidad](https://committee.iso.org/sites/tc211/home/projects/projects---complete-list/iso-19157-1.html) · [OGC/W3C, publicación de datos espaciales](https://www.w3.org/TR/sdw-bp/).

| Dimensión | Verificación y contraprueba |
| --- | --- |
| Cobertura y completitud | Compará extensión, período y tipos esperados con lo recibido. Separá cobertura desconocida, resultado negativo, faltante y error de captura. Contrastá un área sin registros con otra conocida o con el universo declarado. |
| Identidad y consistencia | Revisá granularidad, claves, duplicados, objetos multipartes, geometrías inválidas y reglas topológicas del conjunto. Contá descartes antes y después. Un mismo establecimiento puede tener varias sedes válidas. |
| Calidad posicional | Buscá escala, resolución, exactitud y método de levantamiento. Usá referencias independientes cuando la decisión dependa de un borde fino. La resolución de la celda y el número de decimales describen propiedades distintas de la exactitud. |
| Calidad temática | Confirmá clases, códigos, unidades, denominadores y método de clasificación. Revisá cambios en la leyenda y categorías desconocidas. Si la fuente es un modelo, examiná errores por clase y zonas donde va a usarse. |
| Calidad temporal | Conservá vigencia o adquisición, publicación y captura. Verificá resolución temporal, cobertura, revisiones y compatibilidad con la fecha de la pregunta. |
| Representación de ráster | Inspeccioná CRS y referencia vertical cuando corresponda, grilla, bandas, unidad, escala, factor, NoData, máscara de calidad y huella efectiva. Probá una celda conocida y otra en borde o fuera de cobertura. |

---

[Mapa](../../../../MAPA.md) · doc.7da8306d9c8789
