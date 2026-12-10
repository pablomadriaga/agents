# 9. Minar, contrastar y versionar hallazgos

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


Durante la minería, mantené una [rama para preguntas que todavía no sabemos que debemos buscar](../../../../knowledge-core/reference/recorrido-de-investigacion.md#descubrimiento-y-revisión-adversarial) y prepará contrastes para el cierre. Las pistas conservan estado exploratorio hasta completar la comparación pertinente.

Usá **SQL y DuckDB** para preparar cortes y volver a los registros de una pista. Seleccioná el motor científico según si buscás anomalías, agrupamientos, cambios de régimen, patrones secuenciales o relaciones. Usá **R** para los contrastes que se ajusten al diseño. Aplicá **prerregistro de hipótesis y decisiones**, **atribución independiente de evidencia**, **control negativo**, **ajuste por causas comunes** y **análisis de sensibilidad a confusión omitida**. Aplicá **asignación aleatoria** y **aleatorización estratificada o por conglomerados** cuando el diseño y la unidad de asignación lo permitan.

Versioná hipótesis y hallazgos con alcance, procedencia, explicaciones rivales, supuesto decisivo y criterio de revisión. Separá los datos de exploración y confirmación por tiempo, fuente o unidad según la dependencia. El registro de **versionado de hipótesis y hallazgos** conserva también resultados nulos, hallazgos contradichos y efectos que quedaron indeterminados. [Descubrimiento adaptativo](../../../../knowledge-core/reference/inferencia-y-descubrimiento.md#descubrimiento-adaptativo) · [Atribución causal](../../../../knowledge-core/reference/inferencia-y-descubrimiento.md#atribución-causal)

---

[Mapa](../../../../MAPA.md) · doc.eb450db180ca0e
