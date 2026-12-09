# Operación y publicación

[Volver a geo-cono](../SKILL.md) · [Fuentes](bibliografia.md) · [Gobernanza, financiamiento y continuidad](infraestructura-conocimiento.md#nueve-vías-de-implementación)

## Ingesta con recuperación

1. **Captura.** Fijá colección, filtro, revisión, paginación y cursor. Conservá instantáneo o referencia recuperable, tamaño, recuento, rango temporal, fecha de captura, esquema, licencia y huella cuando aplique. Si el servicio no ofrece snapshot consistente, contrastá el sello de revisión entre páginas o registrá la ventana de captura y el riesgo de cambios intermedios.
2. **Preparación.** Normalizá en una revisión separada con mapeos versionados. Validá contratos, integridad geométrica, cobertura y recuentos contra la fuente y la revisión activa. Distinguí cambios esperados, modificaciones legítimas y pérdida no explicada.
3. **Reconciliación.** Hacé idempotentes inserciones, actualizaciones y bajas con ID de fuente y versión o cursor. Tratá los reintentos como una repetición de la misma operación. Frente a cambios fuera de orden, aplicá la regla del productor o retenelos para revisión. Identificá objetos y relaciones dependientes. Confirmá una baja mediante una señal explícita o una comparación de snapshots completos y equivalentes.
4. **Publicación.** Activá una versión validada completa, con cursor, índice y controles coherentes. Si no hay transacción única, prepará la revisión, verificá que esté consultable y cambiá el puntero al final. Registrá la revisión anterior y ensayá la reversión. Avanzá el cursor únicamente con la publicación correspondiente.
5. **Incidencia.** Diferenciá actualización fallida, snapshot parcial, fuente indisponible, corte de cobertura y cero verificado. Con HTTP 503 conservá el estado anterior identificándolo como última revisión validada y mostrale al consumidor su vigencia conocida. Un dato cuya vigencia venció puede quedar como histórico. Usá reintentos acotados con espera y respetá las orientaciones del servicio.

Para filtros y lotes, usá la evidencia del motor. Esri describe deltas pequeños, filtros selectivos e indexados, y el costo adicional de sincronizar procedencia en ArcGIS Enterprise 12.1. Trasladá la idea de acotar lotes y medir costo. Conservá el linaje requerido por el producto y compará opciones en el motor local. [Blog de ingeniería de Esri](https://www.esri.com/arcgis-blog/products/arcgis-knowledge/developers/best-practices-for-knowledge-graph-service-sync-performance).

## Matriz de pruebas mínimas por cambio

| Cambio | Ejercicio | Evidencia que guardar |
| --- | --- | --- |
| Ontología o normalización | Cambio aditivo y lectura de datos de la versión anterior y un caso SHACL inválido | Grafo, versión de shapes, consulta de consumidores y reporte esperado |
| Ingesta incremental | Repetición de lote, interrupción antes de activar, reanudación, captura parcial y baja confirmada | IDs antes y después, revisión visible y cursor |
| Índice o materialización | Recalcular solo afectados y comparar con cálculo exacto en muestra | Revisiones, invalidaciones, cardinalidad y discrepancias |
| Rendimiento | Consultas frecuentes y de cola con datos representativos, caché fría y caliente | Tamaño, concurrencia, hardware, motor/configuración y percentiles y plan si está disponible |
| Publicación | Revisar API y visualización con fuente caída, cobertura parcial y cero verificado | Estado, fecha y revisión que ve el consumidor |
| Corrección territorial | Reproducir cálculo anterior y nuevo con los mismos insumos comparables | Motivo, fuente, versión y resultado de ambos |

Medí al menos volumen cambiado, errores, antigüedad de fuentes, latencia de actualización y latencia de consultas representativas. Una optimización entra cuando conserva resultados y mejora una medida ligada al uso. Definí los presupuestos con las necesidades del servicio. Separá el atraso de publicación del tiempo real del fenómeno.

## Consulta reproducible

Guardá versión de datos, derivaciones, traducciones de IDs, consulta, parámetros, motor, configuración, régimen de inferencia, fixture y resultado esperado. En SPARQL, declaralo explícitamente si consultás grafos determinados con `GRAPH` o un dataset construido por el cliente. Registrá si el grafo por defecto es una unión administrada. Ordená la salida si el orden importa y fijá desempates. `DISTINCT` puede ser parte de una consulta válida. Antes de usarlo para corregir un recuento, trazá las multiplicidades de las uniones y agregá a la granularidad adecuada. [SPARQL 1.1 Query](https://www.w3.org/TR/sparql11-query/) · [Data on the Web Best Practices](https://www.w3.org/TR/dwbp/).
