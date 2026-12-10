# Organizar por flujo de cambio o por capa

Tomá cambios recientes y trazá qué reglas, validaciones, adaptadores y contratos tocaron. Excluí formateos, renombres masivos y entregas agrupadas artificialmente. Si modificar una capacidad exige coordinar capas para cambios locales, ensayá un corte vertical con entrada, política y persistencia explícitas. Conservá dependencias internas verificables.

Si varios flujos protegen la misma invariante, duplicar su decisión permite divergencia. Centralizá la autoridad de esa regla y mantené presentaciones locales. Dos campos de igual forma con semánticas y calendarios distintos pueden evolucionar separados. Una carpeta compartida debe tener consumidores y contrato identificables.

Probá dos cambios cruzados, uno de política y uno de infraestructura. Medí dispersión y regresiones. Impedí importaciones a internos mediante pruebas de dependencia. Si todo cambio aún toca todos los módulos, revisá límites semánticos o estado compartido.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md)

## Decisiones relacionadas

- [Hexagonal y Clean Architecture frente a una frontera cambiante](puertos.md)
- [Cuándo un término exige dos modelos](../../dominio/contexto.md)
- [Cruzar módulo, proceso, despliegue y propiedad de datos](../../../decision/calidad/matriz.md)
- [Límites de módulos y dirección de dependencias](dependencias-criterio.md)

---

[Mapa](../../../../../MAPA.md) · a.vertical
