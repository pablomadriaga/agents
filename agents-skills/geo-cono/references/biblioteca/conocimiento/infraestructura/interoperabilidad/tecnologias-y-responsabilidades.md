# Tecnologías y responsabilidades

[Interoperabilidad técnica y semántica](../../../../vigente/references/interoperabilidad.md)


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

El [ejemplo de Neuquén en GraphDB](../../../../vigente/references/graphdb-neuquen.md) permite reproducir esta distinción con grafos nombrados, consultas y controles de inferencia.

Si el intercambio es IFC, el archivo transporta entidades y relaciones del modelo. La proyección RDF conserva los identificadores y el sentido de las relaciones que requiere cada caso. El [ejemplo BIM de chatex1](../../../../vigente/references/bim-ifc-geobim.md) prueba la diferencia entre contención principal y referencia espacial.

---

[Mapa](../../../../MAPA.md) · doc.276fe1300ce1d8
