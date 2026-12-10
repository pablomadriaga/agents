# Reconstruir qué se sabía al predecir

Guardá tiempo válido, primera disponibilidad y revisiones. Para cada origen t reconstruí la última edición accesible entonces. Exigí que las etiquetas de entrenamiento ya hubieran madurado. Separá datos para decidir de la edición final usada para juzgar. Un join con la última versión global filtra futuro.

Simulá orígenes sucesivos con ventana creciente si hay estabilidad o móvil si hay deriva. Elegí longitud dentro de un período anterior. Purgá ventanas con objetivos solapados entre ajuste y prueba. Para nuevas entidades reservá entidades completas además del tiempo.

Compará ingenuo estacional, cobertura de intervalos por horizonte y pérdida ligada a la decisión. Publicá distribución de errores por origen y cuántas predicciones faltaron. Verificá que modificar publicaciones posteriores deje idéntica la predicción anterior.

## Para profundizar

[Inferencia y descubrimiento](../../../../knowledge-core/reference/inferencia-y-descubrimiento.md) · [Identificabilidad, continuidad y recálculo de observaciones](../../../../knowledge-core/reference/observacion-identificabilidad.md) · [Medir qué cambiaría una conclusión y qué observación resolvería la duda](../../../../decisiones/modelos-y-observaciones/robustez-de-hallazgos.md) · [CV](https://otexts.com/fpp3/tscv.html)

## Decisiones relacionadas

- [Descubrir sin gastar la confirmación](../descubrimiento/reserva.md)
- [¿En qué orden ocurre y cuánto tarda?](../../mineria/patrones/secuencias.md)
- [Convertir un ranking de anomalías en una cola de revisión](../../mineria/anomalias/aislamiento/ensambles/calibracion.md)
- [Confirmar segmentos y rezagos en una reserva disjunta](../descubrimiento/prueba-de-signos-criterio.md)
- [Reemplazar un detector o modelo predictivo](../../../evolucion/instrumentos/analisis/modelo.md)

---

[Mapa](../../../../MAPA.md) · o.reloj
