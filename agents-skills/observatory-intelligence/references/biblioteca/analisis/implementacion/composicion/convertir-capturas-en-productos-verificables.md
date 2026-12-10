# Convertir capturas en productos verificables

[Componer un observatorio por problema](../../../../knowledge-core/composicion.md)


| Pregunta | Reutilizá | Contrato y control antes de promover |
|---|---|---|
| ¿Cómo leo, guardo, normalizo y reproceso? | DuckDB y Parquet para cortes de trabajo locales. dbt para modelos con estructura y pruebas; Dagster cuando hacen falta sensores o backfills por partición. Iceberg si varios procesos requieren snapshots de tablas interoperables. | Bytes originales fuera de las tablas derivadas, clave/grano, esquema, tiempo efectivo y de observación, transformaciones versionadas, dependencias y ejecución. Probar duplicados, fallos con rollback, llegada tardía y cambios de grupo. Comparar replay con reconstrucción. |
| ¿Cómo descubro patrones, cambios o relaciones? | Nimrod para formular EDA, series, reconciliación de métricas o causas. Borghei para checks concretos sobre esquemas, tests o drift. K‑Dense para seleccionar una disciplina y un método científico. | Entregar al motor una población y un esquema claros. Fijar unidad, escala, supuestos, baseline y contraste. Registrar selecciones, anomalías, hipótesis y el control que puede refutarlas. |
| ¿Qué motor científico conviene? | R para una ruta de `tidyclust`, `sf` o `fable` cuando corresponda. Julia para SciML o JuMP si la pregunta exige dinámica u optimización. Python con scikit-learn, statsmodels u otras bibliotecas cuando se ajusten al diseño. SQL para contratos y datos relacionales. | Empaquetar tablas y esquema con tipos, zonas horarias, CRS, unidades, semilla y entorno. Evaluar outputs intermedios por el contrato de método. Quarto permite publicar resultados ejecutados, con un motor compatible por documento. |
| ¿Cómo se explora y se vuelve a una prueba? | Vega-Lite para vistas coordinadas. deck.gl para capas geográficas. Cytoscape.js para navegación de redes. Superset o Tableau cuando el flujo necesita exploración analítica operada por usuarios y publicación recurrente. | Declarar identidades, denominadores, selección exportable y versión. Linkear tabla, mapa u otra vista mediante el mismo universo de IDs. Verificar que filtrado y agregación preserven la identidad. |
| ¿Cómo evolucionan los instrumentos y el conocimiento? | Seguimiento de releases, catálogos y dependencias con Evolution. Reutilizar herramienta de actualización para avisos y OpenLineage para transportar eventos de ejecución donde se necesite. | Registrar versión y cambio observable, riesgo por contrato, corpus de regresión, decisiones de aceptación y alcance histórico. Conservar versión anterior y repetir un hallazgo importante bajo ambas reglas. |

Para interpretar una anomalía, un grafo o una simulación usá [descubrimiento](../../../../knowledge-core/descubrimiento.md) y la [Mapa de la biblioteca](../../../../MAPA.md). Para decidir si una conclusión cambia, usá [robustez](../../../../knowledge-core/reference/robustez-de-hallazgos.md). Si un proveedor aporta solo una ficha, usala para decidir el método y después comprobá qué ejecutable, servicio o biblioteca produce la salida. Registrá versión, fuente primaria, contrato, costo de operación y prueba ejecutada. La ficha y el motor pueden evolucionar a ritmos distintos.

---

[Mapa](../../../../MAPA.md) · doc.368e4c75448aea
