# Comprender, explorar, modelar y comunicar

[Volver a geo-cono](../SKILL.md) · [Calidad de capas](calidad-relaciones.md) · [Herramientas de análisis](herramientas-analisis.md) · [Infraestructura de conocimiento](infraestructura-conocimiento.md)

## Índice

- [Ciclo de trabajo](#ciclo-de-trabajo)
- [De la exploración a la inferencia](#de-la-exploración-a-la-inferencia)
- [Gramáticas y principios](#gramáticas-y-principios)
- [Diseño de mapas temáticos](#diseño-de-mapas-temáticos)

## Ciclo de trabajo

Adaptá el marco presentado en las láminas del usuario a una pregunta territorial y a una decisión que la respuesta pueda afectar. Anotá qué resultado esperás, qué evidencia podría cambiarlo y qué limitación debería llegar al lector.

| Paso | Trabajo | Cuándo volver atrás |
| --- | --- | --- |
| Importar | Recuperá y conservá datos tabulares y espaciales de la IDE, sensores, imágenes, relevamientos, BIM, IoT o registros. Fijá versiones, fuentes, esquemas y cobertura. | La descarga está incompleta, el universo difiere del anunciado o no hay forma de identificar la revisión. |
| Comprender la estructura | Establecé qué representa cada fila, variable y unidad observada. Pasá a una estructura consistente de tablas por unidad de observación. Vinculá por IDs con otras tablas o geometrías. | Una unión multiplica filas inesperadamente, el mismo código designa objetos distintos o una fila mezcla períodos o escalas. |
| Comprender calidad y significado | Revisá faltantes, duplicados, atípicos, geometrías, CRS, leyenda, unidades y supuestos. Contrastá metadatos, linaje, vocabulario y aptitud para la pregunta. Registrá cambios y conservá valores originales. | Un valor atípico puede ser un hallazgo real o un error. Volvé a la fuente antes de corregirlo. Si cambia una definición, reconsiderá la comparación. |
| Explorar | Usá mapas y resúmenes conjuntos para relevar coberturas, distribuciones, relaciones, anomalías y estructura espacial o temporal. Contrastá más de una escala cuando el resultado dependa del recorte. | Un patrón aparece solo en un límite, período, clase, escala o agrupamiento. Verificá calidad, denominador y cobertura antes de explicarlo. |
| Modelar e inferir | Escribí la hipótesis o regla. Elegí análisis geométrico, modelo estadístico, ML o simulación según la pregunta. Fijá insumos, parámetros, hipótesis, comparación básica y criterio de validación. | Los residuos se agrupan, falla una región retenida, aparecen relaciones imposibles o el resultado depende de una elección poco defendible. Volvé a explorar y, si corresponde, a revisar los datos. |
| Comunicar y revisar | Entregá resultado, mapa o gráfico, fuentes, fechas, incertidumbre, método y vías de corrección. Una observación respaldada puede corregir la fuente, el modelo o la visualización. | El lector interpreta exposición como afectación o vacío como ausencia. Revisá los supuestos analíticos y el diseño de la salida. |

La retroalimentación entre **explorar y modelar** es explícita. Los errores de un modelo indican dónde mirar. Los hallazgos exploratorios dan hipótesis para el siguiente ensayo. Registrá qué cambió, qué alternativa probaste y qué evidencia externa o reservada permite evaluar la mejora. Si usaste datos de validación para ajustar el método, reservá otros para la siguiente evaluación independiente. El ciclo mejora cuando explica un fallo, reduce ambigüedad o sostiene una conclusión en nuevos casos.

## De la exploración a la inferencia

- **Explorar relaciones.** Compará mapas de insumos, cobertura y candidatos con tablas de frecuencias, histogramas, series y distribuciones de errores. Si el mapa enseña un patrón inesperado, inspeccioná las entidades concretas y el efecto de cambiar los límites o la escala de agregación.
- **Explicar y predecir.** Una regla como la de la lámina, que combina pendiente y pérdida de bosque para evaluar riesgo, se registra como hipótesis o regla de escenario. Guardá fuente, dominio y sensibilidad de cualquier umbral. Contrastá precipitación, topografía, exposición y otras explicaciones que correspondan. Para sostener una afirmación causal, diseñá y documentá una evaluación compatible con esa afirmación.
- **Validar donde se usará.** Si el objetivo es generalizar a nuevas zonas o fechas, retené unidades espaciales o temporales coherentes, como subcuencas completas o períodos separados. Elegí la partición según el uso previsto y justificá buffers o separación cuando correspondan. Compará contra una base sencilla. Informá error por zona, clase y condición de cobertura. [Roberts et al., validación con estructura espacial o temporal](https://florianhartig.github.io/publications/roberts2017cross/).
- **Entregar salidas diferenciadas.** Conservá qué valores se observaron, cuáles se calcularon, cuáles fueron estimados y cuáles describen un escenario. Vinculá cada resultado al método, período y fuente que permiten revisarlo. [Tipos de resultados](infraestructura-conocimiento.md#qué-aporta-el-razonamiento-geográfico).

## Gramáticas y principios

| Base | Aplicación |
| --- | --- |
| Datos ordenados y gramática de transformación | Definí variable, unidad y tabla. Registrá filtros, agrupaciones, agregados y uniones con su cardinalidad. [Wickham, Tidy Data](https://www.jstatsoft.org/article/view/v059i10) · [dplyr, uniones](https://dplyr.tidyverse.org/reference/join.html) |
| Operaciones geométricas | Expresá el problema como un conjunto de predicados, transformaciones y mediciones. Separá selección por relación de construcción de la geometría resultante. [sf, predicados](https://r-spatial.github.io/sf/reference/geos_binary_pred.html) · [sf, operaciones](https://r-spatial.github.io/sf/reference/geos_binary_ops.html) |
| Álgebra de mapas | Elegí operaciones locales por celda, focales por vecindad, zonales por unidad o globales según la pregunta. Conservá grilla, extensión, tratamiento del borde y NoData. [Tomlin, GIS and Cartographic Modeling](https://www.esri.com/en-us/esri-press/browse/gis-and-cartographic-modeling) |
| Gramática de gráficos | Documentá datos, estética, geometría, escala, proyección, facetas y agregación estadística. Construí visualizaciones exploratorias cambiando una decisión por vez cuando la estés comparando. [Wilkinson, The Grammar of Graphics](https://link.springer.com/book/10.1007/0-387-28695-0) · [Wickham, gramática por capas](https://vita.had.co.nz/papers/layered-grammar.html) |
| Semiología gráfica y comunicación visual | Elegí variables visuales según la naturaleza del dato. Priorizá comparaciones legibles, contexto, escala y procedencia. Incorporá etiquetas y contraste para poder interpretar el mapa sin depender solo del color. [Bertin, Semiology of Graphics](https://www.esri.com/en-us/esri-press/browse/semiology-of-graphics-diagrams-networks-maps) · [Tufte, The Visual Display of Quantitative Information](https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/) |

## Diseño de mapas temáticos

El análisis espacial estima distribuciones, relaciones y patrones. La cartografía temática traduce el resultado a una representación legible. Guardá la tabla o capa de resultados y sus parámetros junto con el mapa. Acordá período, escala y unidad a mostrar.

| Qué querés comunicar | Decisión de representación y prueba |
| --- | --- |
| Categorías nominales | Usá clases distinguibles y una leyenda clara. Verificá que categoría desconocida y área sin cobertura se reconozcan. |
| Totales y tasas | Usá símbolos proporcionales para totales cuando ayuden a comparar magnitudes. Para una coropleta de tasas, explicitá denominador y período. En comparaciones entre años, fijá cortes o documentá el cambio de criterio. |
| Cambio con dirección | Usá una escala divergente centrada en un valor con significado, como cero para cambios con signo. Indicá unidades, fechas y grado de comparabilidad. |
| Resultado incierto o fuera de cobertura | Mostrá cobertura y estado de inferencia, con etiquetas o patrones legibles. Incluí una vista tabular si una decisión requiere recuperar valores y evidencias exactas. |
| Comparación antes y después | Conservá grilla o unidad territorial comparable y leyenda consistente. Incluí áreas descartadas y explica si se debieron a nube, cambios de límite u otra condición. |

El mapa final debe hacer visible la diferencia entre un resultado y su base. Por ejemplo, «tramo próximo a una mancha observada» y «tramo cerrado a la hora consultada» llevan evidencias distintas y deben distinguirse en leyenda, detalles y tabla. [Caso de la crecida](casos.md#cómo-pasar-de-las-capas-a-una-decisión-después-de-una-crecida).
