# 8. Analizar las capas de realidad

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


Armá cortes compatibles con **SQL y DuckDB**. Prepará la **validación cruzada de perspectivas del observatorio** para el cierre. Usá **NetworkX** para **análisis de redes y centralidad**, **R** para métodos estadísticos como **autocorrelación espacial** y **RCall.jl** cuando los integres en Julia. Usá **Julia con DifferentialEquations.jl** para modelos dinámicos con ecuaciones diferenciales. Elegí **JuMP** y un solucionador adecuado cuando la decisión exija una optimización con restricciones.

El diseño debe permitir al menos quince capas configurables. Incluí tipos para entidades, acontecimientos, tiempo, territorio, vínculos, flujos, población y exposición, mediciones, procesos, intervenciones, recursos, infraestructura, normas, resultados y escenarios. Registrá en cada capa unidad, universo, período válido, fecha de observación, escala, cobertura, denominador, incertidumbre y tipo de evidencia observada, derivada o simulada. Versioná la correspondencia entre capas y mantené explícitos los miembros sin correspondencia. Medí en qué escalas o perspectivas cambia el resultado. [Capas de realidad y perspectivas](../../../../knowledge-core/reference/observacion-identificabilidad.md#capas-de-realidad-y-perspectivas) · [Simulación y optimización con Julia](../../../analisis/implementacion/composicion/simulacion-y-optimizacion-con-julia.md)

---

[Mapa](../../../../MAPA.md) · doc.287c53c5cc9c9c
