# Cálculo geoespacial

[Volver a geo-cono](../SKILL.md) · [Bibliografía técnica](bibliografia.md#geometría-motores-y-formatos) · [Calidad de capas y relaciones](calidad-relaciones.md) · [Herramientas de análisis](herramientas-analisis.md)

## Índice

- [CRS y contrato geométrico](#crs-y-contrato-geométrico)
- [Elegir la operación](#elegir-la-operación)
- [Rutas y accesibilidad](#rutas-y-accesibilidad)
- [Capacidades, grillas y materialización](#capacidades-grillas-y-materialización)

## CRS y contrato geométrico

Registrá el CRS fuente y el normalizado, el orden declarado de ejes, unidades, tipo, dimensionalidad, escala o precisión conocida, geometría original y operación de transformación. Si importan datum dinámico, elevaciones o precisión fina, registrá realización, época, referencia vertical y recursos de transformación. Comprobá coordenadas con un punto conocido y deliberadamente asimétrico.

- En GeoSPARQL WKT la tupla usa los ejes del SRS. Sin IRI, el estándar asigna CRS84. Por ejemplo, los dos literales siguientes describen el mismo punto ideal en la convención normativa. Probá su equivalencia en el motor concreto antes de aceptar EPSG:4326 con orden formal.
- GeoJSON RFC 7946 codifica primeras coordenadas longitud y latitud en grados, en WGS 84. Revisá el contrato de cada interfaz y su convención de bbox. Verificá que la transformación realmente intercambie o reproyecte cuando corresponda.
- Asignar un SRID declara qué significan números existentes. Transformar cambia las coordenadas. Conservá el original si debés reparar o reproyectar y registrá la operación, motor, recursos y pérdida de precisión cuando importe.
- La validación topológica puede ser bidimensional. Revisá Z, cruces elevados, huecos interiores y geometrías multipartes con controles acordes a la pregunta.

```turtle
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
<urn:geo-cono:control> geo:asWKT
    "<http://www.opengis.net/def/crs/OGC/1.3/CRS84> POINT(-64 -30)"^^geo:wktLiteral ,
    "<http://www.opengis.net/def/crs/EPSG/0/4326> POINT(-30 -64)"^^geo:wktLiteral .
```

Fuentes [GeoSPARQL 1.1, §10.8](https://docs.ogc.org/is/22-047r1/22-047r1.html) · [PROJ FAQ](https://proj.org/en/stable/faq.html) · [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) · [PostGIS ST_Transform](https://postgis.net/docs/ST_Transform.html).

## Elegir la operación

| Pregunta | Operación | Caso que la refuta |
| --- | --- | --- |
| ¿Está dentro de la zona? | Definí si el borde cuenta. Usá el predicado topológico que coincida con esa definición y el par de tipos | Punto sobre borde, sobre vértice y dentro de hueco |
| ¿Qué objetos están a una distancia máxima? | Distancia geodésica o en CRS proyectado apropiado y unidades convertidas. Preferí una operación indexable cuando exista | Punto justo dentro y justo fuera del umbral y distancia medida desde el borde o desde el centroide |
| ¿Cuánto se intersectan dos polígonos? | Filtro de candidatos seguido de intersección exacta. Registrá área/unidad o razón y denominador | Contacto de borde con área cero, geometría inválida y multiparte |
| ¿Qué activo toca el tramo? | Intersección 2D sobre las revisiones acordadas y verificación de contexto si importa causación o tránsito | Puente y cauce coincidentes en planta, sin conexión material implícita |
| ¿Se puede llegar en bicicleta? | Red con sentido, costo, restricciones, anclajes y estado del tramo por fecha | Camino interrumpido, entrada privada o ruta en sentido contrario |

Leé la semántica de `geometry` y `geography` de cada función. En PostGIS, `ST_DWithin` opera en unidades del CRS para `geometry` y en metros para `geography`. Verificá el modelo esferoidal y la indexación según tipo y versión. Ensayá una medida conocida, bordes, nulos y geometrías vacías. [ST_DWithin](https://postgis.net/docs/ST_DWithin.html) · [ST_Relate](https://postgis.net/docs/ST_Relate.html) · [ST_IsValid](https://postgis.net/docs/ST_IsValid.html).

## Rutas y accesibilidad

Para interiores, agregá piso o referencia vertical, espacios y transiciones con el tipo y estado de cada acceso. En un fixture de dos pisos superpuestos solo deben conectar las escaleras, ascensores o pasajes registrados. Cuando un producto use geometría urbana 3D, declarale nivel de detalle, referencia vertical y revisión. Comprobá conservación de IDs y semántica entre el dataset y sus derivados de visualización. [IndoorGML](desarrollos-internacionales.md#corea-del-sur) · [PLATEAU](desarrollos-internacionales.md#japón).

1. Versioná la red. Cada tramo conserva ID, geometría, nodos origen y destino, sentido acreditado, modo, restricciones, intervalo de validez, costo y unidad. La unión lógica entre aristas exige una intersección a nivel, conexión topológica u otro dato acreditado.
2. Anclá origen y destino a accesos representativos. Conservá ubicación original, ubicación anclada, tramo elegido, tolerancia y motivo. Probá ramas paralelas, cruces a distinto nivel y anclajes fuera de cobertura. Tratá aristas desconocidas con una política explícita según la pregunta.
3. Ejecutá el algoritmo de red y devolvé secuencia, sentido, costo, km o tiempo, revisiones y método. Diferenciá ruta cartográfica, acceso confirmado, acceso indeterminado y ausencia de ruta en la red bajo las restricciones evaluadas. El último estado depende de cobertura suficiente para esa afirmación.
4. En cierres, inundaciones y accesos sensibles, verificá fecha, evidencia y jurisdicción para los tramos decisivos. Registrá alternativas solo cuando su cobertura y estado las sostengan. Conservá evidencia de campo o del organismo cuando sea el fundamento de una confirmación.

## Capacidades, grillas y materialización

- Armá una matriz para la **versión instalada** con función, formato, CRS, extensión, antecedente, fixture y resultado observado. Separá estándar, documentación y comportamiento ejecutado. GeoSPARQL tiene clases de conformidad. Seguí la del requisito concreto. Para GraphDB verificá activación, índice y configuración por repositorio. Hacé al menos una consulta con cada CRS, predicado y régimen de inferencia de producción. [OGC](https://docs.ogc.org/is/22-047r1/22-047r1.html) · [Benchmark de conformidad](https://arxiv.org/abs/2102.06139) · [GraphDB 11.1](https://graphdb.ontotext.com/documentation/11.1/geosparql-support.html) · [Apache Jena](https://jena.apache.org/documentation/geosparql/).
- Elegí entre cálculo exacto a demanda, índice espacial, grilla jerárquica y relaciones derivadas materializadas según costo, volumen, latencia y frecuencia de cambio. La coincidencia de celdas o envolventes genera candidatos. Ejecutá cálculo exacto cuando la afirmación dependa del borde real. Con uniones celda a celda, medí deduplicación, cobertura y reversibilidad.
- Si materializás relaciones, fijá resolución, algoritmo y revisión de cada geometría. Conservá el conjunto de dependencias para invalidar derivados al editar un insumo. Medí explosión de aristas, tasa de falsos candidatos y costo de recalcular.
- Para ráster, conservá en el grafo cobertura, fechas, licencia, resolución y activos. Consultá el dato con operaciones ráster adecuadas. En un COG, verificá acceso por rangos en el servicio cuando sea una obligación de producto. Para mosaicos o estadísticas zonales registrá NoData, resolución, remuestreo y política de borde. [KnowWhereGraph, §§4.2 y 4.5](https://arxiv.org/html/2502.13874v1) · [GDAL COG](https://gdal.org/en/stable/drivers/raster/cog.html).

Para elegir escenas y productos, consultá el [directorio de observación de la Tierra](directorio-fuentes.md#imágenes-satelitales-y-observación-de-la-tierra).
