# Qué devolver cuando el cliente reintenta una escritura confirmada

Separá identidad de intención, intento de transporte y entidad creada. Acotá clave por actor y operación. Persistí huella canónica de parámetros relevantes, versión de canonicalización, estado y resultado durable. Una clave repetida con contenido distinto debe provocar conflicto verificable. Dos intenciones legítimas idénticas requieren claves distintas.

Contrastá reserva de clave previa con transacción única que registra decisión y efecto. Si la reserva puede quedar huérfana, definí arrendamiento, fencing y conciliación antes de reasignar. Si se pierde la respuesta después de confirmar, recuperá el resultado sujeto a autorización actual. No presupongas que el cliente aún tiene permiso de leerlo.

Probá dos intentos simultáneos, desconexión después de confirmar, expiración de clave antes de un reenvío y restauración desde copia anterior. La retención debe cubrir el horizonte real o existir un mecanismo de conciliación independiente.

## Para profundizar

[Contrato del informe arquitectonico](../../../../../../vigente/references/informe.md) · [Por qué comparar una alternativa fuerte](../../../../../../evidencia/decision/alternativas/contraste/historia/criterio.md)

## Decisiones relacionadas

- [Diseñar el límite que protege una invariante](../../../dominio/agregado.md)
- [Persistir y avisar sin perder ni repetir efectos](../../mensajeria/bandeja.md)
- [Una invariante sobre varias filas que falla con dos escrituras válidas](aislamiento/escrituras.md)

---

[Mapa](../../../../../../MAPA.md) · a.trazado
