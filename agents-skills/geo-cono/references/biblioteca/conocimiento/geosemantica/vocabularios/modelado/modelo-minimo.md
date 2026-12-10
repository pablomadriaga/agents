# Modelo mínimo

[Modelado y evidencia](../../../../../vigente/references/modelado.md)


Si el problema requiere elegir o extender vocabulario, abrí el [inventario de geociencias](../../../../../vigente/references/ontologias-geociencias.md) y la [guía de diseño y preguntas de competencia](../diseno-ontologias/de-la-pregunta-a-las-pruebas.md). En el COG‑IDERA, revisá la diferencia entre la entrada del catálogo y la clase que tipa una instancia.

1. Escribí preguntas de competencia con respuestas esperadas. Incluí una pregunta que el conjunto de evidencia no pueda contestar. Modelá primero las clases y propiedades que cambian esas respuestas.
2. Dales IRI persistentes a las entidades publicadas y conservá los identificadores de los registros de origen con autoridad y espacio de nombres. Adoptá un vocabulario externo cuando su definición coincida con la granularidad, dominio y rango requeridos. Versioná mapeos, extensiones y formas junto a las consultas consumidoras.
3. Distinguí lugar, geometría, registro de catálogo, dataset, distribución y observación. Para una escuela puede haber entidad educativa, predio, sede y acceso peatonal con identificadores y geometrías diferentes. Un polígono cartográfico puede cambiar sin cambiar la identidad institucional. Una fusión administrativa puede requerir nuevas entidades con fechas.
4. Usá SOSA/SSN cuando debas conservar fenómeno, propiedad observada, procedimiento y resultado. En datos agregados fijá la combinación de dimensiones, unidad, denominador, universo y geografía de referencia. Un dato imputado o derivado conserva método y entrada.
5. Si una relación depende de revisión, fecha, confianza o método, modelala como una aserción identificable o publicala dentro de un grafo de revisión con metadatos suficientes. Un grafo nombrado permite seleccionar y empaquetar aserciones. Agregá PROV y metadatos de revisión en lugar de inferir autoría o veracidad del nombre del grafo.

Referencias de base en [RDF, SOSA, Data Cube y PROV](../../../../../vigente/references/bibliografia.md#estándares-y-guías). El diseño modular por preguntas se apoya en [el tutorial de Shimizu, Hitzler y colaboradores](https://corescholar.libraries.wright.edu/cse/744/).

---

[Mapa](../../../../../MAPA.md) · doc.2b95e999524eeb
