# Modelado y evidencia

[Volver a geo-cono](../SKILL.md) · [Fuentes](bibliografia.md#estándares-y-guías) · [Razonamiento geográfico](infraestructura-conocimiento.md#qué-aporta-el-razonamiento-geográfico) · [Evidencia de relaciones derivadas](calidad-relaciones.md#qué-guardar-por-relación) · [Contrato semántico](interoperabilidad.md#contrato-semántico)

## Índice

- [Modelo mínimo](#modelo-mínimo)
- [Identidad y correspondencias](#identidad-y-correspondencias)
- [Tres tiempos y evidencia](#tres-tiempos-y-evidencia)
- [Validación por capas](#validación-por-capas)

## Modelo mínimo

Si el problema requiere elegir o extender vocabulario, abrí el [inventario de geociencias](ontologias-geociencias.md) y la [guía de diseño y preguntas de competencia](diseno-ontologias.md#de-la-pregunta-a-las-pruebas). En el COG‑IDERA, revisá la diferencia entre la entrada del catálogo y la clase que tipa una instancia.

1. Escribí preguntas de competencia con respuestas esperadas. Incluí una pregunta que el conjunto de evidencia no pueda contestar. Modelá primero las clases y propiedades que cambian esas respuestas.
2. Dales IRI persistentes a las entidades publicadas y conservá los identificadores de los registros de origen con autoridad y espacio de nombres. Adoptá un vocabulario externo cuando su definición coincida con la granularidad, dominio y rango requeridos. Versioná mapeos, extensiones y formas junto a las consultas consumidoras.
3. Distinguí lugar, geometría, registro de catálogo, dataset, distribución y observación. Para una escuela puede haber entidad educativa, predio, sede y acceso peatonal con identificadores y geometrías diferentes. Un polígono cartográfico puede cambiar sin cambiar la identidad institucional. Una fusión administrativa puede requerir nuevas entidades con fechas.
4. Usá SOSA/SSN cuando debas conservar fenómeno, propiedad observada, procedimiento y resultado. En datos agregados fijá la combinación de dimensiones, unidad, denominador, universo y geografía de referencia. Un dato imputado o derivado conserva método y entrada.
5. Si una relación depende de revisión, fecha, confianza o método, modelala como una aserción identificable o publicala dentro de un grafo de revisión con metadatos suficientes. Un grafo nombrado permite seleccionar y empaquetar aserciones. Agregá PROV y metadatos de revisión en lugar de inferir autoría o veracidad del nombre del grafo.

Referencias de base en [RDF, SOSA, Data Cube y PROV](bibliografia.md#estándares-y-guías). El diseño modular por preguntas se apoya en [el tutorial de Shimizu, Hitzler y colaboradores](https://corescholar.libraries.wright.edu/cse/744/).

## Identidad y correspondencias

Tipá las jerarquías según su significado. La pertenencia administrativa, la inclusión de geometrías y la composición de un objeto pueden dar resultados distintos. Cuando un patrón combine varias de esas relaciones para reconocer una situación, registrá la regla y los hechos que la satisficieron. Probá un candidato con apariencia idéntica donde falte una de las relaciones. [Ejemplo de jerarquías en China](desarrollos-internacionales.md#china) · [Ejemplo de situaciones en Rusia](desarrollos-internacionales.md#rusia).

| Evidencia obtenida | Registro defendible | Control |
| --- | --- | --- |
| Identificador oficial con autoridad, tipo y vigencia compatibles | Referencia al registro o enlace de identidad según su alcance | Verificá reutilización de códigos, códigos no globales y subdivisiones históricas |
| Rótulo parecido, cercanía, inclusión geométrica o mismo centroide | Candidato a correspondencia con justificación | Incluí homónimos, edificios compartidos y centroides fuera de sus polígonos |
| Dos conceptos equivalentes en esquemas de conceptos | Mapeo SKOS según la definición del predicado | Revisá pérdida de significado, reflexividad o propagación por jerarquías |
| Evidencia sólida de que son el mismo individuo bajo el alcance acordado | Equivalencia OWL solo si sus consecuencias son aceptables | Probá propagación de tipos y propiedades y posibilidad de revertir la decisión |

Conservá resolución y fusiones como decisiones reversibles. Un candidato lleva registros comparados, criterios, evidencia a favor y en contra, versión, estado y responsable si hay revisión humana. Las coincidencias fonéticas y espaciales sirven para recuperar candidatos. El umbral de similitud se calibra con positivos y negativos de la zona. `owl:sameAs` expresa identidad de individuos en OWL. `skos:exactMatch` y `skos:closeMatch` describen mapeos entre conceptos y tienen semánticas propias. [OWL 2](https://www.w3.org/TR/owl2-syntax/) · [SKOS](https://www.w3.org/TR/skos-reference/).

## Tres tiempos y evidencia

| Campo | Qué describe | Ejemplo |
| --- | --- | --- |
| Vigencia o tiempo del fenómeno | Cuándo aplica o ocurrió el hecho | Corte informado para una franja horaria |
| Publicación o revisión de la fuente | Cuándo se emitió el parte o la edición | Hora de emisión de Vialidad, edición de capa |
| Captura o registro | Cuándo llegó al sistema | Ejecución de ingesta y fecha de observación local |

Guardá precisión temporal y zona horaria cuando sean conocidas. Si la fuente dice «durante agosto», conservá la resolución mensual y su significado de intervalo. Elegí explícitamente extremos y solapamiento en consultas, por ejemplo `[inicio, fin)` como convención interna. Un extremo desconocido, un intervalo abierto y una vigencia afirmada hasta una fecha son estados distintos.

Para cada afirmación sensible conservá fuente y localizador —página, fila, ID, consulta o distribución—, revisión del recurso, actividad de transformación, versión del método y agente responsable cuando conste. Podés usar `prov:wasDerivedFrom`, `prov:wasGeneratedBy` y `prov:used` según sus roles. Cuando haya documentos contradictorios, conservá las aserciones rivales y documentá adjudicación y ámbito de aplicación. La revisión actual de un grafo no debe reescribir lo que se conocía antes. [PROV-O](https://www.w3.org/TR/prov-o/) · [OWL-Time](https://www.w3.org/TR/owl-time/).

## Validación por capas

- **Contrato RDF.** SHACL Core para tipo de nodo, cardinalidad, rango, clase y valores permitidos. Decidí objetivos, severidad y política de publicación. Probá formas con datos que pasan y con errores representativos. Documentá alcance del grafo validado, inferencia y soporte si aplicás SHACL-SPARQL.
- **Geometría.** Verificá análisis de WKT/GeoJSON, familia de geometría, ejes, límites plausibles y validez topológica con un motor adecuado. Asegurá que una reparación no cambie silenciosamente qué objeto describe la geometría.
- **Semántica.** Buscá falsos vínculos mediante fixtures de homónimos, límites históricos, unidades incompatibles y relaciones transitivas no deseadas.
- **Producto.** Cada pregunta de competencia debe tener consulta y respuesta esperada, incluso un caso vacío válido y un caso indeterminado. En un endpoint RDF, fijá dataset, grafos nombrados, régimen de inferencia y motor. SHACL acredita conformidad de datos con formas. El respaldo probatorio requiere las fuentes y controles anteriores.
