# Servicios geoespaciales OGC

[Directorio de fuentes y geoservicios](../../../../../vigente/references/directorio-fuentes.md)


El protocolo identifica qué objeto entrega el servicio. Leé su declaración de capacidades o conformidad, verificá la versión y guardá una petición mínima reproducible. Conservá el identificador de capa, colección o cobertura por separado de la URL base.

| Servicio | Qué entrega | Prueba mínima |
| --- | --- | --- |
| [WMS](https://www.ogc.org/standards/wms/) | Imágenes de mapa renderizadas. Algunos ofrecen `GetFeatureInfo` en capas consultables. | `GetCapabilities`, mapa pequeño con capa, CRS, ejes y extensión declarados y, si aplica, comprobación de los atributos que devuelve una ubicación. |
| [WMTS](https://www.ogc.org/standards/wmts/) | Teselas de mapas con matrices definidas. | Confirmá capa, estilo, formato, CRS, `TileMatrixSet`, nivel, orientación y límites con una tesela conocida. |
| [WFS](https://www.ogc.org/standards/wfs/) | Entidades geográficas y atributos. | Inspeccioná esquema y muestra, CRS y ejes, ID, filtros, límites de respuesta y comportamiento de paginación para la versión declarada. |
| [WCS](https://www.ogc.org/standards/wcs/) | Coberturas para acceder a valores georreferenciados, como un ráster de elevación. | Consultá la descripción de una cobertura y extraé una ventana pequeña. Verificá grilla, referencia, bandas, unidades, NoData y si hay remuestreo o reproyección. |
| [CSW](https://www.ogc.org/standards/cat/) | Búsqueda y recuperación de registros de catálogo. | Recuperá un registro por identificador e inspeccioná perfil, paginación y enlaces a recursos. Probá la distribución que te interesa por separado. |
| [OGC API Records](https://ogcapi.ogc.org/records/) y [OGC API Features](https://ogcapi.ogc.org/features/) | Records facilita descubrir metadatos. Features facilita acceder a entidades. | Verificá `/conformance`, colección, filtro, CRS, paginación y forma de recuperar el registro o entidad. |
| [STAC](https://docs.ogc.org/cs/25-004/25-004.html) | Catálogos de activos con cobertura espacial y temporal. | Abrí colección, ítem y activo. Confirmá rol, versión o nivel de procesamiento, licencia, unidades y forma de descargar o consumir el archivo. |

Si necesitás medir la altura de una celda, usá la cobertura y probá su valor y unidades. El color de su representación en WMS o WMTS sirve para inspección visual. Para comparar una captura WCS con otra distribución, fijá grilla, CRS, referencia vertical y política NoData. [Cálculo geoespacial](../../../../../vigente/references/geometria.md).

---

[Mapa](../../../../../MAPA.md) · doc.000233a31b5b76
