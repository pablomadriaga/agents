# Para qué usar una ontología

[Diseñar y verificar ontologías geoespaciales](../../../../../vigente/references/diseno-ontologias.md)


Una ontología hace explícitas las clases, propiedades, relaciones y axiomas que varios usuarios o sistemas deben interpretar de forma compatible. La taxonomía organiza categorías. Un tesauro o esquema SKOS agrega etiquetas, relaciones entre conceptos y correspondencias. La base de datos conserva y permite operar sobre registros. RDF permite describir instancias y afirmaciones. Elegí las piezas según la pregunta y qué consumidores necesitan compartir el significado. [Capítulo de ontologías de CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html) · [Interoperabilidad](../../../../../vigente/references/interoperabilidad.md).

Aplicaciones de la lámina:

- **Interoperabilidad semántica.** Acordá significado y ámbito antes de cruzar campos u organismos. Conservá equivalencia, correspondencia parcial y ausencia de mapeo como estados diferentes.
- **Relaciones espaciales y territoriales.** Definí el sentido, dominio, rango y reversibilidad de cada relación. `contiene`, `limita con`, `atraviesa` y `pertenece a` necesitan definiciones distintas. Una frontera compartida puede requerir más que tocar en un punto. La pertenencia administrativa, la inclusión geométrica y la pertenencia a una cuenca se acreditan con evidencias propias.
- **Integración y reutilización.** Reutilizá clases y términos de origen cuando correspondan. Conservá objetos geográficos, observaciones ambientales, documentos, datos urbanos y catastro en sus ámbitos y escalas. Un mismo edificio puede vincular una parcela, un activo BIM, accesos y series de sensores con relaciones distintas.
- **Inferencia y consulta.** Derivá solo lo que sigue de los axiomas, premisas y régimen declarado. Usá SPARQL para recuperar hechos y relaciones, GeoSPARQL para predicados y funciones espaciales implementadas, y SHACL para conformidad de datos con shapes declaradas. Un campo ausente bajo el supuesto de mundo abierto deja la afirmación desconocida. Una regla de completitud local se formula como tal. 
- **Preguntas de competencia.** Convertí cada propósito en una pregunta verificable con entradas, resultados esperables y casos adversos. El modelo se puede ampliar cuando otra pregunta exige una distinción que todavía falta.

---

[Mapa](../../../../../MAPA.md) · doc.ca5d258c03ab41
