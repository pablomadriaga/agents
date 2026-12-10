# Bibliografía comentada

[Volver a geo-cono](../procedimiento-previo.md) · [Autores y canales](autores.md) · [Fuentes internacionales](desarrollos-internacionales.md) · [Protocolo](investigacion.md)

Consulta inicial del 4 de diciembre de 2026. Cada fila registra una página distinta y la decisión para la que sirve. Los enlaces de autores, publicaciones y canales amplían el directorio. Los estándares, las notas de trabajo, los estudios y las experiencias de producto tienen alcances diferentes.

La ampliación del 5 de diciembre incorpora las fuentes de [IDE, GKI y razonamiento geográfico](infraestructura-conocimiento.md) y el [directorio de fuentes y geoservicios](directorio-fuentes.md).

Las referencias para [calidad de relaciones](calidad-relaciones.md), [ciclo de análisis y cartografía](ciclo-analisis.md) y [herramientas de análisis](herramientas-analisis.md) acompañan cada método en su módulo.

El inventario de [APIs argentinas](apis-argentinas.md) enlaza contratos del publicador y distingue pruebas de acceso de documentación. [Interoperabilidad](interoperabilidad.md) reúne estándares y pruebas para conservar el significado al integrar datos.

La ampliación de [ontologías y vocabularios de geociencias](ontologias-geociencias.md) enlaza las 14 entradas de la lámina con sus fuentes mantenedoras. La [guía de diseño](../../biblioteca/conocimiento/geosemantica/vocabularios/diseno-ontologias/lecturas-de-referencia.md) reúne los capítulos de CDG‑IDERA y aportes complementarios de autores e instituciones.

## Artículos iniciales

| Página solicitada | Evidencia y adopción |
| --- | --- |
| [I01 · KnowWhereGraph, Zhu et al., arXiv v1](https://arxiv.org/html/2502.13874v1) | §§4.1–4.5. Observaciones, intervalos, regiones, grillas jerárquicas y procedencia en varios niveles. Adaptar el patrón según volumen y cobertura. Sus cifras y niveles S2 describen ese proyecto |
| [I02 · Spatial GraphRAG, Graphwise](https://graphwise.ai/blog/geoai-how-graphrag-unlocks-complex-geospatial-knowledge/) | Divulgación de una tesis. Recuperar consulta, datos y evaluación como evidencias separadas. Validar cifras con el original y medir en la pregunta local |
| [I03 · Sincronización de grafos, Esri](https://www.esri.com/arcgis-blog/products/arcgis-knowledge/developers/best-practices-for-knowledge-graph-service-sync-performance) | Experiencia de ArcGIS Enterprise 12.1 sobre deltas, filtros e impacto de procedencia. Adoptar medición por tamaño de cambio y selectividad. Los detalles del servicio requieren su versión |
| [I04 · Knowledge Graph Best Practices, DataAIHub](https://www.dataaihub.co/learn/knowledge-graph-best-practices) | Introducción editorial. Recuperar preguntas de uso, validación y gobernanza de identidad. Contrastar la recomendación sobre `sameAs` con OWL y tratar porcentajes orientativos como ejemplos. La página consultada no proporciona evidencia suficiente para convertirlos en umbrales |

## Estándares y guías

| Página adicional | Qué aporta |
| --- | --- |
| [F01 · OGC GeoSPARQL 1.1](https://docs.ogc.org/is/22-047r1/22-047r1.html) | Modelos para objetos y geometrías, ejes, funciones, clases de conformidad y pruebas normativas |
| [F02 · SPARQL 1.1 Query Language](https://www.w3.org/TR/sparql11-query/) | Dataset, grafos nombrados, consultas, patrones opcionales y agregación |
| [F03 · SHACL](https://www.w3.org/TR/shacl/) | Formas, focos, validación y reportes de conformidad |
| [F04 · PROV-O](https://www.w3.org/TR/prov-o/) | Entidad, actividad, agente, uso, derivación y generación para linaje |
| [F05 · DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) | Catálogo, datasets, distribuciones, servicios, series y metadatos de versión |
| [F06 · OWL-Time, Recomendación 2017](https://www.w3.org/TR/2017/REC-owl-time-20171019/) | Instantes, intervalos, posiciones y relaciones temporales |
| [F07 · SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) | Observaciones, fenómeno, procedimiento y resultado |
| [F08 · OGC API Records, Parte 1](https://docs.ogc.org/is/20-004r1/20-004r1.html) | Contrato de descubrimiento de metadatos mediante registros |
| [F09 · OGC API Features, Parte 1](https://docs.ogc.org/is/17-069r4/17-069r4.html) | Consulta y acceso a entidades mediante colecciones y filtros del núcleo |
| [F10 · Data on the Web Best Practices](https://www.w3.org/TR/dwbp/) | Identificadores, versionado, licencias, calidad y metadatos de uso |
| [F11 · Spatial Data on the Web Best Practices](https://www.w3.org/TR/sdw-bp/) | Edición de trabajo sobre publicación, geometrías, enlaces y documentación espacial |
| [F12 · SKOS Reference](https://www.w3.org/TR/skos-reference/) | Conceptos, relaciones en esquemas y mapeos con semánticas distintas |
| [F13 · OWL 2 Structural Specification](https://www.w3.org/TR/owl2-syntax/) | Semántica de identidad a nivel de axioma y uso de `SameIndividual` |
| [F14 · RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) | Distinción entre grafo, dataset, literales e IRI |
| [F15 · RDF Data Cube Vocabulary](https://www.w3.org/TR/vocab-data-cube/) | Estructura de cubos, dimensiones, medidas y atributos |
| [F16 · Data Quality Vocabulary](https://www.w3.org/TR/vocab-dqv/) | Nota de trabajo para documentar aptitud y mediciones de calidad |
| [F17 · R2RML](https://www.w3.org/TR/r2rml/) | Mapeos reutilizables de modelos relacionales a RDF |
| [F18 · FAIR Guiding Principles](https://pmc.ncbi.nlm.nih.gov/articles/PMC4792175/) | Identificadores, metadatos, interoperabilidad y condiciones de reutilización |
| [F19 · RFC 9110, HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110) | Estado 503 y significado de `Retry-After` según el protocolo |

## Geometría, motores y formatos

| Página adicional | Qué aporta |
| --- | --- |
| [F20 · PROJ FAQ](https://proj.org/en/stable/faq.html) | Orden de ejes y definiciones CRS en un motor de transformación |
| [F21 · RFC 7946](https://datatracker.ietf.org/doc/rfc7946/) | Coordenadas de GeoJSON, bbox y convenciones de intercambio |
| [F22 · PostGIS ST_DWithin](https://postgis.net/docs/ST_DWithin.html) | Umbrales, unidades y búsqueda espacial indexable |
| [F23 · PostGIS ST_Transform](https://postgis.net/docs/ST_Transform.html) | Transformación frente a asignación de SRID y efecto de su configuración |
| [F24 · PostGIS ST_Relate](https://postgis.net/docs/ST_Relate.html) | Modelar interacciones y límites con DE-9IM |
| [F25 · PostGIS ST_IsValid](https://postgis.net/docs/ST_IsValid.html) | Validez 2D y límites del chequeo por geometría |
| [F26 · GraphDB 11.1 GeoSPARQL](https://graphdb.ontotext.com/documentation/11.1/geosparql-support.html) | Activación, indexado, funciones documentadas y restricciones del producto |
| [F27 · Apache Jena GeoSPARQL](https://jena.apache.org/documentation/geosparql/) | Otra implementación para contrastar índice, configuración y funciones |
| [F28 · GeoSPARQL Compliance Benchmark](https://arxiv.org/abs/2102.06139) | Cómo transformar clases de conformidad en comprobaciones ejecutadas |
| [F29 · GDAL COG](https://gdal.org/en/stable/drivers/raster/cog.html) | Construcción, pirámides, compresión y validación de COG |
| [F30 · OGC STAC Community Standard](https://docs.ogc.org/cs/25-004/25-004.html) | Ítems, catálogos, colecciones, activos y enlaces de descubrimiento |
| [F31 · OGC WMS](https://www.ogc.org/standards/wms/) | Servicio web de imágenes de mapas georreferenciadas |
| [F32 · OGC WFS](https://www.ogc.org/standards/wfs/) | Interfaz para descubrir y recuperar entidades y propiedades vectoriales |
| [F33 · Geocomputation with R](https://r.geocompx.org/) | Métodos reproducibles, CRS, operaciones espaciales y análisis de transporte |
| [F34 · Ramsey, predicados y superposiciones en PostGIS](https://www.crunchydata.com/blog/postgis-performance-intersection-predicates-and-overlays) | Separar selección por predicado de construcción geométrica costosa |
| [F35 · GDAL, referencias de coordenadas y transformaciones](https://gdal.org/en/stable/tutorials/osr_api_tut.html) | Mapear orden de ejes entre intercambio y biblioteca y comprobar transformaciones |

## Cono Sur

| Página adicional | Qué aporta |
| --- | --- |
| [F36 · Catálogo de Objetos Geográficos IDERA](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf) | Descripción, versiones y clasificación de objetos para comparar semántica local |
| [F37 · IGN Argentina, Capas SIG](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | Distribuciones y temas de cartografía nacional |
| [F38 · IGN Argentina, POSGAR 07](https://www.ign.gob.ar/NuestrasActividades/Geodesia/Posgar07?page=0%2C0%2C1) | Realización, época y relación con SIRGAS |
| [F39 · Georef, referencia completa de API](https://www.argentina.gob.ar/georef/referencia-completa-de-la-api) | Contrato OpenAPI para IDs, colecciones, parámetros y formatos |
| [F40 · Georef, condiciones de uso](https://www.argentina.gob.ar/georef/condiciones-de-uso-y-licencia) | Uso de fuentes, atribución y condiciones aplicables |
| [F41 · IDECOR, Mapas para descargar](https://www.idecor.gob.ar/mapas-para-descargar/) | Descubrimiento de distribuciones y cartografía provincial |
| [F42 · INDEC, bases de datos y cobertura](https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos-3) | Ediciones, universo y cobertura geográfica, en particular de la EPH |
| [F43 · IDE Chile](https://www.ide.cl/) | Punto de entrada para información geoespacial y catálogos chilenos |
| [F44 · INDE Brasil](https://inde.gov.br/) | Descubrimiento de metadatos y geoservicios brasileños |
| [F45 · IDE Uruguay, geoservicios](https://www.gub.uy/infraestructura-datos-espaciales/geoservicios-ide-uruguay) | Acceso a servicios con características publicadas por la IDE |
| [F46 · SIRGAS, definición](https://www.sirgas.org/en/sirgas-definition/) | Marco regional, realizaciones y referencia para integrar espacialmente |
| [F47 · IBGE, cambio de sistema geodésico](https://www.ibge.gov.br/en/geosciences/geodetic-positioning/sirgas-en/19191-geodetic-reference-system-change-project.html) | Transición brasileña y necesidad de interpretar las capas según edición |
| [F48 · Geoportal del INE Paraguay](https://geonode.ine.gov.py/) | Punto institucional para buscar cartografía estadística paraguaya |
| [F49 · Geoportal del Ministerio de Hidrocarburos y Energías de Bolivia](https://geoportal.mhe.gob.bo/) | Ejemplo de catálogo temático. Verificar productor y alcance de cada capa |
| [F50 · CEPALGEO, ficha regional para Brasil](https://geo.cepal.org/cepalgeo/national_sdi/?country=BRA&lang=es) | Contraste institucional para localizar infraestructuras nacionales |

## Investigación aplicada

| Página adicional | Qué aporta |
| --- | --- |
| [F51 · Groß, tesis Spatial GraphRAG](https://utheses.univie.ac.at/detail/76126) | Fuente primaria de métricas, diseño y comparaciones de recuperación espacial |
| [F52 · Groß, código de evaluación en Zenodo](https://zenodo.org/records/15484449) | Versión recuperable del artefacto experimental asociado |
| [F53 · Edge et al., From Local to Global](https://arxiv.org/abs/2404.16130) | GraphRAG para síntesis de corpus con comunidades y evaluaciones globales |
| [F54 · Documentación de Microsoft GraphRAG](https://microsoft.github.io/graphrag/) | Modalidades de recuperación y arquitectura de indexado de ese proyecto |
| [F55 · GeoQuestions1089](https://github.com/AI-team-UoA/GeoQuestions1089) | Preguntas geoespaciales y artefactos para evaluar por familia de tarea |
| [F56 · Hogan et al., Knowledge Graphs](https://arxiv.org/abs/2003.02320) | Contexto, identidad, esquema, enriquecimiento y calidad |
| [F57 · Shimizu et al., Modular Ontology Modeling](https://corescholar.libraries.wright.edu/cse/744/) | Patrones y evolución modular a partir de requisitos de dominio |
| [F58 · Varanka et al., patrones topográficos, USGS](https://www.usgs.gov/publications/ontology-patterns-complex-topographic-feature-types) | Modelar partes y relaciones de objetos topográficos complejos |
| [F59 · Shimizu et al., The KnowWhereGraph Ontology](https://arxiv.org/abs/2410.13948) | Diseño modular y uso de vocabularios para fuentes heterogéneas |
| [F60 · Microsoft Research, selección dinámica de comunidades](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/) | Método publicado por los autores para ajustar costo y recuperación en búsqueda global |
| [F61 · Labra Gayo et al., Validating RDF Data](https://book.validatingrdf.com/) | Guía de diseño de contratos de validación RDF con ejemplos y alcances |

## Decisiones relacionadas

- [¿Quién puede respaldar este atributo?](../../biblioteca/territorio/fuentes/seleccion/autoridad.md)

---

[Mapa](../../MAPA.md) · doc.cfffd887609a50
