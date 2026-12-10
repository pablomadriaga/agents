# Brecha por capacidad

[Del prototipo al ciclo completo de observación](../../../../investigacion-observatorios/gap-y-reutilizacion.md)


| Capacidad | Qué demuestra la base | Qué falta y qué prueba cambiaría el estado |
|---|---|---|
| Adquisición | CSV local y HTTP controlado, una respuesta real de ComCat preservada. La revisión ejecuta extracción HTML local con Scrapy. | Descubrir y adquirir un inventario multifuente con paginación, cambios de plantilla, JavaScript y documentos. Contrastar capturas, universo descubierto y costos con un inventario independiente. |
| Inteligencia de fuentes | Perfil multidimensional, reglas por clase, lectores independientes de su cadencia. | Aplicar el perfil a familias con diferente mutabilidad, estabilidad de IDs y retención. Medir cuándo se elige un lector que conserva información recuperable y una política que respeta el atraso máximo. |
| Monitoreo continuo | HTTP condicional, cambios CSV y conservación del último estado apto en ensayos. | Runtime para eventos locales, sondas remotas y conciliación. Medir pérdida, demora, costo y recuperaciones ante ráfaga, caída, pérdida de evento y fuente incompleta. |
| Ingeniería de datos | Bytes, hashes, idempotencia, trazabilidad y replay por IDs en casos acotados. La revisión verifica persistencia con DuckDB y deltas de un inventario. | Contratos compartidos entre lectores y salidas, revisiones con retraso, checkpoint duradero, linaje abierto y replay por partición. Medir igualdad con un recálculo y tiempo/costo en varias revisiones. |
| Ciencia de datos y minería | Fundamentos, contrastes simulados y análisis descriptivo con evidencia real. | Pasar poblaciones y metadatos verificados a motores especializados. Evaluar anomalías, clusters, series y grafos con controles fuera de muestra. Incluir estimaciones, simulación y optimización donde la pregunta las exija. |
| Descubrimiento | Preguntas, hipótesis rivales, resultados acotados, evidencia y objeciones. | Descubrimiento abierto a través de dominios y grafo explorable de hallazgo, método, evidencia y revisión. Ensayo ciego con pistas conocidas y señuelos, relevancia y falsos positivos. |
| Visual Analytics | Vistas enlazadas que preservan IDs y escala sobre un caso geotemporal real. | Reusar un mismo modelo de selección para mapas y series, grafos y heatmaps. Medir tareas como identificar un cambio de régimen y volver a los registros, con tiempo, errores y selección exportable frente a un flujo de Tableau comparable. |
| Evolución continua | Comparación por versión, alcance de replay, pruebas centinela y contraejemplos de interpretaciones. | Detectar una actualización real de un proveedor, ejecutar evaluación con casos reservados y revertir una regresión. Separar cambio de API, método, definición, evidencia y dependencias. |

La brecha de mayor impacto está en **componer y ejecutar el recorrido entre fuentes diferentes y productos que se mantienen**. La v0.3 ya contiene reglas para interpretar las ausencias y un cálculo de sensibilidad. Conviene conservarlas en el paso de validación científica y usar software existente en los pasos de adquisición, almacenamiento y análisis. El [procedimiento operativo](../../../../knowledge-core/composicion.md) lleva esa decisión a la selección por problemas.

---

[Mapa](../../../../MAPA.md) · doc.e48884f3bb5704
