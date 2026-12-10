# Hasta dónde reprocesar una corrección

Representá cada ejecución por entradas versionadas, parámetros, código, entorno, estado previo y salidas con consumidores. Sembrá el conjunto afectado por ID, partición y tiempo válido. Recorré dependientes y separá exposición posible de diferencias observadas en replay.

Una ventana retrospectiva de ancho w propaga una corrección en t hasta t+w−1 en unidades discretas. Una revisión de fecha invalida ambas posiciones. En joins revisá también coincidencias antes ausentes. Un acumulado sigue hasta compensación demostrada. Un modelo ajustado puede cambiar todas las predicciones posteriores. En ciclos recomputá el componente desde un estado consistente.

Detené propagación por equivalencia demostrada para el contrato del consumidor, incluidas procedencia y precisión exigibles. Si falta linaje ampliá conservadoramente y contrastá una muestra exterior. Publicá qué se recalculó, qué cambió y qué decisiones históricas necesitan aviso. Conservá la vista tal como se conocía.

## Para profundizar

[Decisión y trazabilidad](../../../../knowledge-core/impacto.md) · [Evaluación y evolución](../../../../knowledge-core/evolucion.md) · [Evidencia, objeciones y evolución verificable](../../../../knowledge-core/reference/gobierno-de-evidencia.md) · [PROV](https://www.w3.org/TR/prov-o/)

## Decisiones relacionadas

- [Historial incremental local, remoto y CDC](../../../ingenieria-de-datos/historia/diario.md)
- [Sombra, canario y reversión después de escribir](../despliegue/retorno.md)
- [Cambiar unidades, taxonomías y resolución de entidades](../../instrumentos/semantica.md)
- [Delimitar impacto y reprocesar solo resultados afectados](recalculo-selectivo-criterio.md)
- [¿La visualización nueva mejora el descubrimiento?](../../instrumentos/analisis/vista.md)
- [Cruzar captura y versión de lector sin confundir causas](../../instrumentos/lectura/contraste/replay.md)

---

[Mapa](../../../../MAPA.md) · o.impacto


## Contrastes y comprobaciones

- [Separar un defecto de captura de un cambio de lectura](propagar.md)

[Mapa](../../../../MAPA.md)
