# Evaluación local

[Spatial GraphRAG](../../../../../vigente/references/graphrag.md)


Si el sistema resuelve lugares a partir de texto, armá controles por variante de idioma, tipo de referencia y localidad retenida. Preservá la grafía original y registrá la corrección de los candidatos por separado de la redacción final. [HeGeL y evaluación de topónimos](../../../../territorio/fuentes/autoridades/desarrollos-internacionales/donde-buscar-una-practica.md#israel).

- Armá un banco con respuestas esperadas y sus evidencias. Incluí toponimia duplicada, frontera, CRS, fechas de vigencia, cambios de cobertura, tramos cerrados, fuentes en conflicto, consulta sin resultados y pregunta que deba quedar indeterminada.
- Probá distintos grados de complejidad, desde una consulta simple hasta una unión de entidades o una combinación espacial y temporal. Compará contra consulta directa, plantillas, recuperación documental o modelo sin herramientas según el tipo de tarea. Separá calibración y evaluación. Una pregunta de prueba reservada debe quedar fuera de los ejemplos de generación.
- Medí resolución de entidad, validez de consulta, ejecución, precisión y exhaustividad de respuestas sobre conjuntos, errores espaciales por clase, cobertura de citas, afirmaciones sin respaldo y manejo de abstención. Reportá cuántos casos entran en cada cómputo y registrá falsas confirmaciones de acceso por separado. Sumá latencia y costo por consulta.
- Documentá versiones de datos, ontología, motor, modelo y configuración. Informá F1 como F1. La tesis de Groß reporta 0,81 con RAG y 0,37 sin RAG para la mejor combinación de modelo y temperatura en su experimento. En el proyecto fijá un umbral y evaluá con fuentes locales antes de formular cualquier promesa de calidad. [Repositorio reproducible de Groß](https://zenodo.org/records/15484449) · [Benchmark de preguntas geoespaciales](https://cgi.di.uoa.gr/~koubarak/publications/2023/ISWC_2023_GeoQuestions_paper-3.pdf).

---

[Mapa](../../../../../MAPA.md) · doc.a5c335353265cd
