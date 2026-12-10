# Descubrimiento y visualización

[Mapa de la biblioteca](../MAPA.md) · [Adquisición](observacion.md) · [Cambios e impacto](impacto.md) · [Laboratorio](laboratorio.md)

**Entradas.** Pregunta o encargo de exploración, datos y procedencia, alcance, presupuesto de trabajo y criterio de utilidad. **Salidas.** Ruta científica, registro de vistas y análisis, hipótesis y contraste, y hallazgo versionado con su evidencia e incertidumbre.

Para segmentos y rezagos sobre CSV, usá el [instrumento ejecutable](descubrimiento-ejecutable.md). Registra el soporte y exporta la lista que Evolution puede confirmar sobre una reserva.

En una exploración abierta, aplicá la [rama de descubrimiento y la revisión adversarial](reference/recorrido-de-investigacion.md#descubrimiento-y-revisión-adversarial). Reservá presupuesto para observar aquello que podría formular una pregunta nueva. Registrá la señal, el dato que la originó, las dependencias compartidas y qué cambiaría si la pista se sostiene. Para las conclusiones que importan, formulá qué evidencia haría caer la explicación y ejecutá el contraste al cerrar la investigación.

1. **Perfilar antes de interpretar.** Identificar unidad, período, claves, denominadores, cobertura, faltantes y cambios de método. Si una ruptura coincide con un cambio de publicación, preservar ambos cortes para contrastar la cobertura anterior y posterior al cierre. Elegir perspectivas que los datos puedan sostener y registrar exclusiones.
2. **Seleccionar el instrumento por la pregunta.** Distinguir disciplina (campo), metodología (cómo investigar), algoritmo (procedimiento), implementación (paquete o motor versionado) y capacidad visual (qué puede inspeccionarse o seleccionarse). Si hay varias opciones, decidir por ajuste al método, supuestos y resultados de evaluación. R, Julia, Python, SQL o JavaScript son opciones de implementación según el trabajo.
3. **Explorar y registrar.** Empezar con referencias simples y combinar perspectivas con un presupuesto explícito. Registrar parámetros, filtros, unidades, decisiones de agregación, versiones, ramas examinadas y resultados negativos. Desde una vista, volver a las filas, series, zonas o aristas que originaron la pista.
4. **Formular y contrastar.** A partir de una pista, registrar afirmación, magnitud, alcance, hipótesis rivales y qué evidencia las distinguiría. Fijar contraste y umbral antes de abrir un corte reservado. Separar por tiempo, unidad, territorio u otra relación pertinente. Si no hay datos reservados o evidencia independiente, informar el resultado como exploratorio y qué falta. Controlar la multiplicidad y la selección adaptativa según el diseño de la investigación.
5. **Evaluar el hallazgo.** Registrar por separado relevancia para la pregunta, novedad frente al corpus consultado y solidez. Conservar incertidumbre, estado y contradicciones. Rastrear desde cada vista publicada al hallazgo y su evidencia. Dejar la pregunta siguiente junto con el criterio de parada de la ronda.

| Si estás buscando… | Método o vista inicial | Comprobación que importa |
|---|---|---|
| Anomalía o ruptura temporal | Línea base por período, distribuciones y series de residuos, o puntos de cambio si la resolución alcanza | Estacionalidad, versiones del lector, cobertura y calendario. |
| Relación o concentración territorial | Comparaciones por segmento, tasas y mapas con denominadores, o grafos de aristas trazables | Composición, unidades espaciales, claves duplicadas y origen de la arista. |
| Estructura multidimensional | Matriz de variables, coordenadas paralelas, heatmaps y reducción dimensional exploratoria | Sensibilidad a parámetros y reproducción en variables originales. |
| Comparar escenarios | Modelo y restricciones explicitados, análisis de sensibilidad, mapas o trayectorias con incertidumbre | Factibilidad, inferencia compatible con el diseño y significado de las bandas. |
| Relacionar varias vistas | Filtro común para un recorte, selección enlazada si el usuario necesita identificar los mismos casos entre vistas | Filas, denominadores, niveles de agregación y estado de selección reproducible. |

Para explorar con datos tabulares, [NIST EDA](https://www.itl.nist.gov/div898/handbook/eda/eda.htm) y [Programmatic EDA](https://github.com/nimrodfisher/data-analytics-skills) ofrecen referencias. Para formular hipótesis rivales, hay una [guía de K-Dense](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/docs/skill-guides/hypothesis-generation.md). [Vega-Lite](https://vega.github.io/vega-lite/docs/selection.html) documenta selecciones enlazables y [Dwork et al.](https://arxiv.org/abs/1506.02629) explican los riesgos de reutilizar un conjunto de contraste durante exploración adaptativa.

Para profundizar, consultá [Visual Intelligence](../investigacion-observatorios/inteligencia-visual.md), [Discovery Intelligence](../investigacion-observatorios/metodologias-de-descubrimiento.md) o [Ecosistemas científicos](../investigacion-observatorios/ecosistemas-cientificos.md). Volvé a [Evolución](evolucion.md) si el cambio de instrumento o método necesita una evaluación comparativa.

---

[Mapa](../MAPA.md) · doc.71ee07a6339aa4
