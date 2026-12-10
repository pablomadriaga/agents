# Comprobación, linaje y reprocesamiento

[Observatory Evolution](../../../../operacion/observatory-evolution.md)


- **Localizá la primera diferencia.** Compará captura con captura usando el mismo lector y compará lectores sobre la misma captura. Para una definición nueva usá un período puente común. Clasificá diferencia observada, atribución y certeza. Si dos mecanismos son compatibles, declaralo y registrá la próxima observación discriminante.
- **Medí cobertura e identidad.** Separá elegibles, observables, capturados e interpretables por estrato. Compará membresía y valores, aunque el total sea idéntico. Para compromisos dependientes de datos faltantes, explicá supuestos MCAR, MAR o MNAR y usá sensibilidad o cotas de identificación cuando corresponda. Para revisar una afirmación causal, fijá unidad, asignación, efecto, soporte y posibles causas comunes. Usá controles negativos o sensibilidad si el diseño lo sostiene.
- **Fijá tiempos y progreso.** Conservá cuándo ocurrió el hecho, cuándo se publicó, observó, aceptó y sustituyó, con tiempo de vigencia y cortes comparables. Documentá eventos tardíos, retiradas, cursores, reintentos, cobertura e idempotencia. Un duplicado representa identidad repetida bajo el contrato. Una baja requiere señal explícita o reconciliación completa. Compará el resultado incremental con el recálculo del mismo corte desde originales.
- **Confirmá el impacto.** Recorré dependencias por fuente, campo, clave, partición y método hasta tablas, hallazgos y publicaciones. Separá consumidores potenciales de cambios confirmados. Si el linaje es incompleto, ampliá el conjunto de candidatos a recalcular y explicá la incertidumbre. Usá **W3C PROV** y **OpenLineage** para evidencia, ejecuciones y dependencias donde convenga.
- **Aplicá el cambio de manera reversible.** Conservá capturas, versiones y productos previos. Usá Dagster y Dagster Backfills si corresponde para materializaciones y recálculo selectivo. Usá Canary Testing para adoptar sobre un subconjunto representativo con criterio de reversión. Medí por estrato con el mismo umbral y período acordado. Revisá la selección automática si el cambio afecta la activación o navegación de skills.

| Decisión técnica | Combinaciones candidatas |
| --- | --- |
| Sustituir un lector o recuperar cobertura | Scrapy, Firecrawl o Browsertrix para web según su contrato. dlt para APIs o archivos, Debezium para CDC autorizado. Contrastá capturas, parseo y cobertura por membresía. |
| Verificar integridad, historia y deltas | SHA-256 y RFC 8785 para representaciones comparables, WARC y Memento para evidencia web. SQL y DuckDB para comparar cortes. PostgreSQL o SQLite según estado, Parquet e Iceberg para historia versionada. Probá recuperación, idempotencia, retractaciones y recálculo. |
| Revisar ciencia o optimización | R, Python/pandas y SQL para métricas e inferencia adecuadas al diseño. Julia con SciML o DifferentialEquations.jl para dinámica, JuMP para optimización. Evaluá resultados y límites según la decisión y el dominio. |
| Revisar visuales o reproducibilidad | Vega-Lite, Cytoscape.js, D3, mapas o Superset o Tableau según la tarea. Quarto para reconstruir informes y tableros desde las entradas selladas. Verificá filtros, unidades, IDs de selección y versiones de motores. [Vega-Lite](https://vega.github.io/vega-lite/) · [Cytoscape.js](https://js.cytoscape.org/) · [Quarto](https://quarto.org/docs/guide/) |

---

[Mapa](../../../../MAPA.md) · doc.40e656f5db3c2a
