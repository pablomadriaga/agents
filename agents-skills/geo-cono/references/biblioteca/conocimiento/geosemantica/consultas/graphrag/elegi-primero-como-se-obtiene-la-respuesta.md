# Elegí primero cómo se obtiene la respuesta

[Spatial GraphRAG](../../../../../vigente/references/graphrag.md)


| Pregunta | Camino verificable |
| --- | --- |
| ¿Qué escuelas están dentro de esta zona publicada? | IDs resueltos y consulta espacial sobre las geometrías de las revisiones acordadas |
| ¿Qué parajes podían llegar al centro de salud tras una inundación? | Red versionada, modo, anclajes, hora y evidencia de transitabilidad |
| ¿Qué documentos acreditan el comienzo de una obra? | Recuperación de pasajes con página y revisión, entidad resuelta y contraste por autoridad |
| ¿Qué temas aparecen en cientos de documentos del corredor? | Recuperación documental o resumen de comunidades con citas y método explícito |

Cuando la petición se pueda expresar como consulta parametrizada, ejecutala directamente. Un LLM agrega valor cuando identifica intención, extrae entidades ambiguas o sintetiza evidencia heterogénea. El enfoque de Groß genera GeoSPARQL sobre un grafo geográfico preexistente. El enfoque de Microsoft para resumen global extrae un grafo de texto y construye resúmenes de comunidades. Registrá cuál aplicás y medí su aporte frente a una base adecuada para la misma pregunta. [Tesis y evaluación de Groß](https://utheses.univie.ac.at/detail/76126) · [Edge y colaboradores](https://arxiv.org/abs/2404.16130).

---

[Mapa](../../../../../MAPA.md) · doc.2be442ecd24f31
