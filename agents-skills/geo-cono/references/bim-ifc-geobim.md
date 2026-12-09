# BIM, IFC y conocimiento geoespacial

[Volver a geo-cono](../SKILL.md) · [Interoperabilidad](interoperabilidad.md) · [Modelado y evidencia](modelado.md)

## Índice

- [Elegir el estándar por la pregunta](#elegir-el-estándar-por-la-pregunta)
- [Resolver edificio, planta y componente](#resolver-edificio-planta-y-componente)
- [Ejemplo reproducible chatex1](#ejemplo-reproducible-chatex1)
- [Verificar el resultado e integrarlo](#verificar-el-resultado-e-integrarlo)
- [Referentes y lecturas](#referentes-y-lecturas)

## Elegir el estándar por la pregunta

El activo construido es el bien físico que se gestiona. BIM organiza la información que lo representa durante su ciclo de vida. IFC define un esquema de datos y su intercambio. Un edificio inteligente añade monitoreo y control. Un gemelo digital vincula representaciones, estado y observaciones con identidad y tiempo documentados. Elegí la representación según la decisión a tomar y conservá por separado el identificador del activo, el del modelo y la revisión del intercambio. [ISO 41011:2024](https://www.iso.org/standard/82405.html) · [ISO 19650-1](https://www.iso.org/standard/19650-1) · [ISO 16739-1:2024](https://www.iso.org/standard/84123.html).

| Necesidad | Estándar o recurso y aplicación |
| --- | --- |
| Intercambiar arquitectura, estructura, electricidad, HVAC o instalaciones sanitarias | **IFC**, ISO 16739-1. Fijá la edición exacta, las disciplinas incluidas y el alcance de exportación. Inspeccioná clases reales, propiedades y sistemas del archivo. [IFC 4.3 ADD2, publicación final](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/) · [Ediciones del esquema](https://technical.buildingsmart.org/standards/ifc/ifc-schema-specifications/) |
| Exigir información y seguir correcciones | **IDS** expresa requisitos verificables para una entrega IFC, por ejemplo una propiedad exigida en ventanas. **bSDD** proporciona identificadores y definiciones para términos compartidos. **BCF** comunica incidencias con contexto del modelo. Elegí la revisión y comprobá la regla específica. [IDS](https://technical.buildingsmart.org/Projects/Information-Delivery-Specification-Ids/) · [Referencias bSDD en IFC e IDS](https://technical.buildingsmart.org/services/bsdd/referencing-bsdd-in-ids-and-ifc/) · [BCF](https://technical.buildingsmart.org/standards/bcf/) |
| Consultar relaciones de edificio, planta, espacio y elemento en RDF | **BOT** ofrece un vocabulario de topología edilicia publicado por el W3C Linked Building Data Community Group. **ifcOWL** sirve cuando se necesita representar con detalle un esquema IFC y se dispone de una edición compatible del mapeo. buildingSMART documenta sus publicaciones de ifcOWL hasta IFC 4.0 en su página técnica. Verificá el artefacto antes de asumir cobertura de IFC 4.3. [BOT](https://w3c-lbd-cg.github.io/bot/) · [ifcOWL y bSDD](https://technical.buildingsmart.org/standards/ifc/ifc-formats/ifcowl/) |
| Integrar un edificio en el contexto de una ciudad | **CityGML 3.0** modela objetos urbanos 3D con semántica. Documentá el mapeo, el nivel de detalle y qué objetos y atributos se conservan al convertir. [CityGML](https://www.ogc.org/standards/citygml/) |
| Consultar el recorrido de un espacio interior a otro | **IndoorGML 2.0** modela espacios y conectividad para navegación. Revisá transiciones, accesibilidad y vigencia de restricciones. Una puerta del IFC es evidencia para inspeccionar una transición, cuya habilitación se comprueba aparte. [IndoorGML](https://www.ogc.org/standards/indoorgml/) |
| Superponer el activo con cartografía exterior | **IfcMapConversion** y **IfcProjectedCRS** describen el enlace entre coordenadas de ingeniería y un CRS proyectado cuando el intercambio lo incluye. Validá rotación, escala, unidades, ejes, datum vertical si influye y puntos de control. Publicá con GeoSPARQL una geometría georreferenciada derivada con su método y alcance. [IfcMapConversion](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcMapConversion.htm) · [IfcProjectedCRS](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcProjectedCRS.htm) · [GeoSPARQL](https://www.ogc.org/standards/geosparql/) |
| Visualizar 3D o consultar mediciones en operación | **3D Tiles** distribuye contenido 3D para un visor. Conservá una correspondencia verificable con el objeto y revisión fuente. **SensorThings API** ofrece acceso a datos de IoT y **SOSA/SSN** permite describir la observación en el grafo. Vinculá la medición con su sensor, propiedad, instante y elemento o espacio observado. [3D Tiles](https://www.ogc.org/standards/3dtiles/) · [SensorThings API](https://www.ogc.org/standards/sensorthings/) · [SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) |

## Resolver edificio, planta y componente

Para «listá las ventanas del edificio chatex1 en la planta 2», resolvé primero `chatex1` al edificio dentro del modelo y la revisión autorizados. Resolvé «planta 2» a un `IfcBuildingStorey` de ese edificio mediante un catálogo de alias. Conservá su nombre de exportación y su `GlobalId`. Si el mismo alias tiene dos candidatos, mostrá las opciones verificables antes de listar. El ordinal del archivo, una elevación redondeada y un nombre repetido son insuficientes para decidir. [IfcBuildingStorey](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcBuildingStorey.htm) · [Descomposición espacial](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/concepts/Object_Composition/Aggregation/Spatial_Decomposition/content.html).

1. Seleccioná **instancias `IfcWindow`**. `IfcWindowType` describe un tipo que puede asignarse a varias ocurrencias. Los huecos, muros y ensamblajes tienen su propia identidad. Si el productor dejó un proxy o un elemento de fachada sin clase de ventana, reportá el alcance y cualquier mapeo adicional con su evidencia. [IfcWindow](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcWindow.htm).
2. Seguí `IfcRelContainedInSpatialStructure` desde cada ventana a su **contenedor principal**. Si es un `IfcSpace`, ascendé por `IfcRelAggregates` a la planta y verificá la pertenencia de esa planta al edificio. Para modelos con plantas parciales o piezas de un ensamblaje, inspeccioná la cadena completa y registrá qué caso resuelve el importador. [Contención](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelContainedInSpatialStructure.htm) · [IfcRelAggregates](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelAggregates.htm) · [IfcOpenShell, recuperación del contenedor](https://docs.ifcopenshell.org/autoapi/ifcopenshell/util/element/index.html).
3. Conservá `IfcRelReferencedInSpatialStructure` como relación adicional. Si la pregunta incluye ventanas **referenciadas** en la planta, devolvé ese resultado con su relación identificada. Si se pregunta si una ventana atraviesa una cota o se ve desde otra planta, resolvé esa pregunta con la geometría y la definición correspondiente. Para saber qué hueco rellena y en qué muro está, seguí `IfcRelFillsElement` y `IfcRelVoidsElement` cuando estén presentes. [Referencia espacial](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelReferencedInSpatialStructure.htm) · [Relleno](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelFillsElement.htm) · [Hueco](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelVoidsElement.htm).
4. Devolvé `GlobalId`, nombre, contenedor, relación IFC, revisión y fuente. Dentro de un archivo, dos ventanas con igual nombre y distintos `GlobalId` son dos ocurrencias. En un modelo federado, verificá la identidad y autoridad de la disciplina antes de consolidar representaciones repetidas. Si queda un componente sin planta, mantenelo como ubicación indeterminada. Cero filas significa que la consulta quedó vacía para esa revisión y ese criterio.

## Ejemplo reproducible chatex1

| Archivo | Función |
| --- | --- |
| [chatex1.ifc](../examples/bim-chatex1/chatex1.ifc) | Maqueta sintética IFC4X3_ADD2, sin geometría de las ventanas. «Planta 2» se resuelve a `Level 02` de `chatex1`, con `GlobalId` terminado en `004`. El edificio tiene `GlobalId` terminado en `003`. |
| [ifc_a_rdf.py](../examples/bim-chatex1/ifc_a_rdf.py) | Proyecta clases seleccionadas y relaciones IFC a un grafo nombrado. Registra esquema, huella SHA‑256 y origen mediante PROV. Los predicados `bim:` son locales y la edición y clase IFC se conservan como datos. |
| [chatex1.trig](../examples/bim-chatex1/chatex1.trig) | Proyección lista para importar, con vínculos BOT, contención principal y referencias espaciales separadas. |
| [ventanas-planta-2.rq](../examples/bim-chatex1/ventanas-planta-2.rq) | Consulta SPARQL con `VALUES` fijados a los identificadores resueltos y al grafo de arquitectura de la revisión `r01`. |

Para regenerar el RDF con Python y los paquetes `ifcopenshell` y `rdflib` instalados en un entorno aislado, ejecutá desde `examples/bim-chatex1`:

```powershell
python ifc_a_rdf.py chatex1.ifc chatex1.trig
```

Para otra entrega, asigná una IRI de revisión distinta con `--revision`. Actualizá en `VALUES` esa IRI y los `GlobalId` del edificio y la planta seleccionados en esa entrega.

En GraphDB, importá el TriG desde Workbench en un repositorio de pruebas con reglas `empty` y mantené el grafo nombrado. Ejecutá el `.rq` en SPARQL Workbench. También podés enviarlo al repositorio por HTTP desde el mismo directorio:

```powershell
$repo = 'http://127.0.0.1:7200/repositories/bim-prueba'
curl.exe --fail-with-body -sS -H 'Content-Type: application/trig' --data-binary '@chatex1.trig' "$repo/statements"
if ($LASTEXITCODE -ne 0) { throw 'Falló la importación' }
curl.exe --fail-with-body -sS -H 'Accept: application/sparql-results+json' --data-urlencode 'query@ventanas-planta-2.rq' --data-urlencode 'infer=false' $repo
```

Resultados esperados en la maqueta:

| Ventana | `GlobalId` | Contenedor IFC principal | Resultado |
| --- | --- | --- | --- |
| V-201 | `0000000000000000000009` | `Level 02` de chatex1 | Incluida directamente |
| V-202 | `000000000000000000000A` | `Oficina 2A` de `Level 02` | Incluida por el vínculo espacio → planta |
| V-301 | `000000000000000000000B` | `Level 03` de chatex1 | Excluida, aunque esté referenciada en `Level 02` |
| V-201 del edificio vecino | `000000000000000000000C` | Otro `Level 02` | Excluida por identidad de edificio |
| V-sin-ubicación, puerta y tipo de ventana | — | Indeterminada o clase distinta | Excluidos del listado de ventanas de la planta |

El conversor cubre el perfil didáctico edificio → planta → espacios, `IfcWindow`, `IfcDoor` y la identificación de `IfcWindowType`. La ruta `bim:contieneEspacio*` en SPARQL abarca cero pasos para la contención directa o varios para espacios anidados. Se evalúa sobre aristas explícitas dentro del mismo grafo. Para ampliar el perfil verificá qué casos nuevos entran, por ejemplo un nivel parcial o una ventana que forma parte de un ensamblaje. [Rutas de propiedades SPARQL](https://www.w3.org/TR/sparql11-query/#propertypaths) · [GraphDB, comportamiento de las consultas](https://graphdb.ontotext.com/documentation/11.4/query-behavior.html).

## Verificar el resultado e integrarlo

- **En el IFC.** Abrí el archivo, verificá `FILE_SCHEMA`, huella y unicidad de `GlobalId` y cotejá `IfcRelAggregates` e `IfcRelContainedInSpatialStructure`. Compará el inventario con un extractor independiente o con un visor en el que puedas seleccionar por `GlobalId`. Usá IDS para las obligaciones de información de la entrega. Si el modelo carece de sólidos, comprobá la jerarquía y los elementos en el árbol del IFC.
- **En el grafo.** Compará los dos `GlobalId` de salida con el IFC y verificá sus contenedores y relaciones. Probá los negativos de la tabla. En un perfil operativo, SHACL puede verificar la forma de los identificadores, la procedencia y la cardinalidad de la contención principal cuando está declarada. La ruta de propiedades SPARQL del ejemplo funciona con razonamiento apagado. Si materializás pertenencia a planta como arista derivada, guardá la regla, la revisión y el camino IFC que la justifica. [SHACL](https://www.w3.org/TR/shacl/) · [PROV-O](https://www.w3.org/TR/prov-o/).
- **Desde el chat o una API.** El modelo de lenguaje identifica la intención y ofrece parámetros. El servicio resuelve alias, fija la revisión, valida acceso y ejecuta una consulta parametrizada de lectura. Devuelve resultados del grafo con fuente y, si existe un visor, un enlace que selecciona la revisión y el `GlobalId`. En ausencia de un IFC real, presentá los resultados como ejemplo sintético. [Spatial GraphRAG](graphrag.md).
- **Al publicar contexto territorial.** Conservá vínculos distintos para parcela, dirección, activo y modelo urbano. Verificá georreferenciación y los puntos de control antes de superponer. Para navegación, sensores y visualización, mantené mapeos explícitos entre los identificadores de cada sistema y registrá revisión y tiempo.

## Referentes y lecturas

- **Mads Holten Rasmussen, Maxime Lefrançois, Georg Ferdinand Schneider y Pieter Pauwels.** En BOT proponen un núcleo pequeño para zonas, relaciones y elementos. Aplicación directa al ejemplo: reutilizá la topología básica y conservá las relaciones IFC relevantes con su semántica específica. [Artículo y autores de BOT](https://doi.org/10.3233/SW-200385).
- **Mathias Bonduel, Jyrki Oraskari, Pieter Pauwels, Maarten Vergauwen y Ralf Klein.** Su trabajo de conversión IFC a Linked Building Data muestra cómo proyectar el IFC con vocabularios modulares. Seleccioná las propiedades y relaciones que tu pregunta necesita y cotejá cada resultado contra el archivo fuente. [Universidad de Gante, IFC to Linked Building Data Converter](https://biblio.ugent.be/publication/8686194).
- **Pieter Pauwels y Walter Terkaj.** Su trabajo documenta una traducción del esquema EXPRESS a OWL. Si el caso necesita ifcOWL, comprobá la edición y la forma de las consultas antes de adoptarla. [Publicación técnica y referencias de buildingSMART](https://technical.buildingsmart.org/standards/ifc/ifc-formats/ifcowl/).
- **Francesca Noardo y el equipo del GeoBIM Benchmark.** Probá el soporte del software con archivos y controles concretos de exportación, visualización y georreferenciación. Registrá la versión de cada herramienta y contrastá los objetos antes y después de convertir. [Estudio sobre IFC](https://doi.org/10.1111/tgis.12709) · [Estudio sobre CityGML](https://doi.org/10.1111/tgis.12710) · [Informe ISPRS](https://isprs-archives.copernicus.org/articles/XLIII-B5-2020/227/2020/).
