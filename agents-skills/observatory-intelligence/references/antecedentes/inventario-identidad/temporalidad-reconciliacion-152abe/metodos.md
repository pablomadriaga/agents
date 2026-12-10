# Temporalidad y reconciliación

## Aritmética de deltas y retractaciones

Corregir agregados retirando contribuciones anteriores e incorporando las nuevas por grupo o ventana.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md)

## Backfill por particiones

Reconstruir períodos o segmentos afectados conservando insumos y versión de cada ejecución.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md)

## Bajas explícitas (tombstones)

Representar eliminaciones y distinguirlas de pérdidas de cobertura o acceso.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)

## Captura de cambios de datos (CDC)

Consumir altas, actualizaciones y bajas de un registro de cambios con offsets y esquema versionados.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md)

## Checkpoint duradero

Registrar posición cerrada y lote confirmado para reanudar adquisición y aplicación tras fallos.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Claves de idempotencia

Desambiguar reintentos de pedidos nuevos con token, huella de intención y control de concurrencia.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md)

## Comparación por manifiestos de partición

Detectar particiones divergentes con inventarios de claves y hashes del mismo corte.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Conciliación por inventario

Cotejar altas, revisiones, bajas y huecos en un marco de cobertura declarado.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [observacion.md · relación declarada](../../../knowledge-core/observacion.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [metodologias-adquisicion-fuentes-adversas.md · relación declarada](../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md)

## Control de desactualización por versión de entidad

Evitar que un evento repetido o atrasado revierta una revisión más reciente.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## Corte as-of

Recuperar estados o afirmaciones según la versión disponible y aceptada en el corte de consulta.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## DBSP

Formular mantenimiento incremental de consultas y propagación de deltas en dependencias complejas.

[observacion-identificabilidad · línea 98](../../../knowledge-core/reference/observacion-identificabilidad.md) · [computo-incremental-particiones-e-impacto · línea 11](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md)

## Empalme de series con período puente

Comparar definiciones sobre insumos compartidos y limitar el tramo comparable.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Fechas ISO

Registrar fechas comparables de observación y revisión en expedientes de evidencia.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · README.md · expediente anterior, línea 77

## Historial bitemporal

Consultar qué era válido en una fecha según el conocimiento registrado en otro corte.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Instantánea consistente

Fijar una visión del conjunto durante un barrido, una paginación o la reconstrucción de un lote.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Intervalos semiabiertos de vigencia

Expresar rangos sin solapamientos ambiguos y aplicar correcciones retroactivas a segmentos afectados.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## Mantenimiento incremental de vistas (IVM)

Propagar altas y retractaciones para sostener la equivalencia con un recálculo completo.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [computo-incremental-particiones-e-impacto · línea 11](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md)

## Marca de agua (watermark)

Aproximar el cierre de ventanas en presencia de eventos tardíos, con política de reapertura.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Patrón Transactional Outbox

Persistir estado de negocio y entrega pendiente juntos para reintentar efectos externos de forma segura.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## Prueba de equivalencia incremental

Comparar por clave, alcance y criterio la salida incremental y la reconstrucción completa en el mismo corte.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Reintentos con resultado persistido

Devolver el resultado de una operación repetida y registrar conflicto si cambia la intención.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## Tiempo de evento, publicación, captura y aceptación

Separar relojes y precisiones para reconstruir cuándo ocurrió y cuándo se pudo conocer un cambio.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md) · [metodologias-adquisicion-fuentes-adversas.md · relación declarada](../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md)

## UPSERT atómico

Insertar o actualizar por clave explícita bajo concurrencia.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [consultas-ejecutadas · línea 35](../../../biblioteca/ingenieria-de-datos/historia/identidad-deduplicacion-y-revision/consultas-ejecutadas.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Ventana incremental solapada

Volver a leer períodos recientes para recuperar correcciones o eventos tardíos.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md)

---

[Mapa](../../../MAPA.md) · doc.5014dabe419f53
