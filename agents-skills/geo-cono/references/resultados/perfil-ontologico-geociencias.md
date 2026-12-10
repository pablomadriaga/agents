# Perfil ontológico de geociencias de Cruz del Eje

El perfil 1.0.0 fija qué puede responder el grafo con la evidencia existente. Las entidades conservan sus URI de dominio. Cada publicación usa seis grafos nombrados con una revisión común. El Atlas y el geocatálogo consumen la revisión seleccionada, y las consultas de GraphDB indican explícitamente sus grafos en las cláusulas `GRAPH`. Las consultas sin revisión pueden reunir afirmaciones de distintas versiones.

| Recurso | Qué significa en el Observatorio | Evidencia para usarlo |
| --- | --- | --- |
| SWEET | Fenómenos como precipitación, escorrentía e infiltración. | Cada correspondencia tiene URI, definición y versión del módulo. La existencia del concepto permite buscarlo. Una afirmación sobre el fenómeno en Cruz del Eje requiere evidencia territorial propia. [ESIP SWEET](https://esipfed.github.io/sweet/) |
| ENVO | Ambientes correspondientes a clases de la leyenda IDECOR. | Cada mapeo mantiene la clase y edición originales, la dirección y precisión de la relación SKOS y su justificación. Una clase de cobertura por sí sola deja pendiente el hábitat de una especie. [ENVO](https://obofoundry.org/ontology/envo.html) · [SKOS](https://www.w3.org/TR/skos-reference/#mapping) |
| SOSA/SSN | Objeto observado, variable, procedimiento, tiempo y resultado. La estación, el sensor y la muestra tienen identidad propia. | El tipo de resultado declara si es una lectura, una media diaria, una climatología, una estimación satelital o una media de campaña. Se identifica el instrumento, muestra o lugar a la precisión que acredita la fuente. [SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) |
| OWL-Time | Fecha del hecho, publicación, registro y vigencia como relaciones diferentes. | Se conserva la precisión documental y cada extremo conocido. Un intervalo completo de vigencia incluye su inicio y excluye su fin. La consulta histórica exige ambos extremos para confirmar vigencia. [OWL-Time](https://www.w3.org/TR/owl-time/) |
| ChEBI | Sustancia a la que se refiere una variable o un documento. | Una concentración requiere resultado, unidad, medio y método. Cuando la fuente lo acredita, se agrega la muestra con fecha y lugar. El hallazgo sobre sulfatos en CE2 conserva su alcance documental. [ChEBI](https://www.ebi.ac.uk/chebi/) |
| PATO | Cualidad que se observa o menciona, como color. | El tipo de cualidad y el estado observado se registran por separado. Una evaluación de color requiere muestra u objeto, método y criterio. [PATO](https://obofoundry.org/ontology/pato.html) |
| BFO | Distinción entre edificio físico, proceso constructivo y rol ejercido por una organización. | Un rol se vincula a su titular y al contrato que lo acredita. La fecha documentada del contrato y el período efectivo de ejercicio son campos distintos. [BFO](https://bfo-ontology.github.io/) |
| GeoSciML | Referencia para interpretar unidades y estructuras geológicas. | Geometría, escala, leyenda y revisión provienen del mapa. Un contacto derivado conserva sus dos unidades, el método y la fuente. Su existencia se sostiene a la escala de la cartografía utilizada. [GeoSciML](https://www.ogc.org/standards/geosciml/) |
| Geological Timescale | Identificador ICS para cada término de edad que la fuente permite interpretar. | Se retienen la etiqueta de origen, el campo que indica el extremo y la versión archivada de ICS. Una edad indeterminada conserva el texto original. [ICS](https://stratigraphy.org/chart/) |
| HY_Features | Distinción entre área de drenaje, tramo, cuerpo de agua, conectividad y objeto observado. | `intersectaCuenca` requiere longitud positiva en la intersección. `fluyeA` exige el sucesor `NEXT_DOWN` de la misma red. `observaCuerpoDeAgua` requiere una fuente que documente el cuerpo observado. [HY_Features](https://docs.ogc.org/is/14-111r6/14-111r6.html) |
| GCMD Keywords | Clasificación temática de los registros del catálogo. | UUID y edición del vocabulario. El término sirve para descubrir recursos, incluida documentación que todavía carece de observaciones individuales. [NASA GCMD](https://gcmd.earthdata.nasa.gov/kms/concepts/concept_scheme/sciencekeywords) |
| NERC P01 y P06 | Identificadores separados para parámetro y unidad. | P01 conserva el medio y método según el término elegido. P06 conserva la unidad en la escala publicada. Dos parámetros en mg/L siguen teniendo identidades propias. [P01](https://vocab.nerc.ac.uk/collection/P01/current/) · [P06](https://vocab.nerc.ac.uk/collection/P06/current/) |
| SeaDataNet L20 | Indicador de calidad que declara la fuente para el valor individual. | Se conserva el esquema y código original. El 9 tiene el sentido de valor ausente en ese esquema. Un resultado excluido por el procesamiento guarda esa decisión local por separado. [L20](https://vocab.nerc.ac.uk/collection/L20/current/) · [Código 9](https://vocab.nerc.ac.uk/collection/L20/current/9/) |
| CF Standard Names | Nombre físico de la variable y unidad canónica convertible. | La conversión conserva unidad original, período y agregación. La tasa de precipitación y el total acumulado requieren procedimientos distintos. [Tabla CF](https://cfconventions.org/Data/cf-standard-names/current/build/cf-standard-name-table.html) |

IDERA orienta la clasificación territorial. GeoSPARQL permite comprobar relaciones geométricas. La geometría calculada conserva el CRS con sus ejes y revisión. Cada afirmación derivada mantiene fuente y método. PROV-O permite seguir las revisiones y SHACL valida las condiciones del perfil local. [IDERA](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf) · [GeoSPARQL](https://www.ogc.org/standard/geosparql/) · [PROV-O](https://www.w3.org/TR/prov-o/) · [SHACL](https://www.w3.org/TR/shacl/)

## Qué prueba la primera migración

| Pregunta del departamento | Resultado exigido |
| --- | --- |
| ¿Qué pasó con el NDVI del 4/11/2017 en el Parador Río Yuspe y Casas Nuevas? | Los dos registros conservan escena, fecha, área y fuente. El estado indica exclusión por máscara. |
| ¿Qué publicó la campaña de agosto de 2017 sobre oxígeno disuelto? | La consulta conserva 23,11 %, la referencia y la nota sobre la figura en mg/L. La columna de media disponible queda vacía para ese parámetro. [Artículo, p. 352](https://sedici.unlp.edu.ar/bitstream/handle/10915/77756/Documento_completo.pdf-PDFA.pdf?sequence=1#page=3) |
| ¿Qué conexiones acreditan el escurrimiento aguas abajo? | Se consulta la red dirigida por sus identificadores. Una conexión entre extremos coincidentes o una asignación a cuenca mantiene su propio significado. |
| ¿Qué se sabía el 29 y el 30 de junio de 2022 en el km 191 de la RN 38? | Se conserva la publicación del aviso, el registro posterior y el estado de vigencia por confirmar. Si la fuente documenta un solo extremo, el grafo conserva esa fecha con su precisión. |

## Reproducir y cotejar

El publicador usa una captura existente. El modo `--migrar-desde` coteja los grafos con la revisión archivada, incluidos sus identificadores, valores reportados, cartografía y fuentes. La huella de la nueva revisión incluye las definiciones y reglas que aplica. Cada grafo nuevo referencia su predecesor mediante `prov:wasRevisionOf`.

Estos comandos se ejecutan desde la raíz del repositorio.

```powershell
python -B -m unittest discover -s portales-publicos -p test_geociencias.py
python -B portales-publicos/publicar_geociencias.py portales-publicos/output/geociencias/capturas/895f32d9efbb9915eac14258 --migrar-desde e11e2c4f28f952d4522b83b8
```

La revisión preparada contiene sus consultas SPARQL y su informe de cotejo. Con `--cargar` y un `--repositorio` por destino, el publicador verifica cada grafo y sus consultas en GraphDB antes de seleccionar la revisión para el Atlas. Los resultados históricos quedan disponibles en sus propios grafos nombrados y en el archivo de revisiones.

---

[Mapa](../MAPA.md) · doc.ea179fdf93cde7
