# Validación por capas

[Modelado y evidencia](../../../../../vigente/references/modelado.md)


- **Contrato RDF.** SHACL Core para tipo de nodo, cardinalidad, rango, clase y valores permitidos. Decidí objetivos, severidad y política de publicación. Probá formas con datos que pasan y con errores representativos. Documentá alcance del grafo validado, inferencia y soporte si aplicás SHACL-SPARQL.
- **Geometría.** Verificá análisis de WKT/GeoJSON, familia de geometría, ejes, límites plausibles y validez topológica con un motor adecuado. Asegurá que una reparación no cambie silenciosamente qué objeto describe la geometría.
- **Semántica.** Buscá falsos vínculos mediante fixtures de homónimos, límites históricos, unidades incompatibles y relaciones transitivas no deseadas.
- **Producto.** Cada pregunta de competencia debe tener consulta y respuesta esperada, incluso un caso vacío válido y un caso indeterminado. En un endpoint RDF, fijá dataset, grafos nombrados, régimen de inferencia y motor. SHACL acredita conformidad de datos con formas. El respaldo probatorio requiere las fuentes y controles anteriores.

---

[Mapa](../../../../../MAPA.md) · doc.3fe78d7c1d7833
