# Seguir una operación de extremo a extremo

Elegí una escritura decisiva, una lectura que la consume y un fallo. Desde el punto de entrada seguí autenticación, transformación, transacción, persistencia, eventos y efecto externo. Anotá símbolo o ruta, proceso, credencial lógica, propietario y condición de reintento sin copiar secretos. Incluí tareas programadas, migradores y consumidores fuera del repositorio.

Reconstruí tres grafos. Importaciones revelan dependencia de compilación. Llamadas y colas revelan dependencia temporal y propagación de fallo. Lecturas y escrituras revelan acoplamiento por estado. Un mismo repositorio puede generar múltiples unidades desplegables. Contrastá manifiesto, versión observada e historial de despliegue.

Una arista no vista queda desconocida si el acceso es parcial. Entregá la ruta de evidencia y discrepancias dentro de la reconstrucción. Reservá su valoración para después de confirmarla.

## Para profundizar

[Reconstruir el sistema con evidencia](estado-actual-criterio.md) · [Evaluar arquitectura](../../../../vigente/procedimiento-previo.md)

## Decisiones relacionadas

- [Qué se sabe cuando solo se ve una parte del sistema](confirmar.md)
- [Cruzar módulo, proceso, despliegue y propiedad de datos](../../decision/calidad/matriz.md)
- [Reconstruir el sistema con evidencia](estado-actual-criterio.md)

---

[Mapa](../../../../MAPA.md) · a.recorrido
