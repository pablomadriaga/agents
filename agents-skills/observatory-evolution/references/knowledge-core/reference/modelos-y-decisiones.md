# Modelos, escenarios y valor de observar

[Mapa de la biblioteca](../../MAPA.md) · [Atribución causal](inferencia-y-descubrimiento.md#atribución-causal) · [Identificabilidad](observacion-identificabilidad.md#identificar-qué-cambió)

Una simulación genera consecuencias bajo reglas elegidas. La investigación puede usarla para decidir qué observar después, comparar políticas bajo escenarios o localizar qué supuesto domina una recomendación. Cada uso necesita un alcance de evaluación distinto. La validación es una cuestión de adecuación al propósito y a los observables disponibles. [Oreskes, Shrader-Frechette y Belitz](https://blog.uvm.edu/tdonovan-vtcfwru/files/2020/08/Oreskes-et-al.-1994-1.pdf) · [Parker, Model Evaluation](https://www.cambridge.org/core/journals/philosophy-of-science/article/model-evaluation-an-adequacyforpurpose-view/CA91669E7CAC8BE4332A2B6D99BC9DB0)

## Escenarios y decisiones

**Pregunta.** ¿Qué decisión, comparación o observación cambiaría si el modelo fuera distinto? **Entradas.** Acciones, resultados que importan, observaciones, mecanismos plausibles, restricciones y horizonte. **Salida.** Comparación entre escenarios, condición que invierte la decisión y evidencia todavía necesaria.

1. Separá **verificación** de código y ecuaciones, **calibración** de parámetros y **evaluación** fuera de los datos usados para ajustar. Elegí observables ligados a la pregunta. Para un modelo territorial, un total de visitas puede calibrar volumen y dejar completamente abierta la distribución por zona o franja horaria. Reservá series, datos locales o mecanismos que separen las alternativas.
2. Separá **variación de las realizaciones**, **incertidumbre paramétrica** e **incertidumbre estructural**. Variar semillas estima dispersión bajo un modelo. Variar parámetros explora el interior de la familia. Cambiar reglas de comportamiento, límites del sistema o dependencia entre agentes prueba otras familias. Guardá las tres clases en el manifiesto, junto con unidades, semillas, condiciones iniciales, versión y tolerancias.
3. Elegí qué salidas comparar. Un promedio satisface algunas preguntas y puede ocultar extremos, tiempos de espera, desigualdad o pérdida territorial. Declarar una banda de cuantiles bajo un escenario especifica dispersión condicional. Una probabilidad de que ocurra el escenario exige evidencia adicional acerca de su distribución.
4. Compará acciones en los escenarios que sobreviven. Si hay probabilidades y costos defendibles, calculá pérdida esperada. Con incertidumbre profunda, mostrar una matriz de consecuencias, puntos de quiebre y un criterio como arrepentimiento máximo. Ese criterio declara una preferencia de decisión bajo incertidumbre. La selección del criterio también requiere justificación. [Marchau et al., Decision Making under Deep Uncertainty](https://link.springer.com/book/10.1007/978-3-030-05252-2)

Para un primer tamiz, variar un parámetro por vez puede explicar un efecto local. La sensibilidad global permite explorar interacciones a escala de todo el dominio. Los índices clásicos de Sobol deben interpretarse respecto de la distribución conjunta usada y sus supuestos. Con entradas dependientes hay que justificar el método de atribución. [Saltelli et al., medida de sensibilidad global](https://www.andreasaltelli.eu/file/repository/Saltelli_Technom.pdf)

**Contraejemplo sintético.** Dos modelos reproducen 100 visitas diarias en una zona. El primero espera 80 al mediodía y 20 a la tarde. El segundo espera 20 y 80. Si la decisión es programar la capacidad horaria y el costo de quedar corto crece en el pico, el ajuste al total deja la decisión indeterminada. La medición útil es un conteo por franja horaria en condiciones comparables. Duplicar el número de totales diarios puede afinar el promedio sin identificar el pico.

**Elección de instrumentos.** Para una regla de asignación explícita, comenzar por una formulación y solución de referencia, como enumerar las acciones de un caso pequeño. Para mecanismos de interacción y trayectoria, contrastar una simulación basada en agentes contra una aproximación agregada que también explique el total. Evaluar por predicciones que difieran y por los límites del modelo. Interactuar con distribuciones, perfiles temporales o escenarios puede descubrir los puntos donde se invierte el orden de las políticas. [Ecosistemas de ejecución](../../investigacion-observatorios/ecosistemas-cientificos.md) · [Interacción como evidencia](visual-y-redes.md#interacción-como-evidencia)

## Valor de la próxima observación

**Pregunta.** Si el observatorio puede ampliar solo una fuente, ¿qué observación tiene mayor posibilidad de cambiar una decisión en forma justificada? **Entradas.** Explicaciones rivales, acciones, pérdidas por acción y estado, costo y calidad esperada de las mediciones. **Salida.** Qué observar primero, en qué supuestos se basa y qué hacer si la medición llega incompleta.

Sea (S) el conjunto de estados, (a) una acción y (L(a,s)) su pérdida. Antes de observar (Z), el riesgo mínimo esperado es (R_0=\min_a \mathbb{E}[L(a,S)]). Después de una medición, el riesgo que queda es (R_1=\mathbb{E}_Z[\min_a \mathbb{E}[L(a,S)\mid Z]]). El valor de la información muestral es (R_0-R_1) antes de pagar la medición. La diferencia sirve cuando las probabilidades y pérdidas se interpretan en un mismo modelo de decisión. Compará también el costo de no actuar, la reversibilidad y el tiempo en que la información sigue siendo pertinente. [Valor de la información muestral, Fenwick et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7373630/)

**Ejemplo sintético que cambia una actualización.** Hay una caída en registros publicados. Se consideran dos estados, baja real (R) con probabilidad 0,4 y pérdida de cobertura (C) con probabilidad 0,6. Actualizar las bajas cuesta 9 si era (C) y 0 si era (R). Mantener el estado vigente cuesta 6 si era (R) y 0 si era (C). Los costos son unidades de decisión ficticias.

| Decisión o lectura | Cálculo | Resultado |
|---|---|---|
| Mejor acción antes de medir | Comparar actualizar (0,6×9\) con conservar (0,4×6\). | Conservar, pérdida esperada **2,4**. |
| Revisión independiente positiva | (P(+\mid R)=0,8\), (P(+\mid C)=0,1\). La probabilidad de baja real dado positivo es (0,32/(0,32+0,06)≈0,842\). | Actualizar si la probabilidad de (R) supera (9/(9+6)=0,6\). La supera. |
| Revisión independiente negativa | La probabilidad de baja real dado negativo es (0,08/(0,08+0,54)≈0,129\). | Conservar. |
| Pérdida esperada con revisión | Falsos positivos (0,06×9\) y falsos negativos (0,08×6\). | **1,02** antes del costo. Valor bruto **1,38**. |
| Revisión que comparte el sesgo de la fuente | Si (P(+\mid C)\) sube a 0,4, un positivo lleva a (0,32/(0,32+0,24)≈0,571\). El negativo queda también por debajo del umbral. | Conservar en ambos casos. El valor para esta decisión es **0**. |

Una revisión independiente de costo 1,10 sería útil bajo los primeros supuestos. Si la cota de error del nuevo canal cruza el umbral de interés, repetir el cálculo bajo ambos extremos. Si las probabilidades son desconocidas, contrastar explícitamente cuándo cada observación puede separar los estados. Conviene buscar canales con mecanismos de registro distintos y documentar su dependencia. [Identificabilidad de observaciones](observacion-identificabilidad.md#identificar-qué-cambió)

## Decisiones relacionadas

- [Buscar lo que todavía no se sabe preguntar](../../biblioteca/ciencia-de-datos/descubrimiento/diseno/adversaria.md)
- [Representar un fenómeno en capas que puedan discrepar](../../biblioteca/ciencia-de-datos/descubrimiento/diseno/perspectivas.md)
- [Qué observación conviene comprar o recuperar primero](../../biblioteca/ciencia-de-datos/descubrimiento/diseno/valor.md)

---

[Mapa](../../MAPA.md) · doc.d74ca4fd1db0ad
