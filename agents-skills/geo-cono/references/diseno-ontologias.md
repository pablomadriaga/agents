# Diseñar y verificar ontologías geoespaciales

[Volver a geo-cono](../SKILL.md) · [Inventario de geociencias](ontologias-geociencias.md) · [Preguntas y casos de aplicación](casos.md#qué-cursos-de-agua-están-próximos-a-neuquén) · [Ejemplo ejecutado en GraphDB](graphdb-neuquen.md)

## Índice

- [Para qué usar una ontología](#para-qué-usar-una-ontología)
- [De la pregunta a las pruebas](#de-la-pregunta-a-las-pruebas)
- [Usar el Catálogo de Objetos Geográficos de IDERA](#usar-el-catálogo-de-objetos-geográficos-de-idera)
- [Combinar semántica formal, textual y aprendida](#combinar-semántica-formal-textual-y-aprendida)
- [Lecturas de referencia](#lecturas-de-referencia)

## Para qué usar una ontología

Una ontología hace explícitas las clases, propiedades, relaciones y axiomas que varios usuarios o sistemas deben interpretar de forma compatible. La taxonomía organiza categorías. Un tesauro o esquema SKOS agrega etiquetas, relaciones entre conceptos y correspondencias. La base de datos conserva y permite operar sobre registros. RDF permite describir instancias y afirmaciones. Elegí las piezas según la pregunta y qué consumidores necesitan compartir el significado. [Capítulo de ontologías de CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html) · [Interoperabilidad](interoperabilidad.md).

Aplicaciones de la lámina:

- **Interoperabilidad semántica.** Acordá significado y ámbito antes de cruzar campos u organismos. Conservá equivalencia, correspondencia parcial y ausencia de mapeo como estados diferentes.
- **Relaciones espaciales y territoriales.** Definí el sentido, dominio, rango y reversibilidad de cada relación. `contiene`, `limita con`, `atraviesa` y `pertenece a` necesitan definiciones distintas. Una frontera compartida puede requerir más que tocar en un punto. La pertenencia administrativa, la inclusión geométrica y la pertenencia a una cuenca se acreditan con evidencias propias.
- **Integración y reutilización.** Reutilizá clases y términos de origen cuando correspondan. Conservá objetos geográficos, observaciones ambientales, documentos, datos urbanos y catastro en sus ámbitos y escalas. Un mismo edificio puede vincular una parcela, un activo BIM, accesos y series de sensores con relaciones distintas.
- **Inferencia y consulta.** Derivá solo lo que sigue de los axiomas, premisas y régimen declarado. Usá SPARQL para recuperar hechos y relaciones, GeoSPARQL para predicados y funciones espaciales implementadas, y SHACL para conformidad de datos con shapes declaradas. Un campo ausente bajo el supuesto de mundo abierto deja la afirmación desconocida. Una regla de completitud local se formula como tal. 
- **Preguntas de competencia.** Convertí cada propósito en una pregunta verificable con entradas, resultados esperables y casos adversos. El modelo se puede ampliar cuando otra pregunta exige una distinción que todavía falta.

## De la pregunta a las pruebas

1. **Formulá preguntas de competencia.** Acordá clase de entidad, territorio, fecha, unidad, escala y exclusiones. Para «¿qué cursos de agua están próximos a la ciudad de Neuquén?», fijá qué geometría representa la ciudad y los cauces, qué distancia cuenta como proximidad y qué hacer con datos ausentes. En el tutorial de IDERA, la consulta de recursos relacionados en GeoNames recupera candidatos con esa relación registrada. Para aplicar un umbral, usá geometrías y un cálculo de distancia acordes a la pregunta. [Caso de Neuquén en CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html).
2. **Construí un modelo mínimo.** Diferenciá clases, individuos, atributos, relaciones, observaciones y geometrías. Decidí qué propiedades son inversas, simétricas o transitivas según su definición y evidencia. Por ejemplo, una relación de desembocadura directa no se propaga por toda la red. Si necesitás alcance aguas abajo, calculá un recorrido dirigido y documentá el predicado derivado.
3. **Reutilizá por significado.** Leé definiciones y axiomas, versiones, dependencias y licencias. Seleccioná términos de los módulos que la pregunta necesita. Registrá correspondencias sin forzar equivalencia. Probá la propagación de `owl:sameAs`, dominios y rangos antes de habilitarla. [Inventario de geociencias](ontologias-geociencias.md) · [Modelado modular](https://corescholar.libraries.wright.edu/cse/744/).
4. **Prepará ejemplares RDF y pruebas.** Versioná datos, esquema, formas, reglas y consultas con entradas que identifiquen la revisión. Validá atributos y geometrías que exija el uso. Ejecutá la consulta con un caso positivo, uno negativo y uno indeterminado. Cuando una inferencia sea parte del producto, probala con y sin el axioma y en el motor de destino.
5. **Publicá para revisión.** Usá IRI persistentes y documentación navegable. Incluí definiciones, ejemplos, cambios, responsables y recurso descargable. Guardá la procedencia de equivalencias, inferencias y mapeos. Si usás WIDOCO para documentar, comprobá que quien consume el vocabulario también pueda recuperar la revisión RDF y encontrar las pruebas.

### Preguntas que distinguen geometría y significado

| Pregunta | Evidencia y control adverso |
| --- | --- |
| ¿Un camino atraviesa una zona protegida? | Cruce calculado con geometrías fechadas y una definición que distinga atravesar de tocar el perímetro. Probá un segmento tangente. |
| ¿El cauce es límite de dos jurisdicciones? | Instrumento o fuente competente que documente ese papel. Probá dos polígonos contiguos cuyo límite pasa cerca del cauce sin seguirlo. |
| ¿Una observación pertenece a una cuenca? | Ubicación representativa, vigencia, geometría y predicado acordado. Probá una estación sobre el borde y una ubicación sin precisión suficiente. |
| ¿Dos organismos describen el mismo objeto? | Evidencia entre identificadores, tipo, alcance y vigencia. Probá un homónimo y una geometría compartida por objetos distintos. |

## Usar el Catálogo de Objetos Geográficos de IDERA

La [documentación de Luis Reynoso](https://opendata.fi.uncoma.edu.ar/IDERA/ontologia_COG-IDERA.html) presenta la representación del COG de IDERA **V2.2**. El [RDF publicado](https://cdg-idera.github.io/ontologias/catalogo-objetos/catalogo-idera.ttl) declara `owl:versionInfo "2.2"`. El catálogo conserva su organización y códigos y publica componentes implementables para datos de instancia. El [repositorio del grupo CDG‑IDERA](https://github.com/cdg-idera/ontologias) enlaza documentación, formas y ejemplos.

- **Distinguí los recursos del catálogo de las clases para instancias.** En el ejemplo documentado, la entrada `…/og/110101` se vincula mediante `idera:defineClaseImplementable` a `…/feature/110101`. El recorrido organizativo por clase, subclase, objeto, atributo y dominio se representa con propiedades del catálogo. Consultá ese recorrido y la jerarquía OWL como relaciones distintas.
- **Alineá los campos de la capa.** Usá las propiedades implementables cuando resulten adecuadas o conservá nombres locales y registrá `idera:correspondeAtributo` conforme al modelo publicado. Confirmá tipo de dato, dominio, geometría y revisión. Una coincidencia de rótulo queda sujeta a la definición y al esquema del publicador.
- **Verificá IRI y revisión.** La página navegable puede usar una URL con barra final. Copiá el IRI exacto que aparece en el RDF para generar triples o consultas. Guardá `owl:versionIRI`, captura y evidencia del mapeo. [Ejemplos del COG](https://github.com/cdg-idera/ontologias/tree/main/catalogo-objetos/ejemplos) · [Documentación navegable](https://cdg-idera.github.io/ontologias/catalogo-objetos/docs/).

## Combinar semántica formal, textual y aprendida

La [Geosemántica de CDG‑IDERA](https://cdg-idera.github.io/geosemantica/Geosemantica.html) describe tres vías complementarias. La formal emplea conceptos, vocabularios y axiomas explícitos. La textual recupera menciones y relaciones de documentos. La estadística usa similitud y patrones aprendidos. Guardá cómo se obtuvo cada resultado y el criterio para promoverlo a una relación respaldada.

- Para una mención de un río en un documento, conservá texto, localizador y candidatos a identificador. Para un candidato encontrado mediante embeddings, guardá modelo, escala, período, métrica y fuente. Un puntaje alto ayuda a recuperar ejemplos. La identificación o clasificación se acredita con otras evidencias, pruebas locales o revisión humana según el riesgo. [Capítulo de embeddings](https://cdg-idera.github.io/geosemantica/embeddings.html).
- Para validar un producto derivado, elegí observaciones de referencia adecuadas y compará resolución, tiempo, variable y dominio. El estudio de precipitación del Bermejo contrasta productos de GEE con registros de estaciones. Su práctica transferible es diseñar un contraste antes de usar el producto como evidencia de un fenómeno local. [Capítulo de precipitación del Bermejo](https://cdg-idera.github.io/geosemantica/capRioBermejo.html).
- Para combinar un edificio, un barrio y una cuenca, preservá los modelos y las escalas de cada disciplina. Vinculalos mediante preguntas comunes, correspondencias y evidencias. [De las torres de Babel a la construcción colectiva del conocimiento geoespacial](https://cdg-idera.github.io/geosemantica/TorresDeBabelAlCG.html) · [Evolución de IDE a GKI](infraestructura-conocimiento.md#cómo-se-complementan-la-ide-y-la-gki).

## Lecturas de referencia

| Autoría o equipo | Qué aporta al trabajo |
| --- | --- |
| **Luis Reynoso, UNCo y CDG‑IDERA** | Trabajar con un ejemplo concreto, IRI navegables, RDF, consultas y formas sobre el catálogo. Su documentación permite revisar por separado el objeto catalogado y la clase que puede usar una capa. [Ontología COG‑IDERA](https://opendata.fi.uncoma.edu.ar/IDERA/ontologia_COG-IDERA.html) · [GeoAI.earth](https://geoai.earth/) |
| **Natalya F. Noy y Deborah L. McGuinness** | Empezar por alcance y preguntas de competencia e iterar sobre clases, propiedades e instancias. Revisar qué ontologías existentes podrían reutilizarse. [Ontology Development 101, Stanford](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) |
| **Cogan Shimizu, Pascal Hitzler y colaboradores** | Modelar por módulos y probar cómo componerlos a partir de las preguntas de uso. Un patrón sirve si su semántica y relaciones responden al caso concreto. [Modular Ontology Modeling](https://corescholar.libraries.wright.edu/cse/744/) |
| **Rob G. Raskin y Michael J. Pan** | Organizar conceptos de ciencias de la Tierra para integración semántica. La publicación inicial SWEET y sus módulos actuales permiten revisar el significado y la evolución de los términos. [Trabajo original](https://www.sciencedirect.com/science/article/pii/S0098300405001020) · [ESIP SWEET](https://esipfed.github.io/sweet/) |
| **Pier Luigi Buttigieg y colaboradores** | Precisar en qué ambiente ocurrió una observación o de dónde se tomó una muestra. Seleccionar términos según el aspecto ambiental representado. [Artículo ENVO](https://pmc.ncbi.nlm.nih.gov/articles/PMC3904460/) · [Proyecto ENVO](https://github.com/environmentontology/envo) |
| **Simon J. D. Cox y Stephen M. Richard** | Modelar y publicar unidades de tiempo geológico con relaciones y referencias explícitas. Conservar la edición de la escala y su representación digital. [Modelo formal y autoría](https://pubs.geoscienceworld.org/gsa/geosphere/article/1/3/119/31109/A-formal-model-for-the-geologic-time-scale-and) · [ICS](https://stratigraphy.org/pages/models/gts.html) |
| **Deborah McGuinness, Peter Fox y colaboradores** | Usar semántica para descubrir y combinar observaciones según sus instrumentos, parámetros y contexto científico. Verificar la mediación con preguntas reales. [Virtual Solar‑Terrestrial Observatory](https://cdn.aaai.org/AAAI/2007/AAAI07-279.pdf) |
| **Geoscience Australia y Ordnance Survey** | Revisar cómo organismos geográficos publican entidades y nombres con IRI y reutilizan vocabularios. Sus casos sirven para comparar registros de referencia con las relaciones que necesita el usuario de la capa. [Place Names Ontology](https://geoscienceaustralia.github.io/Placenames-Ontology/placenames.html) · [Caso de Ordnance Survey](https://www.w3.org/2001/sw/sweo/public/UseCases/OrdSurvey/) |
