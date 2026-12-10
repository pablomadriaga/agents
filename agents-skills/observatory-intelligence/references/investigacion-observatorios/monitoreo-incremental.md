# Monitoreo e incrementalidad en observatorios

[Mapa de la biblioteca](../MAPA.md) · [Fuentes](../biblioteca/observacion/seleccion/areas/a3-fuentes.md) · [Cambios](../biblioteca/observacion/seleccion/areas/a4-cambios.md) · [Evidencia](../biblioteca/observacion/seleccion/areas/a5-evidencia.md) · [Evolución](../biblioteca/observacion/seleccion/areas/a7-evolucion.md) · Experimentos

**Decisión propuesta para v0.1.** Empezar con un inventario de referencias identificadas, versiones conservables, estado de lectura duradero y reconciliación periódica. Usar eventos, validadores o cursores cuando el contrato de la fuente lo permita. Ante un cambio confirmado, rehacer la menor unidad que preserve la corrección y contrastarla con un recálculo de referencia. Las tecnologías de esta nota son candidatas de investigación. Su cobertura y costo quedan sujetos a los experimentos del proyecto.


## Cómo elegir un lector y una señal

[Leer Cómo elegir un lector y una señal](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/como-elegir-un-lector-y-una-senal.md)

## Señales y atribución

[Leer Señales y atribución](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/senales-y-atribucion.md)

## Carga incremental y sincronización

[Leer Carga incremental y sincronización](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/carga-incremental-y-sincronizacion.md)

## Cómputo incremental, particiones e impacto

[Leer Cómputo incremental, particiones e impacto](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md)

## Cadencia, recuperación y cambios de método

[Leer Cadencia, recuperación y cambios de método](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/cadencia-recuperacion-y-cambios-de-metodo.md)

## Reutilización y prueba comparativa

[Leer Reutilización y prueba comparativa](../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/reutilizacion-y-prueba-comparativa.md)

## Decisiones relacionadas

- [¿Duplicado, revisión o entidad distinta?](../biblioteca/ingenieria-de-datos/historia/identidad/enlace/identidad.md)
- [Historial incremental local, remoto y CDC](../biblioteca/ingenieria-de-datos/historia/diario.md)
- [Reconstruir una campaña incompleta](../biblioteca/observacion/adquisicion/cobertura/inventario.md)
- [Encontrar objetos ausentes por sus huellas](../biblioteca/observacion/adquisicion/cobertura/rastros.md)
- [Reanudar una enumeración que cambia mientras se recorre](../biblioteca/observacion/adquisicion/lectores/apis/cursor.md)
- [Del documento a campos verificables](../biblioteca/observacion/adquisicion/lectores/regiones.md)
- [Una URL estable devuelve cosas distintas](../biblioteca/observacion/adquisicion/lectores/web/representacion.md)
- [Programar millones de fuentes intermitentes](../biblioteca/observacion/adquisicion/planificacion/presupuesto.md)

---

[Mapa](../MAPA.md) · doc.73583688a58d76
