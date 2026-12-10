# Cómputo incremental, particiones e impacto

[Monitoreo e incrementalidad en observatorios](../../../../investigacion-observatorios/monitoreo-incremental.md)


| Estrategia | Cuándo probarla | Condición de corrección |
| --- | --- | --- |
| Recálculo completo | Corpus chico, incorporación inicial, cambio global de definición o referencia para comparar. | Se pueden reproducir las entradas, los límites y la versión del cálculo. `REFRESH MATERIALIZED VIEW` de PostgreSQL vuelve a calcular el contenido de la vista. [PostgreSQL 18](https://www.postgresql.org/docs/18/sql-refreshmaterializedview.html) |
| Reemplazo o backfill de particiones | El trabajo se divide por período, jurisdicción u otra clave y se puede acotar el efecto, incluidas dependencias cruzadas y ventanas móviles. | Recalculá todas las particiones alcanzadas. Una corrección histórica en una ventana mensual móvil puede afectar varios meses de salida. Validá límites y conservá la versión anterior para reproducir resultados publicados. [Dagster Backfills](https://dagster.io/docs/guides/build/partitions-and-backfills/backfilling-data) |
| Transformación incremental por filas | Los cambios se identifican por clave y un lote puede aplicarse mediante `merge` o una estrategia con semántica equivalente. | Las filas viejas que se corrigen vuelven a entrar. Actualizaciones y bajas se reflejan según el contrato. Una ampliación de esquema puede requerir rellenar históricos. [Modelos incrementales de dbt](https://docs.getdbt.com/docs/build/incremental-models) |
| Mantenimiento incremental de vistas (IVM) | Se necesita baja latencia, los cambios son pequeños respecto de los datos totales y el motor admite las transformaciones necesarias. Un método incremental especializado también puede servir para un cálculo simple y estable. | El estado de salida coincide con un recálculo desde las mismas entradas, incluidas retractaciones, joins y eliminaciones. Medí estado intermedio, ampliación del impacto en joins y costo de reinicio. Cambiar la fórmula o la definición puede exigir recalcular. [Trabajo original DBSP](https://arxiv.org/abs/2203.16684) · [Vistas materializadas en Materialize](https://materialize.com/docs/sql/create-materialized-view/) |

**Recorré el linaje desde la versión que cambió.** Registrá las relaciones entre captura, ejecución, método versionado, campos o particiones de entrada y salidas publicadas. Propagá impacto a los descendientes y refiná el alcance con columnas, filtros, llaves y ventanas solo cuando esa granularidad esté registrada. Con linaje incompleto, ampliá la revisión y marcá el límite de lo observado. OpenLineage distingue los metadatos de diseño de lo observado en una ejecución y ofrece linaje de columnas. W3C PROV da un vocabulario para conectar estas ejecuciones con evidencias y hallazgos. [OpenLineage, modelo](https://openlineage.io/docs/spec/object-model/) · [OpenLineage, linaje de columnas](https://openlineage.io/docs/spec/facets/dataset-facets/column_lineage_facet/) · [W3C PROV](https://www.w3.org/TR/prov-overview/)

---

[Mapa](../../../../MAPA.md) · doc.f3efe8b628d39e
