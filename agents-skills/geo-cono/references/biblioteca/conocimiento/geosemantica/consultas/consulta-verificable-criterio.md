# Responder con Spatial GraphRAG y evidencia trazable

Usá esta ficha si el pedido en lenguaje natural combina referencias geográficas, registros y documentos. Elegí entre consulta geoespacial parametrizada, búsqueda documental y recuperación por grafo según la evidencia que exige la afirmación.

## Procedimiento

1. Traducí el pedido a intención, entidad, período, relación y medida. Resolvé identidades y topónimos con candidatos y criterio territorial. Conservá sin resolver los empates que cambian la respuesta y las interpretaciones que requieren la elección del usuario.
2. Para una pregunta espacial concreta, elegí una plantilla parametrizada y fijá las revisiones de las geometrías. Para documentos, recuperá pasaje, página y versión y vinculalos a la entidad. Si se genera SPARQL, validá sintaxis, variables, grafos, funciones y límites según el servicio. Usá un rol de lectura y una lista permitida de operaciones y colecciones.
3. Ejecutá el cálculo o recuperación y guardá consulta, revisiones, registros recuperados, cobertura, conteo y estado de ejecución. Un plazo vencido, una vista parcial y un conjunto vacío tienen efectos diferentes sobre la respuesta.
4. Redactá cada afirmación importante con su registro, pasaje o derivado localizable. Distinguí declaración de fuente, resultado calculado e inferencia. Si hay conflicto de fuentes, acreditá la autoridad por atributo y período.

## Control y resultado

Probá un topónimo homónimo, un pasaje que menciona una obra en una comuna homónima, una consulta dentro de un borde y otra sin datos para el período. La prueba conserva entidad, evidencia y estado, aunque la respuesta deba quedar indeterminada. Para medir el aporte de la recuperación por grafo, compará con consulta directa o recuperación documental con el mismo corpus. Medí resolución por entidad, exactitud del conjunto, citas ausentes y abstenciones correctas.

[Spatial GraphRAG](../../../../vigente/references/graphrag.md) · [Modelado y evidencia](../../../../vigente/references/modelado.md) · [Ontologías y preguntas de competencia](../../../../vigente/references/diseno-ontologias.md)

## Fuentes y rutas relacionadas

[graphrag.md](../../../../vigente/references/graphrag.md) · [modelado.md](../../../../vigente/references/modelado.md) · [diseno-ontologias.md](../../../../vigente/references/diseno-ontologias.md) · Complementa [geo.modelado.geosparql](geosparql-criterio.md) · Complementa [geo.modelado.ontologias](../vocabularios/preguntas-de-competencia-criterio.md)

## Decisiones relacionadas

- [GraphRAG espacial con respuesta verificable](recuperacion.md)

---

[Mapa](../../../../MAPA.md) · geo.evidencia.graphrag
