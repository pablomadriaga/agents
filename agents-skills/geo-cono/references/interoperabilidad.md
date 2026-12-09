# Interoperabilidad técnica y semántica

[Volver a geo-cono](../SKILL.md) · [APIs argentinas](apis-argentinas.md) · [Modelado y evidencia](modelado.md) · [Caso reproducible](casos.md#pueden-compararse-dos-respuestas-hidrológicas)

## Índice

- [Dos contratos y una misma pregunta](#dos-contratos-y-una-misma-pregunta)
- [Contrato técnico](#contrato-técnico)
- [Contrato semántico](#contrato-semántico)
- [Tecnologías y responsabilidades](#tecnologías-y-responsabilidades)
- [Pruebas de extremo a extremo](#pruebas-de-extremo-a-extremo)

## Dos contratos y una misma pregunta

La interoperabilidad **técnica** permite que un sistema descubra, lea e interprete la estructura de un recurso publicado por otro. La interoperabilidad **semántica** permite que ambos sistemas interpreten de manera compatible el significado de clases, atributos y relaciones para una pregunta. En una integración institucional también importan los acuerdos sobre custodia, actualización, licencias y resolución de discrepancias. [Marco Europeo de Interoperabilidad](https://interoperable-europe.ec.europa.eu/collection/iopeu-monitoring/european-interoperability-framework-detail) · [Catálogo de Objetos Geográficos IDERA](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf).

Ejemplo. Si dos APIs devuelven un campo `nivel`, su lectura JSON demuestra intercambio técnico. Para comparar, verificá que cada valor describa altura de agua en el mismo sitio o en sitios comparables, con unidad convertible, referencia vertical conocida, período y estadístico compatibles. Conservá ambos registros originales. Si uno usa un cero de escala desconocido, los valores quedan disponibles con sus contextos y la diferencia absoluta queda indeterminada.

## Contrato técnico

1. **Descubrí y elegí la distribución.** Un registro de CSW u OGC API Records permite localizar servicios, documentación y descargas. Guardá identificador del registro y de la distribución, emisor, versión y licencia.
2. **Comprobá qué se puede intercambiar.** WMS y WMTS sirven imágenes y teselas para visualización. WFS y OGC API Features sirven entidades. WCS sirve coberturas con valores. REST y ArcGIS REST declaran sus recursos, esquemas y parámetros. Elegí la distribución de acuerdo con la operación. [Matriz de protocolos y pruebas](directorio-fuentes.md#servicios-geoespaciales-ogc).
3. **Hacé una lectura reproducible.** Registrá consulta, revisión, formatos, campos, IDs, CRS, ejes, unidad, zona horaria y tratamiento de nulos. Probá un recurso conocido, un filtro sin resultados y un fallo representativo. Comprobá autenticación, paginación y alcance por separado. Validá el contrato documentado y la respuesta que realmente devuelve el servidor.
4. **Retené diferencias útiles.** Conservá los originales. Una normalización puede cambiar coordenadas, unidades o representación de fechas. Registrá qué cambió, el método y las pérdidas. En el Observatorio, preservá el contrato HTTP de la interfaz y aislá el acceso a fuentes del cálculo.

## Contrato semántico

Definí primero qué pregunta debe responder la integración. Para cada concepto que interviene, redactá su definición, el tipo de entidad al que se aplica y qué relaciones autoriza. Usá vocabularios y catálogos de objetos cuando su semántica coincida con el dominio. El perfil de metadatos describe el recurso. El catálogo de objetos describe el significado de las clases o atributos. [Perfil de Metadatos IDERA](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) · [Spatial Data on the Web Best Practices](https://www.w3.org/TR/sdw-bp/).

En Argentina, verificá los estándares de códigos y nombres de entidades compartidas. Guardá identificadores con ceros significativos como texto. Para fracciones, radios u otras unidades que cambian entre ediciones, fijá el marco geoestadístico y el período. Comprobá si el ID identifica la misma entidad administrativa, estadística o territorial en cada fuente. [Guía argentina de entidades interoperables](https://datosgobar.github.io/paquete-apertura-datos/guia-interoperables/).

Para mapear una capa al COG‑IDERA en RDF, verificá la entrada del catálogo, su clase o propiedad implementable, el IRI y la revisión. [Uso del COG‑IDERA](diseno-ontologias.md#usar-el-catálogo-de-objetos-geográficos-de-idera) · [Ontologías y vocabularios para geociencias](ontologias-geociencias.md).

| Qué reconciliar | Qué registrar y probar |
| --- | --- |
| Identidad de entidad | ID y espacio de nombres por productor, tipo, autoridad, evidencia de correspondencia y vigencia. Probá códigos reutilizados, homónimos y estaciones cercanas. |
| Clase o vocabulario | Término de origen, concepto de destino, versión, significado, alcance y regla de correspondencia. Explicá categorías más amplias o más estrechas y límites de la traducción. |
| Atributo u observación | Propiedad observada, entidad o fenómeno, procedimiento, unidad, referencia, intervalo, estadístico y calidad. Convertí solo unidades o referencias con reglas justificadas. |
| Geometría y relación | ID de representaciones, CRS, ejes, escala, período y predicado exacto. Probá igualdad espacial, contacto de borde y conectividad por separado si afectan la pregunta. |
| Regla o inferencia | Premisas, versión, criterio, ámbito y evidencia que activa la conclusión. Probá un caso positivo y uno parecido que deba quedar fuera. Conservá el estado de inferencia. |

Guardá una tabla de correspondencias con **productor y término de origen**, **IRI o código de destino**, **tipo de mapeo**, **transformación**, **versión y vigencia**, **evidencia** y **decisión de revisión**. Para dos vocabularios usá mapeos SKOS donde corresponda. Una similitud candidata se conserva con su evidencia y estado. `owl:sameAs` expresa identidad de individuos y requiere una comprobación más fuerte porque propaga propiedades y tipos. [SKOS](https://www.w3.org/TR/skos-reference/) · [OWL 2](https://www.w3.org/TR/owl2-primer/) · [Identidad y correspondencias](modelado.md#identidad-y-correspondencias).

## Tecnologías y responsabilidades

| Pieza | Decisión que resuelve |
| --- | --- |
| Ontología y vocabulario | Define conceptos, propiedades o jerarquías compartidas. Elegí el alcance y autoridad de cada fuente conceptual. |
| [RDF](https://www.w3.org/TR/rdf11-concepts/) | Representa recursos, relaciones y literales con IRI, triples y grafos. Un JSON de una API requiere un mapeo conservando recursos e identificadores. |
| [SKOS](https://www.w3.org/TR/skos-reference/) | Representa esquemas de conceptos, etiquetas y mapeos. Documentá alcance y efectos de cada relación de mapeo. |
| [OWL](https://www.w3.org/TR/owl2-primer/) | Expresa axiomas, restricciones e inferencia declarativa bajo su semántica. Para requisitos operativos como campos obligatorios usá formas y una política de validación explícita. |
| [SPARQL](https://www.w3.org/TR/sparql11-query/) | Consulta datasets RDF. Fijá el grafo consultado, las variables, los parámetros y el régimen de inferencia cuando corresponda. |
| [GeoSPARQL](https://docs.ogc.org/is/22-047r1/22-047r1.html) | Define vocabulario para objetos y geometrías, relaciones y extensiones de consulta espacial. Verificá la clase de conformidad y la operación que implementa el motor. |
| [SHACL](https://www.w3.org/TR/shacl/) | Controla restricciones verificables de un grafo, como tipos, unidades o cardinalidad. Una validación exitosa acredita las formas ejecutadas. Para confirmar interpretaciones, agregá casos de dominio. |
| [PROV-O](https://www.w3.org/TR/prov-o/) | Permite identificar entradas, actividades de normalización, resultados y responsables. Vinculá observaciones originales, mapeos y derivados por ID y revisión. |
| Grafo de conocimiento | Articula entidades, observaciones, documentos, vocabularios y resultados. El paso de reglas a inferencias requiere premisas y motor verificables. |
| [GraphDB](https://graphdb.ontotext.com/documentation/11.1/geosparql-support.html) | Implementación que puede alojar y consultar el grafo. Comprobá versión, configuración e índice de la instancia, funciones GeoSPARQL, formas SHACL y régimen de inferencia con datos de prueba. Si el cálculo lo hace el motor geoespacial del proyecto, registrá sus insumos y publicá el resultado con procedencia. |

La cadena típica es **distribución de fuente → captura y validación → mapeo versionado → grafo o capa normalizada → consulta y controles → salida con evidencia**. Los sistemas pueden adoptar distintos motores y formatos mientras preserven los dos contratos.

El [ejemplo de Neuquén en GraphDB](graphdb-neuquen.md) permite reproducir esta distinción con grafos nombrados, consultas y controles de inferencia.

Si el intercambio es IFC, el archivo transporta entidades y relaciones del modelo. La proyección RDF conserva los identificadores y el sentido de las relaciones que requiere cada caso. El [ejemplo BIM de chatex1](bim-ifc-geobim.md) prueba la diferencia entre contención principal y referencia espacial.

## Pruebas de extremo a extremo

| Prueba | Resultado esperado |
| --- | --- |
| WFS y otra distribución ofrecen el mismo objeto oficialmente identificado | Reconciliación por evidencia entre IDs y vigencia. Si solo hay igualdad de nombre o cercanía, se mantienen dos registros candidatos. |
| Dos fuentes devuelven altura en metros y centímetros con referencia documentada y mismo estadístico e intervalo | Conversión reproducible con unidad original, unidad destino y procedencia. |
| Dos mediciones usan el mismo nombre de campo y unidades, con cero de escala diferente o desconocido | El dato se conserva. La comparación absoluta se retiene hasta resolver la referencia. |
| Un WMS dibuja un área compartida por dos capas | La inspección visual se registra como tal. Una afirmación de área requiere un insumo apto para cálculo y parámetros reproducibles. |
| Un OWL, SHACL o GeoSPARQL devuelve un resultado distinto al esperado | Revisá si los datos, el perfil, la inferencia, el nombre del grafo o la operación del motor explican la discrepancia antes de publicar. |

Considerá acreditada la interoperabilidad **para la pregunta probada** cuando la lectura cumple el contrato técnico y los casos adversos demuestran que el mapeo conserva el significado exigido. Anotá alcance y revisión. Si cambia la fuente, el mapeo o el motor, repetí las pruebas afectadas.
