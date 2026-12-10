# Tecnologías

[Inventario de tecnologías y metodologías para observatorios](../../../../investigacion-observatorios/inventario-tecnologias-y-metodologias.md)


### Lenguajes de programación, consulta, marcado y configuración

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Bash | Shell y lenguaje de scripts | Shell y lenguaje de scripts de los procedimientos documentados. | F75, F88, F90 |
| C | Lenguaje de programación | Lenguaje del motor de parseo de CSV identificado en la comparación de ingestión con pandas. | D22 |
| CSS | Lenguaje de estilos | Lenguaje de estilos que define el aspecto de documentos web y vistas SVG. | D48 |
| CTE recursivas de SQL | Lenguaje de consulta | Recorrer dependencias y relaciones tipadas en un modelo relacional. | D02, D03, F185 |
| Expresiones regulares | Lenguaje de expresiones | Patrones textuales para selección, normalización y validación de nombres o registros. | D47 |
| GNU Octave | Lenguaje y entorno de programación | Entorno y lenguaje de computación numérica. | F88, F89 |
| GraphQL | Lenguaje de consulta | Definir selecciones de campos y operaciones de extracción masiva en APIs que lo soporten. | D05, F148 |
| HTML | Lenguaje de marcado | Marcado de páginas web y soporte de publicación de tablas, mapas y resultados. | D24, D26, D33 |
| JavaScript | Lenguaje de programación | Lenguaje que ejecuta interacción, gráficos y mapas en la web. | D15, D16, D24, D29 |
| Julia | Lenguaje de programación | Lenguaje y entorno de cómputo numérico para simulación, optimización y métodos científicos. | D07, D17, D28 |
| LaTeX | Lenguaje de marcado | Lenguaje tipográfico citado por las rutas de póster científico. | F75, F88 |
| Markdown | Lenguaje de marcado | Marcado ligero para documentación, extracción textual y fuentes de publicación. | D14, D28 |
| MATLAB | Lenguaje y entorno de programación | Entorno de análisis, modelado y cálculo numérico. | F88, F89 |
| Mermaid | Lenguaje de marcado | Lenguaje declarativo para diagramas a partir de texto. | F75, F88 |
| Overpass QL | Lenguaje de consulta | Consultar subconjuntos de OpenStreetMap para contrastar o inventariar datos públicos. | D01 |
| PowerShell | Shell | Shell y lenguaje de automatización para ejecutar y comprobar operaciones en Windows. | D25 |
| Python | Lenguaje de programación | Lenguaje y entorno para operaciones de datos, análisis, modelado y automatización. | D07, D22, D32 |
| R | Lenguaje de programación | Lenguaje y entorno de cómputo estadístico, análisis espacial y visualización científica. | D07, D17, D28 |
| Selectores CSS | Lenguaje de consulta | Sintaxis para localizar nodos de HTML por estructura, atributos y relaciones. | D24, D28, F60 |
| Shell POSIX (sh) | Shell | Sintaxis de intérprete de comandos usada en ejemplos de ejecución del Core. | D28 |
| SoQL | Lenguaje de consulta | Seleccionar y filtrar registros tabulares dentro del contrato de consulta de Socrata. | D04 |
| SPARQL 1.1 | Lenguaje de consulta | Consultar patrones, relaciones y grafos nombrados de datasets RDF. | D02, D03, F214 |
| SQL | Lenguaje de consulta | Consultar y unir tablas de evidencia, aplicar cortes, validar cardinalidad y reconstruir resultados. | D03, D07, D22, D28, D32 |
| SVG | Lenguaje de marcado | Marcado vectorial para dibujar gráficos y mapas escalables. | D48 |
| Temporal SQL | Lenguaje de consulta | Consultar datos según vigencia y tiempo de registro para reconstruir el conocimiento de un corte. | D03, D15, D37, F117 |
| TOML | Lenguaje de configuración | Sintaxis de configuración que estructura los archivos de proyecto y manifiesto de Julia. | D07, D17 |
| XPath | Lenguaje de consulta | Lenguaje para seleccionar nodos y atributos en documentos estructurados. | D24, F60 |
| YAML | Lenguaje de serialización y configuración | Sintaxis de metadatos del encabezado de las dos skills del observatorio. | D49, D50 |

### Formatos, protocolos, normas y contratos

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| ALTO XML | Procedencia y preservación | Representar maquetación, regiones y texto de OCR con sus posiciones. | D03, D24, F179 |
| Apache Arrow | Formatos y contratos de intercambio | Intercambiar tablas entre lenguajes preservando tipos, faltantes y metadatos de columnas. | D07, D17, F07 |
| Apache Arrow IPC | Formato de intercambio | Representación de archivo o flujo de Arrow para intercambiar lotes de tablas entre runtimes. | D07, D17, F07 |
| Apache Parquet | Formatos y contratos de intercambio | Materializar cortes columnares con tipos explícitos y verificar lectura posterior. | D04, D07, D17, D22, D28, F131 |
| Atom Syndication Format (RFC 4287) | Protocolos y representación versionada | Consumir entradas con identificador, fechas y enlaces que permiten control de cobertura. | D24, F189 |
| BagIt (RFC 8493) | Procedencia y preservación | Empaquetar archivos y manifiestos para comprobar completitud e integridad en un traspaso. | D03, D21, F196 |
| Base de husos horarios de IANA | Codificación y referencia | Catálogo de zonas y reglas temporales que permite recuperar el contexto civil de los instantes. | D17 |
| Bitmap de validez de Arrow | Formatos y contratos de intercambio | Distinguir valores faltantes de valores válidos en el intercambio de columnas. | D17 |
| CISA BOD 20-01 | Gobernanza y acceso | Registrar la referencia de política de divulgación para delimitar actividades autorizadas en su jurisdicción. | D01 |
| Computer Fraud and Abuse Act (CFAA) | Gobernanza y acceso | Contextualizar las referencias estadounidenses de autorización y alcance de acceso documentado. | D01 |
| CSV | Formatos y contratos de intercambio | Intercambiar observaciones tabulares con esquema, tipos, fechas y claves declarados aparte. | D22, D28, D32, D33 |
| DA/T 80—2019 | Normas archivísticas y de calidad | Consultar lineamientos archivísticos chinos sobre preservación de páginas web citados en la bitácora. | D11 |
| decimal (Python) | Biblioteca estándar | Módulo de aritmética decimal para importar y controlar valores numéricos. | D45 |
| Declaración de calidad estadística de SCB | Normas archivísticas y de calidad | Registrar marco, diseño, limitaciones y no respuesta de un producto estadístico. | D10 |
| DICOM | Formato de intercambio | Estándar de archivos e intercambio de imagen médica. | F75, F88, F119 |
| Directiva (UE) 2019/1024 | Gobernanza y acceso | Identificar reglas de apertura y reutilización del sector público dentro del ámbito aplicable. | D01 |
| Directrices de archivo web de Nationaal Archief | Normas archivísticas y de calidad | Documentar selección y conservación en el marco institucional evaluado. | D10 |
| DOCX | Formato de intercambio | Formato de documentos de procesamiento y publicación. | F75, F88, F119 |
| DOI (Digital Object Identifier) | Estándares de identidad y datos | Referenciar persistentemente recursos y revisiones identificables de publicaciones científicas. | D10, D11, D15, F157 |
| DOJ Vulnerability Disclosure Policy | Gobernanza y acceso | Consultar un caso de autorización formal delimitada por activos, actividades y canal de contacto. | D01 |
| EPSG:4326 | Estándar geoespacial | Identificador de referencia WGS 84 cuya convención de ejes se verifica en cruces espaciales. | D17 |
| Especificaciones de interoperabilidad del EKT | Normas archivísticas y de calidad | Describir requisitos de digitalización e indexación de texto derivado en repositorios griegos. | D12 |
| fractions (Python) | Biblioteca estándar | Módulo de números racionales para cálculos exactos sobre casos de referencia. | D41, D44 |
| GB/T 43539-2023 | Normas archivísticas y de calidad | Referenciar requisitos chinos para el archivo de páginas web y sus componentes según alcance y responsabilidades. | D11, F202 |
| GeoJSON | Formato de intercambio | Formato de datos geográficos para geometrías y atributos de eventos. | D25, D26, D42 |
| GeoParquet | Formatos y contratos de intercambio | Intercambiar geometría y metadatos espaciales con versión, sistema de referencia y convenciones declaradas. | D07, D17, F71 |
| graphlib (Python) | Biblioteca estándar | Módulo para ordenar dependencias de manera topológica en el Core. | D45, D47 |
| Guía ética de documentación en crisis de la Biblioteca Nacional de Israel | Gobernanza y acceso | Registrar responsabilidades y tratamientos diferenciados por tipo de material sensible. | D01, D12 |
| hOCR | OCR y extracción documental | Representación de texto y geometría de OCR mediante un perfil HTML. | D24, F113 |
| HTTP 429 (RFC 6585) | Protocolos y representación versionada | Registrar que se alcanzó el límite de solicitudes del origen y medir su efecto en la cobertura. | D05, D21, D24 |
| HTTP Caching (RFC 9111) | Protocolos y representación versionada | Conservar clave de representación, variantes y estado de validación al recuperar una caché. | D24, F200 |
| HTTP GET condicional y respuesta 304 | Protocolos y representación versionada | Registrar revisita de una representación sin volver a descargar el cuerpo cuando el servidor la valida. | D05, D15, D21, D24, F199 |
| HTTP Semantics (RFC 9110) | Protocolos y representación versionada | Preservar semántica de la solicitud, respuesta, validadores y condiciones del origen. | D05, D21, D24, D33 |
| IIIF Presentation API 3.0 | Procedencia y preservación | Describir páginas, imágenes y anotaciones con manifiestos y canvases estables. | D03, D24, F101 |
| InterPARES | Normas archivísticas y de calidad | Comparar métodos de captura y preservación apropiados al tipo de sitio. | D10 |
| ISO 639-2 | APIs y conectores | Codificación de lengua para identificar el idioma de textos y derivados de corpus. | D13 |
| JSON | Formato de intercambio | Formato textual de objetos y arreglos para registros, esquemas, catálogos y resultados. | D03, D05, D22, D24, D32, D33 |
| JSON Lines (JSONL) | Formato de intercambio | Representación de registros JSON delimitados por línea. | F75, F88, F119 |
| JSON Schema 2020-12 | Catálogos y semántica | Validar estructura y tipos de fichas, recibos, cambios de esquema y resultados. | D03, D17, D21, D24, F109 |
| JSON-LD 1.1 | Procedencia y preservación | Intercambiar datos enlazados y metadatos semánticos embebidos en páginas. | D03, D24, F207 |
| Ley argentina 25.326 de Protección de los Datos Personales | Gobernanza y acceso | Verificar finalidad y condiciones de tratamiento o difusión de datos personales. | D01 |
| Ley argentina 27.275 de Acceso a la Información Pública | Gobernanza y acceso | Contextualizar solicitudes de información, sujetos obligados, ámbito y excepciones aplicables. | D01 |
| LGA (Longitudinal Graph Analysis) | Procedencia y preservación | Representar los enlaces extraídos de archivos web en cortes sucesivos. | D03, D13 |
| Manual de calidad del Sistan (Istat) | Normas archivísticas y de calidad | Documentar calidad de marco, datos y productos estadísticos mediante dimensiones y fuentes de error. | D10, D19 |
| Memento (RFC 7089) | Procedencia y preservación | Resolver representaciones históricas y listas TimeMap para una URL. | D03, D10, D19, D24, F194 |
| NFS (Network File System) | Almacenamiento, consulta y distribución | Exposición de directorios remotos que requieren inventario o reconciliación para observar cambios desde otro host. | D21 |
| OGC:CRS84 | Estándar geoespacial | Referencia WGS 84 expresada en orden longitud–latitud en el perfil GeoParquet 1.1. | D17 |
| Open Database License (ODbL) | Gobernanza y acceso | Registrar atribución y condiciones de reutilización de la base de OpenStreetMap. | D01 |
| OpenLineage | Procedencia y preservación | Registrar ejecuciones, trabajos, datasets y linaje de columnas para delimitar impacto. | D03, D04, D14, D21, D28, D31, F126 |
| PDF | Formato de intercambio | Formato de documentos que puede contener texto nativo, imágenes escaneadas y tablas. | D11, D21, D24 |
| PPTX | Formato de intercambio | Formato de presentaciones y pósteres. | F75, F88, F119 |
| Project.toml y Manifest.toml | Configuración y esquema | Archivos de Pkg que fijan requisitos declarados y la resolución efectiva del entorno Julia. | D07, D17 |
| PROJJSON | Formato de intercambio | Representación JSON que permite declarar e interpretar un sistema de coordenadas en GeoParquet. | D17, F72 |
| Quarto freeze | Configuración y esquema | Opción de control del recálculo en renders globales cuyo efecto se prueba frente a cambios de insumos. | D17 |
| Quarto Markdown (.qmd) | Formato de intercambio | Documento fuente de Quarto que combina marcado, metadatos y bloques ejecutables. | D17, D28 |
| RD 52.04.614-2000 | Normas archivísticas y de calidad | Referenciar el tratamiento histórico ruso de observaciones meteorológicas y agregaciones con faltantes. | D12 |
| Relaciones de versión DataCite | Estándares de identidad y datos | Expresar enlaces entre revisiones sucesivas y entre una edición y su recurso general. | D15 |
| renv.lock | Configuración y esquema | Archivo de bloqueo que registra las versiones y fuentes de las dependencias de un proyecto R. | D17 |
| REST | APIs y conectores | Adquisición de representaciones y recursos a través de interfaces HTTP documentadas. | D05 |
| Retry-After | Protocolos y representación versionada | Usar el plazo comunicado por el origen antes de reintentar una solicitud. | D05, D21, D24 |
| RFC 3986 (URI Generic Syntax) | Estándares de identidad y datos | Resolver y normalizar URI con reglas que preserven diferencias semánticas de componentes. | D15, D24, F188 |
| RFC 5005 (Feed Paging and Archiving) | Protocolos y representación versionada | Considerar archivos y paginación de feeds para recuperar historia dentro del alcance publicado. | D24, F190 |
| RFC 6596 (Canonical Link Relation) | Estándares de identidad y datos | Registrar el localizador canónico declarado por el editor y su alcance. | D15, D24, F192 |
| RFC 6721 (Atom Tombstones) | Protocolos y representación versionada | Leer bajas explícitas desde feeds que publican marcadores de eliminación. | D24, F193 |
| RFC 8785 (JSON Canonicalization Scheme) | Estándares de identidad y datos | Serializar JSON de manera determinista antes de calcular huellas comparables. | D15, D21, D24, F197 |
| RFC 9309 (Robots Exclusion Protocol) | Gobernanza y acceso | Respetar reglas de acceso automatizado publicadas para un rastreador. | D01, D24, F201 |
| RO-Crate | Procedencia y preservación | Empaquetar objetos de investigación y metadatos contextualizados para transferencia reproducible. | D03, D34 |
| Server-Sent Events (SSE) | APIs y conectores | Consumo de flujos unidireccionales con identidad de evento y reconexión cuando el servicio lo admite. | D05, F98 |
| SHA-256 (FIPS 180-4) | Estándares de identidad y datos | Calcular huellas reproducibles para objetos, paquetes, corpus y anclas. | D15, D21, D24, D26, D33, D34, F21 |
| Sitemaps XML | Protocolos y representación versionada | Inventariar candidatos publicados y registrar el lastmod declarado por el productor. | D21, D24, F203 |
| sqlite3 (Python) | Biblioteca estándar | Interfaz de Python a SQLite para persistir registros en el laboratorio. | D45 |
| statistics (Python) | Biblioteca estándar | Módulo para cálculos estadísticos básicos en scripts analíticos. | D43 |
| TIFF | Formato de intercambio | Formato de imágenes citado para datos científicos. | F75, F88, F119 |
| Tipos lógicos de Parquet | Formatos y contratos de intercambio | Preservar semántica de fechas, tiempos y otros valores al intercambiar cortes de datos. | D17 |
| TSV | Formato de intercambio | Representación tabular delimitada por tabuladores, mencionada como salida de OCR. | D24 |
| Unicode | Codificación y referencia | Sistema de caracteres de referencia para corpus multilingües y normalización de textos. | D11, D19, D47 |
| Unicode NFC | Estándares de identidad y datos | Componer secuencias Unicode canónicamente equivalentes para comparación reproducible. | D15 |
| Unicode NFKC | Estándares de identidad y datos | Aplicar equivalencias de compatibilidad bajo un perfil de campo que conserve el original. | D15 |
| Unicode Standard Annex #15 (UAX #15) | Estándares de identidad y datos | Aplicar formas de normalización Unicode con perfiles explícitos por campo y escritura. | D15, F206 |
| UTC | Codificación y referencia | Referencia temporal común para comparar instantes de varias procedencias. | D17, D22, D25 |
| UTF-8 | Codificación y referencia | Codificación de texto que forma parte del contrato de intercambio cuando se conservan grafías. | D17 |
| Validadores HTTP (ETag y Last-Modified) | Protocolos y representación versionada | Verificar cambios de una representación seleccionada y dejar evidencia del criterio de comparación. | D04, D21, D24 |
| W3C PROV | Procedencia y preservación | Modelar entidades, actividades, agentes y trayectorias de derivación y atribución. | D02, D03, D15, D21, D31, D34, D37, F209 |
| W3C PROV Constraints | Procedencia y preservación | Validar restricciones de coherencia lógica de un registro de procedencia. | D03, D34 |
| W3C PROV-DM | Procedencia y preservación | Representar uso, producción, derivación y revisión con el modelo conceptual de procedencia. | D03, D37 |
| WACZ (Web Archive Collection Zipped) | Procedencia y preservación | Empaquetar recursos, índices y metadatos de un archivo web para intercambio y reproducción. | D03, D04, D24, F151 |
| WANE (Web Archive Named Entities) | Procedencia y preservación | Conservar entidades reconocidas en capturas como derivados vinculados al archivo. | D03, D13 |
| WARC 1.1 (ISO 28500) | Procedencia y preservación | Preservar solicitudes, respuestas, fecha, URI, digests y relaciones entre capturas web. | D03, D10, D12, D13, D15, D21, D24, F102 |
| WARC Revisit | Procedencia y preservación | Registrar una nueva observación que reutiliza el payload archivado o la representación validada. | D03, D15, D24 |
| WAT (Web Archive Transformation) | Procedencia y preservación | Extraer y almacenar metadatos y enlaces de capturas web. | D03, D13 |
| WCAG 2.2 | Estándar de visualización | Guía de accesibilidad web usada para revisar contraste no textual e interacción. | D16 |
| Web Linking (RFC 8288) | Protocolos y representación versionada | Interpretar relaciones tipadas y enlaces de paginación y evidencia. | D05, D24, F195 |
| Webhooks | APIs y conectores | Recepción de notificaciones del productor que disparan una lectura o aplicación idempotente. | D05, D21, D33 |
| Workflow Run RO-Crate | Procedencia y preservación | Empaquetar procedencia de ejecuciones, parámetros, entradas, salidas y entornos. | D03, D34 |
| XML | Lenguaje de marcado | Marcado estructurado para intercambiar documentos y describir recursos web. | D05, D24 |

### Captura, archivo, pipelines, almacenamiento y operación

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| ABBYY FineReader | Protocolos y representación versionada | Comparar versiones de OCR sobre el mismo soporte y localizar confusiones recurrentes. | D13, F141 |
| Amazon S3 Event Notifications | Incrementalidad y monitoreo | Disparo de lecturas por eventos de objetos con control de entregas duplicadas o desordenadas. | D21, F38 |
| Apache Flink | Almacenamiento, consulta y distribución | Procesamiento de flujos con estado, tiempo de evento, checkpoints y recuperación. | F70 |
| Apache Heritrix | Protocolos y representación versionada | Construir capturas web archivísticas dentro del marco autorizado y conservando WARC. | D10, D12, D13, F83 |
| Apache Iceberg | Software de calidad y temporalidad | Promover snapshots interoperables, reconstruir cortes y administrar retención de datos analíticos. | D04, D14, D15, D28, F100 |
| Apache Jena | Grafos y evidencia relacional | Consultar, validar y procesar datasets RDF como candidato de interoperabilidad. | D03, D40, F106 |
| Apache Kafka | Almacenamiento, consulta y distribución | Registro distribuido de eventos y consumo por posiciones dentro de particiones. | F112 |
| Apache Spark | Software de identidad | Distribuir comparaciones y agrupación de grandes poblaciones de registros. | D06, D15, F149 |
| Apache Spark SQL | Almacenamiento, consulta y distribución | Consulta y transformación declarativa de tablas en un motor distribuido. | D15, F150 |
| Apache Tika | Protocolos y representación versionada | Evaluar extracción de texto y metadatos de documentos heterogéneos. | D04, F159 |
| ArchiveBox | Protocolos y representación versionada | Conservar representaciones históricas de fuentes seleccionadas para revisar cambios. | D03, D21, D33, F36 |
| Arquivo.pt | Protocolos y representación versionada | Consultar evidencia preservada y métodos institucionales de recolección y recuperación web. | D10, F06 |
| BigQuery | Almacenamiento, consulta y distribución | Consulta administrada de tablas y datos públicos como la distribución de GH Archive. | D01, F15 |
| Browsertrix Crawler | Protocolos y representación versionada | Capturar y reproducir evidencia web con controles de calidad del replay. | D04, D14, D24, F19 |
| Camelot | OCR y extracción documental | Extracción de tablas en PDF con capa textual y estructura tabular. | F14 |
| CDXJ | Archivo web y preservación | Indexación de capturas web por URL, fecha y localización en un archivo. | D24 |
| ChangeDetection.io | Protocolos y representación versionada | Detectar diferencias de una representación y disparar una revisión o captura. | D03, D04, D21, D33, F80 |
| Cheerio | Adquisición y scraping | Consulta y extracción de un DOM producido a partir de HTML estático. | D04 |
| CKAN Action API | APIs y conectores | Inventario de datasets y recursos con acciones de catálogo como package_search. | D24, F40 |
| Climatol | Software de calidad y temporalidad | Detectar discontinuidades y valores sospechosos en series climatológicas. | D12 |
| Common Crawl Index Server | Protocolos y representación versionada | Encontrar capturas candidatas y sus referencias dentro de las colecciones del archivo. | D24, F103 |
| Conector PostgreSQL de Debezium | APIs y conectores | Lectura de cambios de PostgreSQL desde el log con snapshots iniciales o incrementales. | D05, D21, F27 |
| Crawlee | Adquisición y scraping | Rastreo con cola de peticiones, extracción HTML y ejecución en navegador. | D04, D14, F18 |
| Crossref REST API | APIs y conectores | Consulta incremental de metadatos por fecha de índice y paginación por cursor. | D05, F171 |
| Cytoscape.js | Grafos y evidencia relacional | Inspeccionar nodos, aristas y evidencias enlazadas mediante visualización interactiva. | D04, D14, D16, D28, D40 |
| Dagster | Software de calidad y temporalidad | Orquestar activos, registrar ejecuciones y comprobar estado mediante sensores y controles. | D02, D03, D14, D21, D28, F41 |
| Dagster Asset Checks | Orquestación y reproducibilidad | Validación de condiciones observables sobre activos y sus materializaciones. | D21, F24 |
| Dagster Backfills | Orquestación y reproducibilidad | Ejecución histórica por particiones con alcance y dependencia explícitos. | D02, D03, D21, D31, F23 |
| Dagster Sensors | Orquestación y reproducibilidad | Evaluación periódica de condiciones de origen con cursor y deduplicación de solicitudes de ejecución. | D21, F22 |
| DataCite Metadata Schema | Operación, datos y trazabilidad | Identificación y vínculo de revisiones sucesivas y de recursos versionados mediante relaciones declaradas. | D15, F157 |
| datasketch | Software de identidad | Construir firmas MinHash e índices aproximados para generar candidatos de texto. | D15, F68 |
| DBSP | Temporalidad y reconciliación | Formular mantenimiento incremental de consultas y propagación de deltas en dependencias complejas. | D04, D21, D37, F11 |
| dbt Core | Software de calidad y temporalidad | Aplicar modelos declarados, controles de esquema y transformaciones incrementales. | D04, D21, D28 |
| dbt Snapshots | Software de calidad y temporalidad | Historizar cambios observados en filas mutables con claves y vigencias conservadas. | D03, D21, F49 |
| Debezium | Software de calidad y temporalidad | Consumir y reproducir cambios de bases autorizadas con offsets, snapshots y operaciones tipadas. | D04, D05, D14, D21, D31, F26 |
| Dedupe | Software de identidad | Entrenar resolución de entidades con pares problemáticos adjudicados por el equipo. | D15, F42 |
| DeLORo | Protocolos y representación versionada | Organizar impresos históricos rumanos en cirílico con metadatos y un corpus anotado. | D13 |
| Dependabot | Software de calidad y temporalidad | Detectar cambios en dependencias para iniciar una reevaluación versionada. | D04, F50 |
| DH-lab Nettavis-korpus API | APIs y conectores | Acceso a derivados textuales de noticias archivadas y metadatos de procedencia de sus capturas. | D13, F182 |
| dlt | Software de calidad y temporalidad | Mantener cursores, ventanas solapadas y estado de cargas de datos. | D04, D05, D14, D21, D33, F33 |
| dltHub AI Harness | Orquestación y reproducibilidad | Plantillas y artefactos de implementación para lectores REST, filesystem y cargas incrementales. | D14 |
| Docker | Ejecución reproducible | Entorno de contenedores para aprovisionar versiones y dependencias nativas con renv. | D17 |
| Docling | Protocolos y representación versionada | Extraer estructura y OCR como derivados versionados con una prueba por campo y página. | D04, D14, F35 |
| DuckDB | Software de calidad y temporalidad | Preparar cortes locales, reconciliar registros y materializar datos analíticos auditables. | D04, D07, D14, D17, D22, D28, D32, D46, F65 |
| EasyOCR | OCR y extracción documental | Reconocimiento de texto multilingüe en imágenes mediante modelos preentrenados. | F84 |
| Elasticsearch | Almacenamiento, consulta y distribución | Almacenamiento y búsqueda paginada con orden y vista coherentes. | D24, F174 |
| Elasticsearch Point in Time y search_after | Protocolos y representación versionada | Paginación profunda con un corte fijo y orden estable de resultados. | D24, F174 |
| ER-Evaluation | Software de identidad | Calcular métricas de resolución y estimadores sobre muestras representativas. | D15, F107 |
| Eurostat API | APIs y conectores | Consulta de series y exportaciones asíncronas de datos estadísticos del productor. | D05, F67 |
| Evidently | Software de calidad y temporalidad | Comparar perfiles de distribución para detectar cambios por campo o población. | D03, D21, F44 |
| Fechas ISO | Temporalidad y reconciliación | Registrar fechas comparables de observación y revisión en expedientes de evidencia. | D37, D38 |
| Feldera | Software de calidad y temporalidad | Evaluar procesamiento incremental de vistas y deltas, con control de datos tardíos. | D04, D14, F81 |
| Filesystem Source de dlt | APIs y conectores | Lectura de archivos en sistemas locales y remotos con filtros y estado incremental. | D04, D14, F31 |
| FileSystemWatcher | Incrementalidad y monitoreo | Eventos del sistema de archivos mediante la API de .NET. | D21, F114 |
| FiNER | OCR y extracción documental | Reconocimiento de entidades en finés aplicado a un corpus histórico para recuperar documentos por fecha. | D13, F160 |
| Firecrawl | Adquisición y scraping | Captura, rastreo y análisis de páginas, con contratos de extracción y comparación de cambios. | D04, D14, D21, D24, F45 |
| Firecrawl Change Tracking | Protocolos y representación versionada | Generar señales de diferencias en contenido normalizado o campos extraídos para cotejo posterior. | D04, D14, D21, D24, F46 |
| Firecrawl Monitor | Incrementalidad y monitoreo | Observación programada de objetivos web con avisos de cambio según configuración. | D21, F47 |
| GH Archive | APIs y conectores | Adquisición de eventos públicos de GitHub en archivos por hora y distribución tabular. | D01, F176 |
| Git | Software de calidad y temporalidad | Versionar código, esquemas y artefactos y rastrear cambios de revisión mediante git diff. | D07, D21 |
| Git diff | Incrementalidad y monitoreo | Comparación de revisiones versionadas para ubicar cambios en archivos de una fuente. | D21, F73 |
| GitHub REST API | APIs y conectores | Consulta de recursos, paginación y verificación de límites del servicio de GitHub. | D05, D21, F51 |
| Hrvatski arhiv weba (HAW) | Archivo web y preservación | Archivo web croata con cosechas selectivas, generales por dominio y temáticas. | D12 |
| HTML Living Standard | Adquisición y scraping | Interpretación del HTML, construcción del árbol y procesamiento de elementos web. | D24, F97 |
| IBM Db2 | Almacenamiento, consulta y distribución | Almacenamiento y consulta temporal por vigencia y tiempo de registro. | D15, F135 |
| IBM Db2 Temporal | Software de calidad y temporalidad | Modelar historia efectiva y de transacción mediante tablas temporales. | D15 |
| img2table | OCR y extracción documental | Detección y extracción de tablas de PDF e imágenes con apoyo de OCR. | F93 |
| inotify | Incrementalidad y monitoreo | Eventos del sistema de archivos Linux con señales de pérdida de cola y límites de cobertura remota. | D04, D21, F116 |
| INQC | Software de calidad y temporalidad | Controlar consistencia y detectar errores en series meteorológicas rescatadas. | D12 |
| Inspect AI | Software de calidad y temporalidad | Organizar tareas, corpus y evaluaciones reproducibles de agentes y rutas de navegación. | D03, D30, F104 |
| Internet Archive Wayback Machine | Protocolos y representación versionada | Recuperar copias históricas como evidencia con alcance y fecha documentados. | D10, D13, F04 |
| Julia Pkg | Ejecución reproducible | Gestor de paquetes y proyectos que restaura un ambiente Julia desde un manifiesto. | D07, D17, F132 |
| JuliaGraphs | Grafos y evidencia relacional | Representar y analizar grafos y redes en Julia. | D07, D40 |
| Kafka Connect | Almacenamiento, consulta y distribución | Ejecución de conectores para importar y exportar flujos de eventos. | F111 |
| Kedro | Software de calidad y temporalidad | Organizar pipelines y dependencias de datasets como candidato de trazabilidad. | D04, F52 |
| Kubernetes API resourceVersion | Software de calidad y temporalidad | Fijar una revisión y exigir consistencia de snapshot para listados paginados. | D37 |
| Kulturarw3 | Archivo web y preservación | Archivo web de la Biblioteca Nacional de Suecia mencionado como referente de cosecha nacional. | D10 |
| Materialize | Software de calidad y temporalidad | Mantener vistas SQL incrementales a partir de cambios de datos. | D21, F118 |
| metric-reconciliation | Operación, datos y trazabilidad | Procedimiento para localizar diferencias entre métricas mediante granos, claves y comparaciones con alcance documentado. | D14, F90 |
| Microdata de HTML | Adquisición y scraping | Extracción de propiedades estructuradas anotadas sobre elementos HTML. | D24 |
| Microsoft Graph Delta Query | Software de calidad y temporalidad | Recuperar cambios y eliminar duplicados respetando alcance y tokens de cierre. | D21, F115 |
| MLflow | Software de calidad y temporalidad | Registrar ejecuciones, artefactos y revisiones de modelos cuando se evalúa su trazabilidad. | D04, F120 |
| Nanopublicaciones | Calidad, faltantes y auditoría | Separar afirmación, procedencia y metadatos de publicación en una unidad citable y revisable. | D34 |
| NDL Web Archiving Project (WARP) | Protocolos y representación versionada | Consultar alcance y limitaciones de preservación de publicaciones web en una operación institucional. | D11, F163 |
| Netarkivet | Archivo web y preservación | Archivo web danés con recolección programada y campañas especiales o por acontecimientos. | D13 |
| NetworkX | Grafos y evidencia relacional | Explorar grafos en memoria, estructura y relaciones de procedencia. | D03, D06, D07, D40 |
| Nix | Ejecución reproducible | Plataforma de construcción y entornos utilizada como candidata en flujos multilenguaje. | D04, D07, D17 |
| OCR-RDI (Sotor) | Protocolos y representación versionada | Estudiar reconocimiento de manuscritos árabes bajo evaluación comparativa. | D12 |
| OCRmyPDF | Protocolos y representación versionada | Añadir una capa OCR a páginas escaneadas y preservar la distinción entre texto original y auxiliar. | D24, F122 |
| OGC API - Features | APIs y conectores | Consulta de colecciones y entidades geoespaciales por API. | D05, F123 |
| OpenAlex API y Snapshot | APIs y conectores | Consulta de metadatos científicos y descarga de cortes masivos. | D05, D07, F95 |
| OpenRefine | Software de identidad | Revisar variantes de texto y reconciliar valores con un servicio de autoridad manteniendo historial. | D01, D15, F127 |
| OpenTelemetry | Software de calidad y temporalidad | Organizar señales, trazas, métricas y eventos de operación para diagnosticar degradación. | D03, F128 |
| Overpass API | APIs y conectores | Consulta selectiva de entidades de OpenStreetMap. | D01, F168 |
| Pandera | Software de calidad y temporalidad | Validar de forma programática tipos, estructura y restricciones de datos tabulares. | D04, F130 |
| pdfplumber | Protocolos y representación versionada | Verificar extracción de tablas y cajas en páginas PDF con texto y geometría. | D24, F85 |
| Planet OSM | APIs y conectores | Descarga de cortes y archivos de replicación de OpenStreetMap. | D01, F133 |
| Playwright | Adquisición y scraping | Renderizado y lectura de páginas dinámicas con esperas verificables por estado de la interfaz. | D04, D24, F134 |
| PostgreSQL | Software de calidad y temporalidad | Consultar datos y relaciones, persistir decisiones transaccionales y validar intervalos e idempotencia. | D02, D03, D15, D21, D37, F183 |
| PostgreSQL Write-Ahead Logging (WAL) | Incrementalidad y monitoreo | Registro persistente que sirve a la recuperación y al consumo lógico de cambios. | D05, D21, F184 |
| Preferences.jl | Ejecución reproducible | Biblioteca de preferencias de Julia para ajustar dependencias del proyecto, incluida la ubicación de R para RCall. | D17, F87 |
| PyLaia | Protocolos y representación versionada | Reconocer líneas de texto con un modelo entrenado y evaluado en un corpus documentado. | D13, F96 |
| RDF 1.2 Concepts and Abstract Data Model | Almacenamiento, consulta y distribución | Definición de estructuras para representación e intercambio de grafos RDF. | D14, F211 |
| Refresh de vistas materializadas en PostgreSQL | Incrementalidad y monitoreo | Reconstrucción de una vista materializada a partir de su consulta definida. | D21, F187 |
| Renovate | Software de calidad y temporalidad | Observar revisiones de dependencias candidatas y conservar la señal que inicia una revisión. | D04, F55 |
| renv | Ejecución reproducible | Gestor de bibliotecas de proyecto y restauración de dependencias en R. | D07, D17, F144 |
| ReplayWeb.page | Archivo web y preservación | Reproducción de capturas web desde paquetes de archivo compatibles. | D24, F142 |
| ResPaDon | Protocolos y representación versionada | Investigar recursos web volátiles con listas históricas y contraste entre web viva y archivo. | D10, D19, F143 |
| REST API Source de dlt | APIs y conectores | Conector declarativo para recursos, paginación e incrementos de APIs REST. | D04, D14, F32 |
| Retry-After y HTTP 429 | Operación, datos y trazabilidad | Control de espera y reintentos ante límites o indisponibilidad informados por el productor. | D05, D21, D24, F191 |
| rixpress | Ejecución reproducible | Paquete R que coordina micropipelines multilenguaje y delega su entorno a Nix. | D04, D07, D14, F56 |
| Rscript | Ejecución reproducible | Ejecutor en línea de comandos para correr un script R como proceso aislado. | D17 |
| rsync | Incrementalidad y monitoreo | Transferencia incremental por bloques para archivos con base compartida. | D21, F145 |
| S3 | Almacenamiento de objetos | Almacenamiento de capturas y versiones como objetos y consulta de su procedencia mediante metadatos. | D21, F39 |
| Schema.org Dataset y DataDownload | Adquisición y scraping | Descubrimiento de conjuntos de datos y sus distribuciones por metadatos publicados. | D24, F146 |
| Scrapy | Adquisición y scraping | Rastreo HTTP y extracción HTML con spiders, colas y filtros de duplicados. | D04, D24, D28, D46, F57 |
| Scrapy AutoThrottle | Adquisición y scraping | Ajuste de la demora de rastreo por latencia dentro de los límites configurados. | D24, F58 |
| Scrapy JOBDIR | Adquisición y scraping | Persistencia de cola, filtro de duplicados y estado del spider para reanudar recorridos. | D04, D24, F59 |
| Semarchy xDM | Software de identidad | Configurar consolidación, jerarquías de fuente y gobernanza de registros maestros. | D15 |
| Senzing | Software de identidad | Inspeccionar atribuciones de agrupación y cambios de fusión o separación entre ejecuciones. | D15, F147 |
| Shopify GraphQL Admin API Bulk Operations | APIs y conectores | Exportaciones asíncronas para resultados extensos de consultas GraphQL. | D05, F148 |
| Spark Structured Streaming | Almacenamiento, consulta y distribución | Procesamiento incremental de flujos con consultas, estado y recuperación. | D06, D15, F149 |
| Splink | Software de identidad | Entrenar, puntuar y auditar modelos probabilísticos de enlace de registros. | D15, F121 |
| SQLite | Software de calidad y temporalidad | Persistir índices, claves y posiciones de avance con transacciones locales. | D02, D03, D21, D32, D51, F204 |
| SQLite UPSERT | Operación, datos y trazabilidad | Actualización o inserción por clave dentro de una transacción SQLite. | D21, F153 |
| Stripe Webhooks | APIs y conectores | Recepción y verificación de eventos entregados por Stripe con control de duplicados y reintentos. | D05, F62 |
| Suomalainen verkkoarkisto | Archivo web y preservación | Archivo web finlandés con cosechas generales, temáticas y continuas. | D13 |
| systemd.path | Incrementalidad y monitoreo | Activación de unidades systemd cuando cambia el estado de una ruta. | D21, F175 |
| targets | Ejecución reproducible | Paquete de R para declarar dependencias de un análisis y recomputar las tareas afectadas. | D04, D07, D17, F13 |
| Temporal | Orquestación y reproducibilidad | Orquestación durable de flujos con actividades, reintentos e historial de ejecución. | F63, F64 |
| Tesseract OCR | Protocolos y representación versionada | Reconocer texto con perfiles de idioma, orientación y calidad de imagen comprobables. | D21, D24, F158 |
| Trafilatura | Protocolos y representación versionada | Extraer contenido principal y cotejar el resultado con el HTML original. | D24, F01 |
| Transkribus | Protocolos y representación versionada | Segmentar y reconocer documentos históricos dentro de un flujo anotado. | D13, F205 |
| Trino | Almacenamiento, consulta y distribución | Motor SQL distribuido para consultar orígenes heterogéneos mediante catálogos y conectores. | F161, F162 |
| TrOCR | OCR y extracción documental | Reconocimiento de texto impreso o manuscrito por un modelo de imagen a secuencia. | D13, F99 |
| USGS ComCat / FDSN Event Web Service | APIs y conectores | Consulta de eventos sísmicos por intervalo, posición, magnitud e identificador. | D14, D26, D42, F66 |
| uv | Ejecución reproducible | Herramienta para gestionar y sincronizar entornos y dependencias de Python. | D07, F37 |
| Watchdog | Incrementalidad y monitoreo | Notificación de cambios de archivos mediante observadores para distintos sistemas operativos. | D04, F82 |
| Watchexec | Incrementalidad y monitoreo | Ejecución de comandos al detectar cambios en rutas observadas. | D14, F92 |
| watchfiles | Incrementalidad y monitoreo | Observación de cambios en rutas del sistema de archivos para activar lecturas. | D04, F164 |
| Webarchiv | Archivo web y preservación | Captura y consulta archivística del web checo mediante cosechas generales y selectivas. | D13, F217 |
| Webrecorder | Archivo web y preservación | Herramientas y especificaciones para capturar, empaquetar y reproducir archivos web. | D04, D24, F167 |
| Wikidata | Almacenamiento, consulta y distribución | Recurso de entidades y claves utilizables en reconciliación externa de registros. | D01 |
| Wikimedia EventStreams | APIs y conectores | Consumo de flujos mediante Server-Sent Events y posición de reconexión. | D05, F169 |
| Zingg | Software de identidad | Etiquetar pares con aprendizaje activo y ejecutar resolución de entidades sobre Spark. | D15, F218 |

### Catálogos, semántica y descubrimiento de fuentes

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| api.data.gov | Catálogos y semántica | Descubrir interfaces de organismos públicos y enlazar al contrato de cada productor. | D01, D03, F03 |
| Backstage Descriptor Format | Catálogos y semántica | Representar y validar descriptores de entidades del catálogo de software. | D03 |
| Backstage Software Catalog | Catálogos y semántica | Catalogar componentes, API, recursos y dependencias con descriptores versionados. | D03, F12 |
| Backstage System Model | Catálogos y semántica | Organizar componentes, recursos y contratos en dominios y sistemas. | D03 |
| CKAN | Catálogos y semántica | Descubrir conjuntos y distribuciones mediante la búsqueda del catálogo del productor. | D03, D24 |
| Crossref | Catálogos y semántica | Recuperar metadatos editoriales y relaciones mediante sus canales de consulta o descarga. | D03, D05 |
| Data Catalog Entry (Nimrod Fisher) | Catálogos y semántica | Describir un activo de datos mediante una ficha con contexto y condiciones de uso. | D03 |
| DCAT 3 | Catálogos y semántica | Describir datasets, distribuciones, series, servicios y sus puntos de acceso. | D03, D21, D24, F215 |
| DQV (Data Quality Vocabulary) | Catálogos y semántica | Representar dimensiones, métricas y anotaciones de calidad de datasets. | D03, F216 |
| Grafos nombrados RDF | Catálogos y semántica | Organizar un dataset RDF en grafos por perspectiva, fuente o revisión consultable. | D02, D03, D09 |
| OGC API — Records | Catálogos y semántica | Consultar colecciones de registros y metadatos de catálogos geoespaciales. | D03, D04, F124 |
| OpenAlex | Catálogos y semántica | Consultar y recuperar instantáneas del catálogo de producción científica. | D03, D05, D07 |
| pycsw | Catálogos y semántica | Publicar y consultar metadatos en un servidor de catálogos geoespaciales. | D03, D04, F136 |
| PySTAC | Catálogos y semántica | Leer, validar y componer objetos de un catálogo STAC. | D03, D04, F137 |
| RDF 1.1 | Catálogos y semántica | Representar relaciones tipadas e intercambiar datasets de conocimiento y procedencia. | D02, D03, D04, D14, F210 |
| Schema.org DataDownload | Catálogos y semántica | Vincular archivos descargables y representaciones de un dataset. | D24 |
| Schema.org Dataset | Catálogos y semántica | Describir datasets mediante metadatos estructurados embebidos en páginas de publicación. | D24 |
| SDMX | Catálogos y semántica | Proveer estructura, conceptos, dimensiones e intercambio de series estadísticas. | D03, D05, F61 |
| SHACL | Catálogos y semántica | Validar formas, tipos y restricciones de los datos expresados como RDF. | D03, D04, F212 |
| SKOS | Catálogos y semántica | Organizar conceptos, etiquetas alternativas y relaciones de un vocabulario controlado. | D02, D03, F213 |
| Socrata Open Data API (SODA) | Catálogos y semántica | Descubrir o consultar datos y metadatos tabulares de catálogos Socrata. | D04, F29 |
| SQLite FTS5 | Catálogos y semántica | Buscar fichas o fragmentos por texto completo en un índice local. | D02, D03, F152 |
| STAC (SpatioTemporal Asset Catalog) | Catálogos y semántica | Describir activos geoespaciales mediante catálogos, colecciones e ítems con alcance temporal y espacial. | D03, D04, D05, F155 |
| STAC API | Catálogos y semántica | Buscar e inventariar ítems de catálogos espaciotemporales con filtros y paginación. | D03, D05, F53 |

### Cómputo científico, R, Julia, Python e interoperabilidad

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Agents.jl | Biblioteca científica | Plataforma Julia para simular sistemas con entidades y reglas de interacción. | D07 |
| arrow (R) | Biblioteca científica | Paquete R de Apache Arrow para intercambiar IPC y Parquet y consultar conjuntos columnares. | D17, F09 |
| Arrow.jl | Biblioteca científica | Implementación de Apache Arrow en Julia para leer y escribir datos columnares. | D17, F74 |
| arXiv | Recurso de publicación científica | Repositorio de preprints para localizar publicaciones de métodos y software de investigación. | D04, D07 |
| AxisArrays.jl | Biblioteca científica | Paquete Julia para arreglos con información de ejes en conversiones especializadas. | F110 |
| bioRxiv | Catálogo científico | Repositorio de prepublicaciones en ciencias de la vida. | F88, F89 |
| bit64 | Biblioteca científica | Paquete R para representar enteros de 64 bits y comprobar la ida y vuelta de claves grandes. | D17 |
| BLAS | Biblioteca científica | Interfaz de álgebra lineal numérica cuya implementación puede incidir en el resultado y rendimiento. | D17 |
| CategoricalArrays.jl | Biblioteca científica | Paquete Julia para conservar niveles y codificaciones categóricas en arreglos. | F110 |
| CORE | Catálogo científico | Agregador de publicaciones de acceso abierto. | F88, F89 |
| CRAN | Catálogo científico | Repositorio de paquetes R consultado para localizar documentación y versiones. | D07, D14, D17 |
| CRAN Task Views | Catálogo científico | Listas mantenidas por disciplina para descubrir paquetes R y cambios de oferta. | D07 |
| cuCIM | Biblioteca científica | Procesamiento de imágenes en GPU. | F88, F89 |
| cuDF | Biblioteca científica | Operaciones de tablas en GPU. | F88, F89 |
| cuGraph | Biblioteca científica | Análisis de grafos en GPU. | F88, F89 |
| cuML | Biblioteca científica | Aprendizaje automático acelerado. | F88, F89 |
| CuPy | Biblioteca científica | Cálculo vectorizado en GPU. | F88, F89 |
| cuSpatial | Biblioteca científica | Operaciones geoespaciales en GPU. | F88, F89 |
| cuVS | Biblioteca científica | Búsqueda vectorial acelerada. | F88, F89 |
| cuxfilter | Biblioteca científica | Filtrado interactivo asistido por GPU. | F88, F89 |
| DANDI Archive | Catálogo científico | Repositorio científico de datos de neurofisiología. | F88, F89 |
| data.table | Biblioteca científica | Paquete R para manipulación tabular eficiente. | D07 |
| DataFrames.jl | Biblioteca científica | Paquete Julia para tablas manipulables que puede participar en conversiones con R. | D17, F110 |
| Dates (Julia) | Biblioteca científica | Biblioteca estándar para fechas civiles, horas y duraciones en Julia. | D17 |
| Devanagari | Escritura | Escritura tratada como variable de detección y validación de OCR en textos de distintos idiomas. | D11 |
| DifferentialEquations.jl | Biblioteca científica | Suite de SciML para modelar y resolver ecuaciones diferenciales. | D04, D07, D14, D17 |
| Escritura otomana | Escritura | Tradición escrita histórica evaluada con OCR crudo y varias reglas de normalización. | D12, D19 |
| fable | Biblioteca científica | Paquete R de modelado y pronóstico de series temporales del ecosistema Tidyverts. | D04, D07, D28 |
| forecast | Biblioteca científica | Paquete R de modelado y pronóstico de series temporales. | D07 |
| FRED | Catálogo científico | Catálogo de series económicas de la Reserva Federal de St. Louis. | F88, F89 |
| GeoDa | Aplicación científica | Aplicación y documentación para examinar patrones y autocorrelación espacial. | D16, D20 |
| GeoPandas | Biblioteca científica | Biblioteca Python que incorpora geometrías y CRS a tablas de datos. | D04, D07 |
| GeoStats.jl | Biblioteca científica | Ecosistema Julia para análisis geoespacial, geostatística y simulación espacial. | D04, D07 |
| gradio_client | Biblioteca científica | Cliente citado para interactuar con interfaces de Gradio. | F88, F89 |
| Graphs.jl | Biblioteca científica | Paquete Julia para representar, recorrer y analizar grafos. | D07 |
| HiGHS | Solucionador | Solucionador para optimización lineal y entera mixta considerado en las pruebas de localización. | D07, D28 |
| Hugging Face datasets | Biblioteca científica | Acceso y manejo de conjuntos de datos para aprendizaje automático. | F88, F89 |
| igraph | Biblioteca científica | Biblioteca de grafos y redes registrada como candidata en R. | D07 |
| Journal of Open Source Software | Recurso de publicación científica | Revista que documenta software científico y puede enlazar publicaciones con sus versiones. | D07, D15 |
| Journal of Statistical Software | Recurso de publicación científica | Revista de métodos y software estadístico usada como fuente de evidencia metodológica. | D07 |
| Julia General | Catálogo científico | Registro de paquetes Julia para rastrear disponibilidad y versiones. | D07 |
| JuliaCall (R) | Biblioteca científica | Paquete de R que inicia Julia y expone sus funciones y conversiones en una sesión R. | D17, F91 |
| JuliaConnectoR | Biblioteca científica | Puente que vincula R con un proceso Julia separado mediante comunicación TCP. | D17, F17 |
| JuliaData | Ecosistema científico | Organización de bibliotecas Julia de tabulación y manejo de datos. | D07 |
| JuliaDynamics | Ecosistema científico | Organización que reúne paquetes de dinámica no lineal y simulación. | D07 |
| JuliaGeo | Ecosistema científico | Comunidad de paquetes geoespaciales Julia. | D07 |
| JuliaStats | Ecosistema científico | Comunidad de paquetes estadísticos para Julia. | D07 |
| JuMP | Biblioteca científica | Lenguaje de modelado de optimización incorporado a Julia y conectable con solvers. | D07, D17, D28 |
| Kuzushiji | Escritura | Escritura cursiva histórica japonesa para la que NDL Lab evaluó reconocimiento y transcripción. | D11 |
| KvikIO | Biblioteca científica | Entrada y salida optimizada para datos sobre GPU. | F88, F89 |
| LightOSM.jl | Biblioteca científica | Paquete Julia para cargar e interpretar redes de OpenStreetMap en simulaciones espaciales. | D07 |
| Materials Project | Catálogo científico | Catálogo de datos de materiales. | F88, F89 |
| MathOptInterface.jl | Biblioteca científica | Interfaz Julia que vincula modelos, solucionadores y estados reportados. | D17 |
| MDAnalysis | Biblioteca científica | Biblioteca de análisis de trayectorias. | F88, F89 |
| medRxiv | Catálogo científico | Repositorio de prepublicaciones en ciencias de la salud. | F88, F89 |
| Mesa | Biblioteca científica | Biblioteca Python para simulaciones basadas en agentes. | D07 |
| NetLogo | Ejecución científica | Lenguaje y entorno de simulación basada en agentes con una ruta de integración desde R. | D07 |
| nlrx | Biblioteca científica | Paquete R para configurar y ejecutar experimentos de NetLogo. | D07 |
| NotebookLM | Aplicación científica | Aplicación de cuadernos de investigación citada como referencia. | F88, F89 |
| Numba CUDA | Biblioteca científica | Compilación y cómputo CUDA. | F88, F89 |
| NumPy | Biblioteca científica | Base de arreglos y cálculo numérico en Python. | F88, F89 |
| ompr | Biblioteca científica | Paquete R de formulación de problemas de optimización lineal entera mixta. | D07 |
| OpenMM | Biblioteca científica | Marco de cálculo y simulación molecular. | F88, F89 |
| OpenNeuro | Catálogo científico | Catálogo de conjuntos de datos de neurociencia. | F88, F89 |
| OpenStreetMap | Ecosistema científico | Mapa y conjunto de datos abiertos considerados como red de entrada para simulaciones. | D07 |
| OR-Tools | Biblioteca científica | Suite de optimización para formular o resolver problemas combinatorios y de ruteo. | D07, D16, D20 |
| pandas | Biblioteca científica | Perfilar, reconciliar y unir tablas con esquema, indicadores de procedencia y control de cardinalidad. | D15, D22, F129 |
| Parquet2.jl | Biblioteca científica | Lector y escritor Julia de Parquet candidato para intercambio por archivo. | D17, F69 |
| pint | Biblioteca científica | Representa unidades físicas y verifica consistencia dimensional. | F88, F89 |
| Polars | Biblioteca científica | Biblioteca tabular candidata mencionada en el rastreo de validación con Pandera. | D04, F54 |
| PubMed | Catálogo científico | Índice de bibliografía biomédica citado para búsqueda académica. | F88, F89 |
| PubMed Central (PMC) | Catálogo científico | Repositorio de artículos en texto completo. | F88, F89 |
| PyArrow | Biblioteca científica | Implementación Python de Apache Arrow usada en lectura selectiva de Parquet. | D17, D22, F08 |
| PyCO2SYS | Biblioteca científica | Cálculo y análisis de datos de química del carbono marino. | F88, F89 |
| pyDOE3 | Biblioteca científica | Biblioteca de diseños de experimentos. | F88, F89 |
| Pyomo | Biblioteca científica | Lenguaje de modelado de optimización incorporado a Python. | D07 |
| PyPI | Catálogo científico | Índice de distribución de paquetes Python que aporta información de releases. | D14 |
| PySAL | Biblioteca científica | Ecosistema Python de análisis espacial y herramientas geográficas. | D07, D16, D20 |
| PythonCall.jl | Biblioteca científica | Puente Julia–Python mencionado para ejecutar bloques Python desde el motor Julia de Quarto. | D07, D28 |
| R-spatial | Ecosistema científico | Comunidad y catálogo de paquetes R para trabajar con datos espaciales. | D07 |
| R-universe | Catálogo científico | Infraestructura de publicación y registro de software R. | D07 |
| RAFT | Biblioteca científica | Primitivas de procesamiento acelerado. | F88, F89 |
| RCall.jl | Biblioteca científica | Puente que llama R desde Julia y convierte objetos entre ambos lenguajes. | D07, D17, D28, F86 |
| rOpenSci | Catálogo científico | Comunidad de mantenimiento, revisión y publicación de software científico en R. | D07, D30 |
| ruptures | Biblioteca científica | Biblioteca Python para explorar puntos de cambio en señales o series. | D16 |
| Scientific Python | Ecosistema científico | Comunidad de coordinación entre proyectos del ecosistema científico Python. | D07 |
| scikit-learn | Biblioteca científica | Biblioteca Python para aprendizaje automático, transformación y evaluación de modelos. | D04, D14, D28, D40 |
| SciML | Ecosistema científico | Ecosistema Julia para ecuaciones, solvers y otros componentes de modelado científico. | D07, D17, D28 |
| SciMLBase.jl | Biblioteca científica | Interfaces comunes de SciML para representar problemas, soluciones y estados de terminación. | D17 |
| SciPy | Biblioteca científica | Rutinas científicas y numéricas de Python. | F88, F89 |
| SEC EDGAR | Catálogo científico | Sistema público de presentaciones regulatorias. | F88, F89 |
| Semantic Scholar | Catálogo científico | Índice académico y grafo de citas. | F88, F89 |
| sf | Biblioteca científica | Paquete R para geometrías vectoriales simples, CRS y transformaciones. | D07, D17, D20 |
| sktime | Biblioteca científica | Biblioteca Python para análisis, aprendizaje y pronóstico de series temporales. | D07 |
| spatstat | Biblioteca científica | Ecosistema R de análisis de patrones espaciales, en especial de puntos. | D07 |
| StateSpaceModels.jl | Biblioteca científica | Biblioteca Julia para estimar y pronosticar con modelos de espacio de estados. | D07 |
| stats (R) | Biblioteca científica | Biblioteca estándar de R para modelos, predicción y otras operaciones estadísticas. | D17 |
| statsmodels | Biblioteca científica | Biblioteca Python de especificación, ajuste e inferencia en modelos estadísticos. | D07, D28 |
| Tables.jl | Biblioteca científica | Contrato de interfaces tabulares que conecta lectores, tablas y escritores Julia. | F69, F74 |
| terra | Biblioteca científica | Paquete R para datos espaciales, con soporte ráster y vectorial. | D07 |
| tidyclust | Biblioteca científica | Paquete R para especificar y evaluar modelos de agrupamiento en flujos Tidymodels. | D04, D14, D28 |
| tidygraph | Biblioteca científica | Paquete R que organiza operaciones sobre nodos y aristas dentro de flujos tidy. | D07 |
| tidymodels | Ecosistema científico | Colección de paquetes R para definir procesos predictivos y evaluarlos. | D04, D07, D14 |
| tidyverse | Ecosistema científico | Colección interoperable de paquetes R para preparar, transformar y visualizar datos. | D07 |
| Tidyverts | Ecosistema científico | Ecosistema R dedicado a datos temporales, análisis y pronósticos. | D07 |
| TimeZones.jl | Biblioteca científica | Paquete Julia para zonas horarias, cambios de offset e instantes localizados. | D17 |
| Turing.jl | Biblioteca científica | Biblioteca Julia de programación probabilística e inferencia bayesiana. | D07 |
| U.S. Treasury Fiscal Data | Catálogo científico | Fuente fiscal y financiera pública. | F88, F89 |
| Unitful.jl | Biblioteca científica | Paquete Julia de cantidades con dimensiones, unidades y conversión física. | D17 |
| Unpaywall | Catálogo científico | Índice de localizaciones de acceso abierto. | F88, F89 |
| USPTO | Catálogo científico | Fuentes de publicaciones y patentes estadounidenses. | F88, F89 |
| VTK | Aplicación científica | Conjunto de herramientas de visualización de mallas, volúmenes y otros datos científicos. | D16 |
| Warp | Biblioteca científica | Cómputo y simulación numérica con aceleración. | F88, F89 |
| Zotero | Aplicación científica | Administrador de referencias relacionado con la biblioteca pyzotero. | F88, F89 |

### Visualización, BI, notebooks y publicación

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Apache ECharts | Biblioteca de visualización | Biblioteca JavaScript de gráficos interactivos con ejemplos de distintas codificaciones. | D16 |
| Apache Superset | BI | Plataforma de BI y exploración con SQL, gráficos y tableros. | D04, D14, D28, F156 |
| crosstalk | Biblioteca de visualización | Paquete R para compartir selecciones y filtros entre widgets compatibles. | D16 |
| D3 | Biblioteca de visualización | Biblioteca JavaScript que vincula datos, marcas e interacciones en gráficos web. | D16, D40 |
| d3-sankey | Biblioteca de visualización | Módulo D3 para diagramas con flujos dirigidos y magnitudes por enlace. | D08, D40 |
| deck.gl | Biblioteca de visualización | Biblioteca de visualización geoespacial por capas con mapas y agregaciones. | D14, D16, D40 |
| Evidence | BI | Candidato de la bitácora para publicar reportes y tableros basados en consultas. | D04, F43 |
| ggplot2 | Biblioteca de visualización | Biblioteca R de gramática gráfica para figuras, capas e intervalos. | D07, D17 |
| IJulia | Notebooks y ejecución | Kernel que conecta Julia con protocolos y notebooks de Jupyter. | D07, D17 |
| Jupyter | Notebooks y ejecución | Entorno de notebooks y motor que puede ejecutar contenido Julia mediante IJulia. | D17 |
| knitr | Notebooks y ejecución | Motor R para ejecutar bloques y renderizar documentos computacionales. | D17 |
| Makie.jl | Biblioteca de visualización | Ecosistema Julia de gráficos científicos, composición de paneles e interacción. | D07, D16 |
| Matplotlib | Biblioteca de visualización | Biblioteca Python para crear figuras científicas y gráficos estáticos. | D07 |
| Metabase | BI | Plataforma de BI explorada en la bitácora como candidata para filtros y tableros. | D04, F180 |
| Microsoft Excel | BI | Aplicación de planillas citada como origen de datos. | F119, F178 |
| Mosaic | Biblioteca de visualización | Sistema de visualización y consulta que coordina múltiples vistas sobre datos consultables. | D16, D40 |
| Motor Julia de Quarto | Notebooks y ejecución | Motor que ejecuta bloques Julia y permite integrar R y Python con los paquetes correspondientes. | D07, D17, D28 |
| Observable Notebooks | Notebooks y ejecución | Entorno de publicación de notebooks web en el que se consultaron las galerías y ejemplos de D3. | D16, D40 |
| Observable Plot | Biblioteca de visualización | Biblioteca JavaScript para componer gráficos analíticos declarativos. | D04, D14 |
| Plotly | Biblioteca de visualización | Biblioteca de gráficos interactivos mencionada en sus usos desde Python. | D07, D16 |
| Power BI | BI | Producto de BI listado en la etapa de entrega del curso. | F119, F178 |
| Quarto | Publicación científica | Sistema de publicación de investigación ejecutable como informes, tableros, sitios o libros. | D04, D07, D17, D28, F138 |
| Quarto Pub | Publicación científica | Servicio de alojamiento visible en la documentación de investigación publicada con Quarto. | D13, D19 |
| QuartoNotebookRunner.jl | Notebooks y ejecución | Paquete que ejecuta notebooks Julia mediante el motor Julia de Quarto. | D17, F139 |
| R Graph Gallery | Recurso de visualización | Galería de ejemplos R usada para encontrar patrones de gráficos reproducibles. | D16 |
| Shiny | Publicación científica | Marco para construir aplicaciones y tableros interactivos de análisis de datos. | D07 |
| Tableau | BI | Plataforma de análisis visual y tableros considerada para comparación de acciones y filtros. | D14, D28, D40 |
| Vega-Altair | Biblioteca de visualización | Biblioteca Python de visualización declarativa basada en Vega-Lite. | D16 |
| Vega-Lite | Biblioteca de visualización | Gramática declarativa de visualización e interacción con especificaciones reutilizables. | D03, D16, D40 |
| Voyager 2 | Recurso de visualización | Sistema de investigación que recomienda vistas para explorar datos y completar especificaciones visuales. | D16 |

### Plataformas y herramientas para agentes

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Agent Plugins | Estándar de distribución | Estándar de paquete para distribuir agentes y skills. | F75, F88, F90 |
| Agent Skills | Estándar de skills | Describir capacidades navegables y sus procedimientos como artefactos de texto versionados. | D02, D03 |
| Caliboard | Plataforma y herramienta | Herramienta de revisión visual mencionada por el mantenedor de Nimrod. | F75, F88, F90 |
| Claude Code | Plataforma y herramienta | Cliente de agentes compatible con catálogos de skills. | F75, F88, F90 |
| Codex | Plataforma y herramienta | Cliente de agentes que carga skills. | F75, F88, F90 |
| Cursor | Plataforma y herramienta | Editor y cliente de agentes citado en las bibliotecas. | F75, F88, F90 |
| Data Quality Audit (Nimrod Fisher) | Skill | Proporcionar una ficha de auditoría para frescura, reglas de negocio y cobertura. | D03, D21, F140 |
| Excalidraw | Plataforma y herramienta | Pizarra enlazada desde el mapa de Nimrod. | F75, F88, F90 |
| Gemini CLI | Plataforma y herramienta | Cliente de terminal citado en el catálogo científico. | F75, F88, F90 |
| Google Antigravity | Plataforma y herramienta | Host de agentes citado en el catálogo científico. | F75, F88, F90 |
| K-Dense BYOK | Plataforma y herramienta | Cliente de investigación del mantenedor del catálogo científico. | F75, F88, F90 |
| Model Context Protocol (MCP) | Plataforma y herramienta | Protocolo que conecta clientes con interfaces de herramientas. | F75, F88, F90 |
| npx | Plataforma y herramienta | Ejecutor de paquetes de Node.js citado para el catálogo analítico. | F75, F88, F90 |
| Windsurf | Plataforma y herramienta | Editor y cliente de agentes citado por Nimrod. | F75, F88, F90 |
| WSL 2 | Plataforma y herramienta | Entorno Linux en Windows mencionado para preparar las dependencias. | D07, F75, F88, F90 |

---

[Mapa](../../../../MAPA.md) · doc.109797c3e9f7a0
