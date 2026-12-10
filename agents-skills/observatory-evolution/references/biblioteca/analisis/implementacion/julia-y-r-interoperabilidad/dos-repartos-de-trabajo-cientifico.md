# Dos repartos de trabajo científico

[Julia y R en un mismo observatorio](../../../../investigacion-observatorios/julia-y-r-interoperabilidad.md)


Los siguientes son diseños para contrastar sobre una captura y un conjunto de parámetros identificados. Sus productos recién adquieren valor probatorio cuando pasan los controles indicados.

### R estima demanda y JuMP evalúa ubicaciones

En R, estimá demanda por localidad y estrato con el diseño estadístico correspondiente. Validá contra observaciones reservadas, conservá denominadores y generá escenarios identificados por `escenario_id` y `localidad_id`, con estimación, unidades y regla con la que se propaga la incertidumbre. Construí la matriz de tiempos o costos de viaje sobre una red y corte declarados. Si modelás accesibilidad territorial, el insumo del optimizador debe conservar la escala y los IDs con que se construyó esa matriz. [Predicción y escalas de respuesta en GLM](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/predict.glm.html), [sf y transformación espacial](https://r-spatial.github.io/sf/reference/st_transform.html).

En Julia, usá JuMP para comparar soluciones bajo límites de capacidad, presupuesto y cobertura explícitos. Guardá estado de terminación, existencia y estado de una solución primal, objetivo, cota y brecha cuando el solucionador las ofrezca, asignaciones por ID y residuales de restricciones. Con un límite de tiempo y una solución factible, informá la brecha y la condición de terminación. En R, recalculá capacidad, costo y demanda asignada desde la tabla devuelta. Contrastá con una asignación base y escenarios que cambien demanda, accesibilidad y restricciones. Reportá cuántas ubicaciones cambian y cuál es la pérdida de cobertura si se descarta un supuesto. [Guía de estados y resultados de JuMP](https://jump.dev/JuMP.jl/stable/manual/solutions/).

### SciML simula una dinámica y R confronta sus trayectorias

Para un observatorio hídrico, R puede preparar series observadas de afluencia y nivel, con calidad de captura, tiempo efectivo y unidades. Julia puede resolver un modelo de balance con escenarios, condiciones iniciales y reglas de intervención explícitas. Definí una grilla de salida común por `escenario_id` e instante. Exportá estado de solución, algoritmo, tolerancias, horizonte logrado, eventos y trayectorias. Comprobá conservación cuando aplica, escala temporal, sensibilidad a tolerancias y cobertura de la ventana requerida. Una terminación anticipada puede ser un resultado del modelo y exige revisar qué horizonte se completó. [Opciones comunes de solucionadores](https://docs.sciml.ai/DiffEqDocs/stable/basics/common_solver_opts/), [estados de soluciones SciML](https://docs.sciml.ai/SciMLBase/stable/interfaces/Solutions/).

R cruza trayectorias con sensores por sitio e instante o una ventana acordada. Evaluá errores por estrato y períodos retenidos, y compará una hipótesis de dinámica con una explicación rival por cambio de cobertura o calibración. Si publicás una banda, explicitá si expresa incertidumbre de parámetros, dispersión de escenarios, error predictivo u otra fuente definida por el diseño. La banda lleva el método y el universo que la produjo. [Comportamiento de un gráfico de bandas en ggplot2](https://ggplot2.tidyverse.org/reference/geom_ribbon.html), [contraste de hallazgos](../../../../investigacion-observatorios/metodologias-de-descubrimiento.md).

---

[Mapa](../../../../MAPA.md) · doc.6d0c1764181447
