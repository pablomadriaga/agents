# Extraer una capacidad gradualmente sin doble autoridad

Elegí un flujo con perímetro observable y camino para devolver tráfico. Inventariá accesos laterales, lotes y escrituras directas. Introducí un punto de enrutamiento por clave estable. Compará lecturas en sombra con los mismos datos y normalización acordada. Contabilizá discrepancias ocultas por la normalización.

Para escrituras declará un propietario por clave y época. Replicá cambios con orden y reconciliación. Al transferir propiedad bloqueá escritor anterior mediante versión o barrera verificable. Una simple bandera de lectura deja abierta la carrera de escritores.

Revertí primero en un ensayo con cola pendiente y cambio de esquema. Retirá el camino viejo tras comprobar ausencia de consumidores, conciliación y plan de restauración. Si la fachada agrega un salto sin permitir retirar dependencia alguna, reconsiderá el límite.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [STR](https://martinfowler.com/bliki/StranglerFigApplication.html)

## Decisiones relacionadas

- [Revertir después de que el código nuevo escribió datos](retorno.md)
- [Persistir y avisar sin perder ni repetir efectos](../../datos/mensajeria/bandeja.md)
- [¿Cómo volver atrás después de empezar a escribir el esquema nuevo?](../../../transicion/compatibilidad/esquemas/doble.md)

---

[Mapa](../../../../../MAPA.md) · a.extraccion
