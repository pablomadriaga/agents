# Identidad, revisiones y deduplicación con historia

ID `obs.datos.identidad`

## Tres identidades
Un hash identifica bytes. Una clave de origen identifica una observación bajo un contrato. Un identificador de entidad agrupa observaciones cuando existe evidencia del vínculo. El mismo hash puede haber sido observado en fechas distintas.

## Implementación
1. Preservá el original con hash, origen y localizador. Guardá la observación aunque reutilice el mismo blob.
2. Normalizá en una tabla con clave de origen, versión/huella semántica, vigencia del hecho, captura, aceptación, lector y evidencia.
3. Clasificá duplicado exacto, duplicado de entidad con procedencia diversa, nueva revisión, conflicto o corrección. Al unir entidades mantené identificadores fuente y criterio revisable, y no conviertas un conflicto en sobreescritura.
4. Definí una clave idempotente de ingesta que no colapse revisiones. Escribí en transacción si estado y datos comparten destino. Si son independientes, registrá lote recibido y aplicado para reanudar con el mismo identificador.
5. Probá reordenamiento, captura repetida, cambio con misma marca, fusión revertida y consulta histórica tal como era conocida antes de la corrección.

## Entrega
Delta con IDs, originales referenciados y revisión rastreable. Mantené separadas vigencia y conocimiento para poder reproducir una publicación anterior.

## Fuentes y rutas relacionadas

[identidad-deduplicacion-y-revision.md](../../../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md) · [impacto.md](../../../../../knowledge-core/impacto.md) · Complementa [obs.evolucion.linaje](../../../../evolucion/decision/linaje/recalculo-selectivo-criterio.md) · Verifica [obs.cambio.replay](../../../../evolucion/instrumentos/lectura/contraste/comparacion-misma-captura-criterio.md)

## Decisiones relacionadas

- [¿Duplicado, revisión o entidad distinta?](identidad.md)

---

[Mapa](../../../../../MAPA.md) · obs.datos.identidad
