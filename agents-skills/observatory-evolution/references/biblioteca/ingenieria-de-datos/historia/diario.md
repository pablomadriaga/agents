# Historial incremental local, remoto y CDC

Separá identidad de objeto, captura inmutable, evento de cambio y versión lógica. Guardá fecha válida y fecha de incorporación. Un contenido idéntico puede ser observado varias veces. Referenciá el mismo blob conservando cada evento. Ante rectificación cerrá vigencia de conocimiento y enlazá versión sustituida.

En archivos locales tratá avisos como pistas. Comprobá escritura completa por protocolo de cierre o estabilidad contrastada y reconciliá periódicamente directorio, renombres y hashes. En CDC conservá posición de log, operación, clave y orden transaccional. Para enganchar instantánea y log fijá una frontera sin hueco o solapá y deduplicá.

Aplicá efectos y avance de posición en una transacción o hacé cada efecto repetible bajo clave única. Inyectá caída antes y después del avance. Una baja inferida por ausencia exige enumeración exhaustiva y autoridad de borrado. Verificá que repetir no cambie el estado lógico y que consultar el pasado recupere lo conocido entonces.

## Para profundizar

[Monitoreo e incrementalidad en observatorios](../../../investigacion-observatorios/monitoreo-incremental.md) · [Identidad, deduplicación y revisión en observatorios](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md) · [Evidencia, objeciones y evolución verificable](../../../knowledge-core/reference/gobierno-de-evidencia.md)

## Decisiones relacionadas

- [Reanudar una enumeración que cambia mientras se recorre](../../observacion/adquisicion/lectores/apis/cursor.md)
- [¿Duplicado, revisión o entidad distinta?](identidad/enlace/identidad.md)
- [Hasta dónde reprocesar una corrección](../../evolucion/decision/linaje/impacto.md)
- [Combinar Python, R, Julia y una vista JavaScript](../../analisis/visual-y-redes/ecosistemas/intercambio.md)
- [Representar un fenómeno en capas que puedan discrepar](../../ciencia-de-datos/descubrimiento/diseno/perspectivas.md)
- [Procesar flujos que exceden la capacidad de transferencia](../../observacion/adquisicion/planificacion/reduccion-en-origen-criterio.md)
- [Programar millones de fuentes intermitentes](../../observacion/adquisicion/planificacion/presupuesto.md)
- [Laboratorio reproducible](../../../knowledge-core/laboratorio.md)

---

[Mapa](../../../MAPA.md) · o.diario
