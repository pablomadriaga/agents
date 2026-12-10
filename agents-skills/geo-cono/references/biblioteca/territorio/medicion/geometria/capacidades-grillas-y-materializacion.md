# Capacidades, grillas y materialización

[Cálculo geoespacial](../../../../vigente/references/geometria.md)


- Armá una matriz para la **versión instalada** con función, formato, CRS, extensión, antecedente, fixture y resultado observado. Separá estándar, documentación y comportamiento ejecutado. GeoSPARQL tiene clases de conformidad. Seguí la del requisito concreto. Para GraphDB verificá activación, índice y configuración por repositorio. Hacé al menos una consulta con cada CRS, predicado y régimen de inferencia de producción. [OGC](https://docs.ogc.org/is/22-047r1/22-047r1.html) · [Benchmark de conformidad](https://arxiv.org/abs/2102.06139) · [GraphDB 11.1](https://graphdb.ontotext.com/documentation/11.1/geosparql-support.html) · [Apache Jena](https://jena.apache.org/documentation/geosparql/).
- Elegí entre cálculo exacto a demanda, índice espacial, grilla jerárquica y relaciones derivadas materializadas según costo, volumen, latencia y frecuencia de cambio. La coincidencia de celdas o envolventes genera candidatos. Ejecutá cálculo exacto cuando la afirmación dependa del borde real. Con uniones celda a celda, medí deduplicación, cobertura y reversibilidad.
- Si materializás relaciones, fijá resolución, algoritmo y revisión de cada geometría. Conservá el conjunto de dependencias para invalidar derivados al editar un insumo. Medí explosión de aristas, tasa de falsos candidatos y costo de recalcular.
- Para ráster, conservá en el grafo cobertura, fechas, licencia, resolución y activos. Consultá el dato con operaciones ráster adecuadas. En un COG, verificá acceso por rangos en el servicio cuando sea una obligación de producto. Para mosaicos o estadísticas zonales registrá NoData, resolución, remuestreo y política de borde. [KnowWhereGraph, §§4.2 y 4.5](https://arxiv.org/html/2502.13874v1) · [GDAL COG](https://gdal.org/en/stable/drivers/raster/cog.html).

Para elegir escenas y productos, consultá el [directorio de observación de la Tierra](../../fuentes/servicios/directorio-fuentes/imagenes-satelitales-y-observacion-de-la-tierra.md).

---

[Mapa](../../../../MAPA.md) · doc.ec893997980f6d
