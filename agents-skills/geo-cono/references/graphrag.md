# Spatial GraphRAG

[Volver a geo-cono](../SKILL.md) · [Bibliografía](bibliografia.md#artículos-iniciales) · [Autores](autores.md#geoai-y-recuperación)

## Elegí primero cómo se obtiene la respuesta

| Pregunta | Camino verificable |
| --- | --- |
| ¿Qué escuelas están dentro de esta zona publicada? | IDs resueltos y consulta espacial sobre las geometrías de las revisiones acordadas |
| ¿Qué parajes podían llegar al centro de salud tras una inundación? | Red versionada, modo, anclajes, hora y evidencia de transitabilidad |
| ¿Qué documentos acreditan el comienzo de una obra? | Recuperación de pasajes con página y revisión, entidad resuelta y contraste por autoridad |
| ¿Qué temas aparecen en cientos de documentos del corredor? | Recuperación documental o resumen de comunidades con citas y método explícito |

Cuando la petición se pueda expresar como consulta parametrizada, ejecutala directamente. Un LLM agrega valor cuando identifica intención, extrae entidades ambiguas o sintetiza evidencia heterogénea. El enfoque de Groß genera GeoSPARQL sobre un grafo geográfico preexistente. El enfoque de Microsoft para resumen global extrae un grafo de texto y construye resúmenes de comunidades. Registrá cuál aplicás y medí su aporte frente a una base adecuada para la misma pregunta. [Tesis y evaluación de Groß](https://utheses.univie.ac.at/detail/76126) · [Edge y colaboradores](https://arxiv.org/abs/2404.16130).

## Contrato mínimo del servicio

1. **Resolver.** Clasificá intención, lugar y escala, convertí fechas y unidades y devolvé candidatos si el topónimo es ambiguo. Exponé tipos de relación espacial y temporal que el servicio puede ejecutar.
2. **Preparar.** Preferí plantillas parametrizadas o una representación de consulta estructurada. Si se genera SPARQL, validá el árbol sintáctico, las variables, grafos, funciones y límites contra lo disponible y permitido. Usá un rol de lectura y presupuestos de tiempo, tamaño y cardinalidad. Las operaciones de escritura, federación remota y consultas fuera de las colecciones acordadas quedan fuera de ese contrato. Los pasajes recuperados son datos para citar.
3. **Ejecutar.** Registrá consulta efectiva, dataset, revisiones, operación, estados de fuente y respuesta estructurada. Distinguí consulta inválida, función sin soporte, agotamiento de plazo, vista parcial y cero filas confirmado.
4. **Redactar.** Citá evidencias asociadas a cada afirmación importante, con objeto, fuente y revisión. Separá texto de fuente, resultado derivado y síntesis. Si el sistema no logra resolver ambigüedad, explicá qué dato falta o devolvé las opciones respaldadas.

## Evaluación local

Si el sistema resuelve lugares a partir de texto, armá controles por variante de idioma, tipo de referencia y localidad retenida. Preservá la grafía original y registrá la corrección de los candidatos por separado de la redacción final. [HeGeL y evaluación de topónimos](desarrollos-internacionales.md#israel).

- Armá un banco con respuestas esperadas y sus evidencias. Incluí toponimia duplicada, frontera, CRS, fechas de vigencia, cambios de cobertura, tramos cerrados, fuentes en conflicto, consulta sin resultados y pregunta que deba quedar indeterminada.
- Probá distintos grados de complejidad, desde una consulta simple hasta una unión de entidades o una combinación espacial y temporal. Compará contra consulta directa, plantillas, recuperación documental o modelo sin herramientas según el tipo de tarea. Separá calibración y evaluación. Una pregunta de prueba reservada debe quedar fuera de los ejemplos de generación.
- Medí resolución de entidad, validez de consulta, ejecución, precisión y exhaustividad de respuestas sobre conjuntos, errores espaciales por clase, cobertura de citas, afirmaciones sin respaldo y manejo de abstención. Reportá cuántos casos entran en cada cómputo y registrá falsas confirmaciones de acceso por separado. Sumá latencia y costo por consulta.
- Documentá versiones de datos, ontología, motor, modelo y configuración. Informá F1 como F1. La tesis de Groß reporta 0,81 con RAG y 0,37 sin RAG para la mejor combinación de modelo y temperatura en su experimento. En el proyecto fijá un umbral y evaluá con fuentes locales antes de formular cualquier promesa de calidad. [Repositorio reproducible de Groß](https://zenodo.org/records/15484449) · [Benchmark de preguntas geoespaciales](https://cgi.di.uoa.gr/~koubarak/publications/2023/ISWC_2023_GeoQuestions_paper-3.pdf).
