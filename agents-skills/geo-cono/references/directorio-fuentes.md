# Directorio de fuentes y geoservicios

[Volver a geo-cono](../SKILL.md) · [APIs argentinas y accesos comprobados](apis-argentinas.md) · [Contrato del geocatálogo](fuentes-cono-sur.md#del-catálogo-al-dato) · [Infraestructura de conocimiento](infraestructura-conocimiento.md)

## Índice

- [Portales públicos y cartografía abierta](#portales-públicos-y-cartografía-abierta)
- [IDE nacionales, provinciales, municipales y temáticas](#ide-nacionales-provinciales-municipales-y-temáticas)
- [Estadísticas territoriales](#estadísticas-territoriales)
- [Servicios geoespaciales OGC](#servicios-geoespaciales-ogc)
- [Imágenes satelitales y observación de la Tierra](#imágenes-satelitales-y-observación-de-la-tierra)
- [Repositorios, buscadores y biodiversidad](#repositorios-buscadores-y-biodiversidad)
- [Ficha de selección](#ficha-de-selección)

Elegí fuentes por pregunta, autoridad, escala, período y forma de acceso. Contrastá la cobertura y la aptitud de la distribución que vas a usar. Un portal, un servicio y una colección pueden tener distintos responsables. Verificá las condiciones de acceso y reutilización por recurso. En el Observatorio, revisá los conectores y archivos existentes antes de consultar fuentes en vivo y aplicá la autorización de consulta vigente en el proyecto.

## Portales públicos y cartografía abierta

| Recurso | Uso y punto de entrada | Qué comprobar |
| --- | --- | --- |
| Datos Argentina | Descubrir datasets y distribuciones de organismos públicos. [Portada](https://datos.gob.ar/es/) · [Listado de datasets](https://www.datos.gob.ar/dataset) · [Sección geoespacial](https://datos.gob.ar/ar/acerca/seccion/datos-geoespaciales) | Son entradas del mismo portal. Conservá ID de dataset y distribución, organismo publicador, enlace de descarga o API, actualidad y licencia del recurso. |
| Argentina.gob.ar | Ubicar el área temática y su portal o catálogo propio. [Datos Abiertos](https://www.argentina.gob.ar/datos-abiertos) | Confirmá la sección temática. Para una pregunta geoespacial, seguí el enlace al productor y a la ficha de la capa. |
| OpenStreetMap | Base colaborativa para red vial, senderos, puntos de interés y contexto. [Mapa y datos](https://www.openstreetmap.org/) · [Licencia y atribución](https://www.openstreetmap.org/copyright) | Fijá fecha de extracción, IDs y etiquetas. Revisá completitud local, clasificaciones y restricciones de acceso. Corroborá transitabilidad actual o atributos oficiales con el organismo competente. |
| Natural Earth | Datos vectoriales y ráster generalizados para mapas regionales o globales. [Distribuciones](https://www.naturalearthdata.com/downloads/) · [Condiciones de uso y escalas](https://www.naturalearthdata.com/about/terms-of-use/) | Elegí escala de 1:10 M, 1:50 M o 1:110 M. Para límites detallados, predios, caminos locales o mediciones de precisión buscá cartografía de la escala adecuada. |

## IDE nacionales, provinciales, municipales y temáticas

| Ámbito | Punto de entrada y función | Qué comprobar |
| --- | --- | --- |
| Nacional | IDERA permite descubrir productores, catálogos y servicios. [Catálogo de metadatos](https://servicios.idera.gob.ar/geonetwork/srv/spa/catalog.search) · [Perfil de Metadatos](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) · [Catálogo de Objetos Geográficos](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf) | La ficha identifica al productor y la distribución. Usá el catálogo de objetos para interpretar las clases y el perfil aplicable para los metadatos. |
| Provincial | Buscá la IDE de la provincia. En Córdoba, [IDECOR](https://www.idecor.gob.ar/mapas-para-descargar/) publica mapas y distribuciones provinciales. | Verificá tema, cobertura, productor, autoridad y revisión. Un mapa catastral sirve según el alcance de la capa y el documento que la respalda. |
| Municipal | Buscá el geoportal, visor o catálogo del gobierno local. IDERA lista visores y en Córdoba hay capas municipales publicadas con IDECOR. [Directorios de IDERA](https://www.idera.gob.ar/index.php/publicaciones/noticias/nuevos-buscadores-de-geoservicios-geoportales-y-visualizadores) · [Ejemplos municipales de Córdoba](https://www.idecor.gob.ar/gestion-local-con-mapas-abiertos-43-municipios-de-cordoba-ponen-sus-datos-al-servicio-de-la-ciudadania/) | Registrá jurisdicción, custodio, cobertura efectiva y si el visor ofrece una distribución verificable. Contrastá los límites antes de combinar capas locales. |
| Temático | Consultá al organismo de ambiente, catastro, agua, vialidad u obras según lo que se quiera acreditar. [Sistemas de información ambiental de Argentina](https://www.argentina.gob.ar/jefatura/turismo-y-ambiente/ambiente/articulacion-ambiental/acceso-la-informacion-ambiental/sistemas) · [Catastro Córdoba e IDECOR](https://www.catastrocordoba.gob.ar/ca/idecor/) | Registrá autoridad por atributo, período y acto, plano o observación que lo respalda. Una capa de obra puede acreditar posición. El estado de obra requiere evidencia específica. |

Complementá con las rutas nacionales y regionales de [Fuentes del Cono Sur](fuentes-cono-sur.md#argentina-y-el-contexto-local).

## Estadísticas territoriales

| Recurso | Uso | Qué comprobar |
| --- | --- | --- |
| INDEC y Redatam | Censos, bases, encuestas y cobertura geográfica. [Bases del INDEC](https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos-3) | Unidad, edición, universo, denominador, cobertura muestral, código geográfico y límites de esa edición. |
| Organismos estadísticos provinciales | Buscar series y desagregaciones jurisdiccionales. [Directorio provincial del INDEC](https://www.indec.gob.ar/indec/web/Institucional-Indec-SEN_Provinciales-414) · [Estadística de Córdoba](https://estadistica.cba.gov.ar/) | Consultá ficha metodológica, código, cobertura, series comparables y productor del indicador. |
| CEPALSTAT | Comparación regional y series estadísticas. [Portal CEPALSTAT](https://statistics.cepal.org/portal/cepalstat/) | Fijá definición, unidad, cobertura geográfica, fuente nacional, versión y cualquier ajuste de armonización. |
| Banco Mundial | Indicadores y series comparativas. [World Bank Open Data](https://data.worldbank.org/) | Consultá nivel de agregación, código de indicador, fuente primaria, revisión y si el dato es observado, estimado o modelado. |

Vinculá cada indicador con el límite y código correspondientes al período. Para estimaciones territoriales, aplicá [comparabilidad y cobertura](fuentes-cono-sur.md#comparaciones-defendibles).

## Servicios geoespaciales OGC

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

Si necesitás medir la altura de una celda, usá la cobertura y probá su valor y unidades. El color de su representación en WMS o WMTS sirve para inspección visual. Para comparar una captura WCS con otra distribución, fijá grilla, CRS, referencia vertical y política NoData. [Cálculo geoespacial](geometria.md).

## Imágenes satelitales y observación de la Tierra

| Recurso | Qué permite buscar o hacer | Qué comprobar |
| --- | --- | --- |
| CONAE | Productos y servicios de observación de la Tierra de la agencia argentina, incluidos productos SAOCOM. [Catálogos abiertos](https://www.argentina.gob.ar/ciencia/conae/transparencia/catalogos-de-datos-abiertos) · [Servicios](https://www.argentina.gob.ar/ciencia/conae/servicios-de-la-comision-nacional-de-actividades-espaciales-conae) | Producto, fecha de adquisición, área, resolución, nivel de procesamiento, acceso y condiciones de uso. |
| Google Earth Engine (GEE) | Catálogo de colecciones y plataforma de procesamiento. [Catálogo GEE](https://developers.google.com/earth-engine/datasets/catalog) | ID exacto de colección, código y versión de los insumos, criterios de máscara, proyección y escala de exportación. Revisá acceso y condiciones del proyecto y del producto. |
| Copernicus Data Space Ecosystem | Acceso a colecciones Copernicus y otros productos disponibles. [Colecciones](https://dataspace.copernicus.eu/data-collections) · [Catálogo STAC](https://documentation.dataspace.copernicus.eu/APIs/STAC.html) | Colección, mosaico o escena, órbita o tesela, nivel, máscaras del producto, versión, formato y activo de descarga. |
| Planet | Proveedor de imágenes y productos de observación terrestre. El logotipo de la lámina corresponde a Planet. [Catálogo de Planet](https://docs.planet.com/data/) | Producto, cobertura, condiciones de acceso, licencia de la cuenta y derechos de redistribución del activo o derivado. |
| Microsoft Planetary Computer | Otra plataforma de acceso a catálogos geoespaciales por STAC. [Documentación](https://planetarycomputer.microsoft.com/docs/) | Identificá colección y activos, política de acceso y permisos de cada colección. Si una URL firmada vence, conservá el ID persistente del ítem y el método de acceso. |
| Landsat, Sentinel y MODIS | Familias de misiones, sensores o productos. [Landsat, USGS](https://www.usgs.gov/landsat-missions) · [Sentinel, colecciones Copernicus](https://dataspace.copernicus.eu/data-collections) · [MODIS, NASA](https://modis.gsfc.nasa.gov/data/) | Elegí un producto concreto. Revisá resolución espacial y temporal, bandas, unidades, coeficientes, correcciones, calidad, cobertura y comparabilidad entre fechas. |

Conservá escena o ítem, sensor, fecha de adquisición, fecha de procesamiento, banda o variable, máscaras, cobertura útil y receta de cálculo. Para comparar fechas, verificá estación, consistencia del producto y resolución efectiva. Probá un caso con nube, sombra o dato ausente. Para una inferencia de cambio o impacto, documentá qué evidencia independiente sostiene la interpretación. [Cálculo ráster](geometria.md#capacidades-grillas-y-materialización).

## Repositorios, buscadores y biodiversidad

| Recurso | Uso | Qué comprobar |
| --- | --- | --- |
| [Zenodo](https://zenodo.org/) y [Figshare](https://figshare.com/) | Datos y artefactos de investigación, con registros y DOI cuando corresponda. | Revisá autoría, versión, licencia, método y archivos. Citá el DOI de la versión usada si está disponible. [Versiones en Zenodo](https://help.zenodo.org/docs/deposit/manage-versions/) · [Citas en Figshare](https://info.figshare.com/user-guide/how-to-share-cite-or-embed-your-items/) |
| [Google Dataset Search](https://datasetsearch.research.google.com/help) | Buscador que permite localizar fichas de terceros. | Abrí el registro del productor o repositorio. Confirmá acceso, versión, licencia, procedencia y si dos resultados apuntan a la misma distribución. |
| [GitHub](https://docs.github.com/en/repositories) | Proyectos, código, esquemas, ejemplos y datos cuando el proyecto los publica. | Fijá commit, tag o release. Comprobá licencia del código y de los datos por separado, y el origen de archivos generados o copiados. |
| [GBIF](https://www.gbif.org/) | Información sobre biodiversidad, incluidas ocurrencias publicadas por distintos productores. | Conservá dataset y descarga citables. Revisá identificación, coordenadas, incertidumbre espacial, fecha, licencia, duplicados y sesgos de muestreo. Para estimar ausencias o cambios de abundancia necesitás un diseño adecuado. [Calidad de ocurrencias](https://techdocs.gbif.org/en/data-publishing/data-quality-recommendations) · [Guía de citación](https://www.gbif.org/citation-guidelines) |

## Ficha de selección

Reutilizá el [contrato del geocatálogo](fuentes-cono-sur.md#del-catálogo-al-dato). Para decidir si usar una fuente, guardá **pregunta y unidad geográfica**, **fuente competente**, **registro y distribución exacta**, **ámbito y resolución**, **versión y fechas**, **condiciones de acceso y reutilización**, **prueba de aptitud** y **limitación material**. Si vas a cruzarla con otra capa, comprobá [aptitud y compatibilidad](calidad-relaciones.md). Si la selección depende de una duda técnica, usá el [protocolo de tres referencias](investigacion.md#tres-referencias-por-duda).

Ejemplo. Para buscar una serie anual de cobertura terrestre de Cruz del Eje, usá un catálogo para localizar activos, la entidad productora para interpretar clases y la distribución exacta para calcular. Verificá que las revisiones cubran el departamento, apliquen una definición y resolución compatibles y distingan NoData. La disponibilidad de una imagen en un visor acredita que se puede visualizar esa representación. El cambio cuantificado depende de los valores, de las clases y del método usados.
