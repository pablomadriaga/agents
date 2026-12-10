# Qué haría cambiar un hallazgo

[Mapa de la biblioteca](../../MAPA.md) · [Identificabilidad](observacion-identificabilidad.md) · [Valor de observar](modelos-y-decisiones.md#valor-de-la-próxima-observación) · [Caso ejecutable](../cases/observacion-revisable.md)

Aplicá el procedimiento cuando una alerta, un hallazgo o una decisión pueda variar con el lector, el instrumento, los límites o la cobertura. Dos tareas cooperan. Intelligence caracteriza qué puede identificarse y propone la próxima observación. Evolution prueba el margen y registra el impacto de cambiar un instrumento.

## Contraste sobre la misma evidencia

1. **Fijá el hallazgo y la decisión.** Registrá población, unidad, período, denominador, regla y versión. Definí qué cuenta como cambio material. Un cambio de signo o de clasificación puede importar aunque el promedio apenas se mueva. La membresía importa para las salidas que muestran identidades.
2. **Elegí variaciones defendibles.** Usá tolerancias del instrumento, revisiones reales, reglas de inclusión alternativas o escenarios de datos faltantes con una interpretación concreta. Identificá cambios de definición que requieren enunciar otro hallazgo. Si variás varios parámetros, conservá combinaciones plausibles y las dependencias entre ellos. Las variaciones elegidas después de ver el resultado quedan como exploratorias.
3. **Buscá el punto de quiebre.** Congelá la captura y probá una variante por vez cuando quieras atribuir la diferencia al instrumento. Para cada variante guardá resultado, IDs o segmentos que explican el cambio y el artefacto derivado. Si encontrás una reversión, reportá la variante y la distancia en unidades con sentido. Si solo ejecutaste una rejilla, la conclusión se limita a las variantes probadas. Una distancia mínima exige una búsqueda exhaustiva en el espacio declarado o una cota demostrable.
4. **Compará ese margen con la incertidumbre real.** Si los recuentos son `a` y `b` con exposiciones `T₁` y `T₂`, y solo permitís omisiones en el segundo período, hacen falta `max(0, ceil(a × T₂ / T₁) − b)` incorporaciones para alcanzar o superar la primera tasa. En Ridgecrest, 113 y 78 con igual exposición implican 35 incorporaciones para igualar y 36 para invertir el signo. El contraste con una cota de omisiones defendible permite sostener o dejar abierto el descenso bajo ese escenario. Si ambos períodos o sus denominadores son inciertos, usá cotas sobre cada tasa. Cambiar el umbral o el tipo de magnitud cambia la población observable y merece un contraste propio. [Recibo reproducible](../cases/observacion-revisable.md).

## Observación que distingue explicaciones

Si dos mecanismos explican la misma evidencia y conducen a decisiones distintas, formulá predicciones observables para ambos y elegí una medición que las separe. En un padrón con aparentes cierres, compará expedientes omitidos con actos fechados de baja, un inventario independiente o inspección cuando interese el cese efectivo. Un caso positivo puede descartar una explicación extrema. Estimar una mezcla de mecanismos exige mayor cobertura y un criterio de muestreo. Registrá qué resultado de ese contraste cambiaría la interpretación y qué incertidumbre conservarías después.

## Salida reutilizable

Guardá `hallazgo_id`, versión, decisión, evidencia y alcance, variantes y justificación, margen o testigo del quiebre, IDs o particiones afectadas, supuestos, explicaciones compatibles, evidencia discriminante y acción. Usá un estado proporcional a la prueba, por ejemplo `estable_en_variantes_probadas`, `sensible` o `indeterminado_con_la_evidencia`. Si la evidencia ya es suficiente para un objetivo acotado, indicá el alcance y las condiciones bajo las que se volvería a revisar. [Traspaso](../impacto.md#registro-de-traspaso).

**Origen de la idea.** En la familia de cadenas de Bausch et al., una perturbación de rango uno escogida para alterar una cancelación exacta permite un criterio finito para la familia modificada. Esa es una afirmación de decidibilidad computacional. El procedimiento del Core aborda estabilidad de resultados observados e identificabilidad a partir de evidencia. En el observatorio, una muestra mayor de la misma fuente puede seguir siendo compatible con las mismas explicaciones rivales. [Preprint de Castilla-Castellano y Lucia, 9 de julio de 2026](https://arxiv.org/abs/2607.08686).

---

[Mapa](../../MAPA.md) · doc.6cc2ede3ecb78e
