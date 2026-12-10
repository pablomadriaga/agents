# Base compartida y autonomía de escritura

Inventariá por tabla quién escribe, lee, migra, restaura y corrige fuera de línea. Un contrato de API deja un atajo cuando otro servicio modifica tablas directamente. Separá propiedad lógica, credenciales, instancia física y destino de copias. Verificá permisos efectivos y scripts administrativos.

Si el problema es invasión de reglas, ensayá un escritor por capacidad, vistas de lectura versionadas y pruebas de permisos. Si el problema es saturación física, aislá recursos y medí competencia restante. Si se exige recuperación independiente, ensayá restauración coherente con consumidores y eventos posteriores.

Antes de separar almacenes identificá joins, invariantes y transacciones que cruzan el corte. Elegí consulta compuesta, réplica o redefinición de frontera según frescura y fallo admisibles. Registrá quién concilia y qué ve el usuario durante atraso.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md)

## Decisiones relacionadas

- [Diseñar el límite que protege una invariante](../../dominio/agregado.md)
- [Persistir y avisar sin perder ni repetir efectos](../mensajeria/bandeja.md)
- [Revertir después de que el código nuevo escribió datos](../../transicion/compatibilidad/retorno.md)
- [Cruzar módulo, proceso, despliegue y propiedad de datos](../../../decision/calidad/matriz.md)
- [Separar consultas, comandos e historia](../proyeccion.md)
- [Hexagonal y Clean Architecture frente a una frontera cambiante](../../modularidad/cortes/puertos.md)
- [Propiedad, consistencia y cruces de datos](propiedad-criterio.md)

---

[Mapa](../../../../../MAPA.md) · a.propiedad_dato
