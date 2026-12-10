# Diseñar el límite que protege una invariante

Escribí la proposición que siempre debe cumplirse, quién la observa y en qué instante. Para una última plaza, dos solicitudes pueden leer disponibilidad y ambas confirmar. Elegí un punto de decisión atómico, por ejemplo restricción en el escritor, actualización condicionada con versión o serialización por clave. Verificá también escritores administrativos.

Un agregado demasiado amplio serializa trabajo independiente. Si la invariante cruza claves, demostrá cómo se coordinan o asigná derechos previamente acotados. Si se tolera inconsistencia temporal, definí estado pendiente, plazo y resolución. Una compensación posterior no satisface una prohibición de doble confirmación.

Inyectá concurrencia real sincronizando lecturas y reintentá después de perder la respuesta. Contrastá estados visibles, efectos externos y registro durable. Comprobá que la segunda respuesta representa conflicto o el mismo resultado idempotente.

## Para profundizar

[Evaluar arquitectura](../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../vigente/references/informe.md)

## Decisiones relacionadas

- [Base compartida y autonomía de escritura](../datos/autoridad/propiedad_dato.md)
- [Cuándo una compensación es admisible](../datos/mensajeria/saga.md)
- [Una invariante sobre varias filas que falla con dos escrituras válidas](../datos/consistencia/concurrencia/aislamiento/escrituras.md)
- [Qué devolver cuando el cliente reintenta una escritura confirmada](../datos/consistencia/concurrencia/trazado.md)
- [Cuándo un término exige dos modelos](contexto.md)
- [Propiedad, consistencia y cruces de datos](../datos/autoridad/propiedad-criterio.md)

---

[Mapa](../../../../MAPA.md) · a.agregado
