# Distinguir pulso, cambio de nivel y deriva

Partí de residuos con estacionalidad y exposición modeladas. Para vigilancia acumulá S_t=max(0,S_anterior+r_t−k) en una escala fijada. Usá acumulador opuesto para caídas. Elegí tolerancia k por tamaño de cambio relevante y umbral por simulación de períodos sin cambio que conserve autocorrelación. Medí falsas alarmas por horizonte, demora y tiempo hasta reinicio.

Para reconstruir a posteriori compará pulso, escalón, pendiente y combinación con penalización por buscar múltiples cortes. Validá fuera del período que eligió la ruptura. Mostrá intervalo de fechas compatibles y sensibilidad a huecos, festivos y cambio de plantilla.

Si el cambio coincide con una migración, reconstruí la serie con lector fijo y revisá una señal externa. Si afecta muchas series con el mismo proveedor, investigá la dependencia compartida antes de contar confirmaciones.

## Para profundizar

[Inferencia y descubrimiento](../../../../knowledge-core/reference/inferencia-y-descubrimiento.md) · [Identificabilidad, continuidad y recálculo de observaciones](../../../../knowledge-core/reference/observacion-identificabilidad.md) · [Medir qué cambiaría una conclusión y qué observación resolvería la duda](../../../../decisiones/modelos-y-observaciones/robustez-de-hallazgos.md)

## Decisiones relacionadas

- [Algo se disparó el martes. ¿Respecto de qué normalidad?](../../mineria/anomalias/residuo.md)
- [¿Cambió por una intervención o por cómo medimos?](../causalidad/contraste.md)
- [Cruzar captura y versión de lector sin confundir causas](../../../evolucion/instrumentos/lectura/contraste/replay.md)

---

[Mapa](../../../../MAPA.md) · o.ruptura
