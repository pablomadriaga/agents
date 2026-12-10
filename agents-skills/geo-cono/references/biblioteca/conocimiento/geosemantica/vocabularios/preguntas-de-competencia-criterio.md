# Seleccionar una ontología territorial por preguntas de competencia

Usá esta ficha para intercambiar conceptos o incorporar inferencias cuando el significado de las fuentes y reglas tiene consecuencias para la consulta. Definí un caso de uso, la autoridad por término, las revisiones de entrada y una posibilidad de refutar el mapeo.

## Procedimiento

1. Escribí una pregunta de competencia con sujetos, relaciones, criterios y salida esperada. Prepará un ejemplo que debería responder y otro similar que deba quedar fuera. Identificá en cada caso qué parte viene afirmada por la fuente y qué parte debe calcularse o inferirse.
2. Elegí vocabulario por responsabilidad. Para objetos, geometrías y relaciones espaciales considerá GeoSPARQL. Para observaciones y sensores, SOSA/SSN. Para linaje, PROV-O. Para catálogos, DCAT. Para tiempo o dominios hidrográficos y geológicos, relevá el perfil pertinente. Registrá IRI, edición, definición y autoridad de cada término efectivamente usado.
3. Definí mapeos con alcance, vigencia, cardinalidad y evidencia. Una asociación más amplia o más estrecha requiere una relación acorde. Acreditá identidad antes de fusionar IRIs. El uso de términos de un vocabulario y la importación de sus axiomas tienen efectos distintos. Evaluá el efecto de los axiomas en el perfil elegido.
4. Ejecutá la consulta de competencia sobre datos y revisiones controlados. Contrastá grafos explícitos e inferencia. Usá formas SHACL con casos que alcancen efectivamente las clases objetivo para validar condiciones operativas. Registrá por separado validez de datos, consistencia ontológica y corrección de la relación espacial.

## Control y resultado

Dos cauces con el mismo nombre y geografías distintas permanecen como entidades candidatas independientes. Una observación de nivel necesita objeto observado, propiedad, unidad y referencia de medición. Si los atributos quedan fuera de cobertura, dejá documentada la limitación y qué parte de la pregunta puede resolverse. Entregá tabla término, IRI, papel, versión, origen, política de mapeo y pruebas ejecutadas.

[Ontologías de geociencias](../../../../vigente/references/ontologias-geociencias.md) · [Diseño de ontologías](../../../../vigente/references/diseno-ontologias.md) · [Interoperabilidad](../../../../vigente/references/interoperabilidad.md)

## Fuentes y rutas relacionadas

[ontologias-geociencias.md](../../../../vigente/references/ontologias-geociencias.md) · [diseno-ontologias.md](../../../../vigente/references/diseno-ontologias.md) · [interoperabilidad.md](../../../../vigente/references/interoperabilidad.md) · Complementa [geo.modelado.geosparql](../consultas/geosparql-criterio.md)

## Decisiones relacionadas

- [¿Es la misma estación después de cambiar el sensor?](../vigencia.md)
- [Elegir y alinear ontologías por pregunta de competencia](vocabulario.md)

---

[Mapa](../../../../MAPA.md) · geo.modelado.ontologias
