# Hexagonal y Clean Architecture frente a una frontera cambiante

Elegí una política que deba sobrevivir a cambios de interfaz, transporte o almacenamiento. Definí el puerto desde la operación del consumidor incluyendo errores, transacción y garantías. El adaptador traduce tipos y fallos. En una organización concéntrica orientá dependencias de código hacia políticas interiores y dejá composición en el borde. El flujo de ejecución puede apuntar en sentido opuesto.

Buscá filtraciones. Si el dominio decide usando excepciones del proveedor, sesiones ORM, consultas diferidas o tipos HTTP, sustituir el adaptador sigue cambiando política. Inyectá reloj, identidad o aleatoriedad cuando la decisión dependa de ellos. Conservá operaciones atómicas donde una secuencia de llamadas rompería la garantía.

Ejecutá el mismo contrato contra doble y adaptador real, incluyendo conflicto, paginación y fallo después de persistir. Un doble sin aislamiento puede aprobar un diseño incorrecto. Si el puerto replica cada detalle del único proveedor, medí qué cambio o prueba habilita antes de extenderlo.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [HEX](https://alistair.cockburn.us/hexagonal-architecture/)

## Decisiones relacionadas

- [Organizar por flujo de cambio o por capa](vertical.md)
- [Base compartida y autonomía de escritura](../../datos/autoridad/propiedad_dato.md)
- [Límites de módulos y dirección de dependencias](dependencias-criterio.md)

---

[Mapa](../../../../../MAPA.md) · a.puertos
