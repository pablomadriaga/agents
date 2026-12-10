# Decisión y trazabilidad

[Mapa de la biblioteca](../MAPA.md) · [Adquisición](observacion.md) · [Evolución](evolucion.md) · [Laboratorio](laboratorio.md)

**Entradas.** Estado aceptado anterior, captura o señal candidata, contrato de fuente y lector, dependencias conocidas y definición de materialidad del consumidor. **Salidas.** Comparación, atribución y certeza, plan de impacto y decisión verificada.

1. **Detectar en el nivel apropiado.** Comparar bytes con hashes, estructura con campos y contrato, semántica con registros o conceptos normalizados y estadística con distribución, tamaños de muestra y línea base. Un cambio de hash puede ser solo de codificación o de orden. Un alza en una señal estadística abre una investigación sobre datos, instrumento y realidad.
2. **Caracterizar origen y certeza.** Separar fenómeno real, representación o cobertura de la fuente, instrumento o lector, datos procesados, metodología o definición, interpretación o conocimiento y objetivo. Admitir causas simultáneas. Para atribuir una diferencia al lector, ejecutar ambos lectores sobre la misma evidencia. Para atribuirla a una transformación, fijar la entrada y el entorno restante. Si faltan controles, conservar causa indeterminada.
3. **Estimar impacto.** Identificar el artefacto y versión del cambio y recorrer dependientes declarados. Aplicar alcance por campos y partición solo cuando las dependencias estén documentadas y el cambio quede acotado. Con linaje incompleto, ampliar a los consumidores plausibles. Verificar resultados sobre la misma evidencia o el mismo corte antes de considerar impacto real.
4. **Elegir la acción mínima.** Usar la tabla. Mantener inmutables las capturas y versiones anteriores conforme a la política de retención. Si se modifica solo una parte, registrar cómo quedan las salidas que no se volvieron a calcular. Un agregado exacto como suma puede actualizarse con adiciones y retractaciones cuando el contrato y estado lo permiten. Para medianas, joins complejos y correcciones tardías, comprobar si existe una estrategia incremental probada o usar recomputación por segmentos.
5. **Verificar y registrar.** Comparar la salida parcial con una recomputación completa en el corpus de ensayo, incluyendo altas, bajas y cambios de grupo. Registrar la equivalencia exigida, pruebas, resultado y versión aceptada. Avanzar el checkpoint solo al persistir salidas y recibo o al tener un mecanismo comprobado para reintentar. Mantener un estado anterior recuperable y registrar el resultado de una reversión si se la aplicó.

| Resultado de la comparación | Acción candidata | Verificación |
|---|---|---|
| Misma representación aceptada, o cambio irrelevante para el consumidor | **No actuar** sobre las salidas y registrar el motivo | Volver a comprobar en la cadencia prevista. Preservar bytes nuevos si la política lo pide. |
| Datos nuevos o corregidos con identidad y cobertura verificadas | **Actualizar** los registros y materializaciones afectados | Comprobar claves, recuentos, formato, idempotencia y estado del checkpoint. |
| Cambió un lector, una regla o una corrección histórica con impacto | **Reprocesar** las capturas y particiones que pueden cambiar | Comparar candidato con control y verificar el producto completo o el alcance revisado. |
| Cambio de esquema no admitido, ausencia ambigua, pérdida de cobertura o causa abierta | **Investigar** y conservar el estado válido | Obtener evidencia, distinguir fallos y retiros, y verificar compatibilidad antes de promover. |

En una carga incremental conservar límites de cursor, una clave o ID de evento y condiciones de deduplicación. Para CDC distinguir alta, actualización, baja y cambios de esquema o connector. Las llegadas tardías requieren ventana de solapamiento o reconciliación del historial. El linaje de ejecuciones de OpenLineage aporta dependencias potenciales, y PROV aporta vocabulario para describir entidades, actividades y derivaciones. Los backfills selectivos por partición son distintos de mantener vistas mediante deltas sostenidos. [OpenLineage](https://openlineage.io/docs/spec/object-model/) · [W3C PROV](https://www.w3.org/TR/prov-overview/) · [Dagster](https://dagster.io/docs/guides/build/partitions-and-backfills/backfilling-data)

Para elegir entre recálculo completo, backfill, carga incremental por filas y mantenimiento incremental de vistas, consultá [la comparación en el mapa](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md).

## Registro de traspaso

Al pasar de Intelligence a Evolution, entregar: pregunta, identidad de fuente y alcance, evidencia y estado vigente, señal y causa con certeza, versiones y dependientes posibles, criterio de calidad, costo y qué quedó pendiente. Adjuntar capturas accesibles o identificadores reproducibles.

Si el trabajo es ramificado, agregar etapa y rama de origen, dependencias compartidas, la objeción más fuerte y qué resultado podría cambiar la decisión. Si una premisa común queda impugnada, identificar la primera decisión que se debe reabrir y las ramas que dependen de ella.

Al devolver una evaluación, entregar: comparador y candidato, corpus, criterios y versiones de evaluación, resultado por segmento, equivalente o diferente y con qué certeza, decisión y alcance, plan de promoción o reversión, fecha de nueva revisión y productos que requieren reprocesamiento. Vincular el caso a un hallazgo versionado cuando cambie una conclusión. Los datos reservados, las diferencias y los resultados negativos forman parte del registro.

Si el cambio puede modificar una decisión, adjuntá el [contraste de robustez](reference/robustez-de-hallazgos.md) con las variantes probadas, el testigo del quiebre y la observación que distinguiría explicaciones todavía compatibles.

## Decisiones relacionadas

[Comparar los 13 recorridos vinculados](../cruces/doc-c474e7233789a1.md)

---

[Mapa](../MAPA.md) · doc.c474e7233789a1
