# Persistir y avisar sin perder ni repetir efectos

Escribí cambio de negocio y evento pendiente en una transacción local. Asigná ID estable, entidad, versión, esquema y correlación. Un publicador entrega y registra progreso. Si cae entre entrega y marca puede reenviar. En el receptor registrá clave procesada junto con efecto local y devolvé resultado anterior al duplicado.

Para efecto externo exigí idempotencia del proveedor o consulta por identidad y conciliación tras respuesta incierta. Guardá huella de petición para rechazar reutilización de clave con otro contenido. Dimensioná retención de deduplicación por horizonte máximo de reenvío y restauración.

Inyectá caída antes y después de cada frontera, inversión de orden, mensaje incompatible y bloqueo de partición. Medí atraso extremo, huecos y recuperación. Aislá mensajes problemáticos sin violar orden por entidad. Evitá replay de cobros o notificaciones reales en ensayos.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [OUTBOX](https://microservices.io/patterns/data/transactional-outbox.html)

## Decisiones relacionadas

- [Cuándo una compensación es admisible](saga.md)
- [Separar consultas, comandos e historia](../proyeccion.md)
- [Revertir después de que el código nuevo escribió datos](../../transicion/compatibilidad/retorno.md)
- [Base compartida y autonomía de escritura](../autoridad/propiedad_dato.md)
- [Qué devolver cuando el cliente reintenta una escritura confirmada](../consistencia/concurrencia/trazado.md)
- [Presupuesto de tiempo y reintentos en cadena](../../operacion/fallo/plazo.md)
- [Extraer una capacidad gradualmente sin doble autoridad](../../transicion/compatibilidad/extraccion.md)
- [Mensajes en vuelo y compatibilidad real de consumidores](../../../transicion/compatibilidad/esquemas/atrasados.md)

---

[Mapa](../../../../../MAPA.md) · a.bandeja
