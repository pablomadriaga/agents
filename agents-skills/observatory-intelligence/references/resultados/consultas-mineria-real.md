# Observatory v0.4 · consultas sobre datos reales

Antecedente de otra edición. Para trasladar una cifra comprobá ensayo, corte, alcance, unidad y versión. El expediente y los insumos de prueba quedan en el laboratorio. Si falta la evidencia exacta indicá el vacío. Evitá repetir una consulta agotada sin una pista nueva.

Observatory sirvió para resolver las cuatro consultas con resultados verificables en sus dos sesiones. El control también resolvió las cuatro en las dos repeticiones. El hallazgo diferencial más consistente estuvo en comprobar si una conclusión se sostenía ante datos faltantes. Los mejores pronósticos en MAE mensual y en las horas de más demanda provinieron de dos controles distintos. Las dos corridas con Observatory mejoraron la referencia y quedaron entre ambos controles en al menos una de esas métricas. Esto no establece una ventaja predictiva para las skills.

| Consulta | Dos sesiones sin skills | Dos sesiones con Observatory |
| --- | --- | --- |
| Pronóstico | Compararon cronológicamente modelos de calendario contra la mediana. Una tuvo el mejor MAE total y la otra el menor MAE en picos. | Pronosticaron las 742 horas y validaron cronológicamente. Una documentó el retroceso de noviembre tras una selección previa; la otra explicitó que sus cortes históricos también sirvieron para seleccionar. |
| Rutas | Priorizaron EWR→RIC y JFK→CVG según sus respectivas referencias. Ambas midieron una explicación rival con datos de horarios o aerolínea. | Priorizaron LGA→MDW y LGA→FLL. Una mostró con datos cuánto cambia el exceso al comparar dentro de la misma aerolínea; la otra exigió cobertura del 95 % y al menos 30 vuelos de referencia por combinación de franja y aerolínea. |
| Islas | Separaron composición por especie, estratificaron por sexo/año y reportaron intervalos y ausencias. | Llegaron a la misma conclusión científica. Una sesión añadió la sensibilidad a las 32 asignaciones posibles de sexo entre cinco Adélie con masa y sexo desconocido. |
| Cruce | Verificaron igualdad de IDs, claves repetidas y condiciones de promoción y reversión. | Verificaron lo mismo y ambas cuantificaron cómo la ausencia de observación meteorológica podía cambiar la brecha de demoras. El contraste sigue positivo, entre 10,13 y 15,31 puntos, bajo todas las asignaciones de visibilidad a esos 1.528 vuelos con demora observada. |

Los cuatro agentes dejaron resultados reproducibles y testigos por fila. Las dos sesiones con Observatory citaron por caso referencias de visualización de redes, inferencia o evaluación de cambios. Esta observación es compatible con que las guías ayuden a registrar límites y a medir sensibilidad. Con dos ejecuciones por configuración, una sola reserva predictiva y preguntas que comparten corpus, la señal requiere más casos para atribuirse a las skills.

Una revisión independiente, con las 16 respuestas anonimizadas y los indicadores ya recalculados, las consideró satisfactorias según la rúbrica. No encontró fallos críticos de interpretación.

El uso que priorizaría es auditar cuánto resiste un hallazgo a cambios de referencia, datos faltantes o pérdida de soporte, y evaluar qué cambio de método se puede promover. Para aumentar el valor en descubrimiento, haría ejecutables esas comprobaciones para que se puedan aplicar sistemáticamente a muchas hipótesis y comparar con el agente base. En estos datos las guías no dieron una familia de modelos predictivos que superara de forma consistente al control.

## Qué respondió cada consulta

### Bicicletas

Se simuló una decisión de dotación anticipada con calendario disponible. Se entrenó con 16.637 horas observadas de Capital Bikeshare y se reservaron las 742 horas observadas de diciembre de 2012. La referencia de la mediana por hora y día laborable tuvo 69,81 alquileres de error absoluto medio, y 109,85 en las 75 horas de mayor demanda. La entrada de diciembre excluyó clima observado, casuales, registrados y total. El 24 de diciembre a las 04:00 y el 25 a las 03:00 quedaron fuera por falta de registro. El piloto evalúa las horas observadas. Bike Sharing · UCI.

| Sesión | Configuración | MAE total | MAE en horas de mayor demanda | Sesgo en esas horas |
| --- | --- | ---: | ---: | ---: |
| Mediana | Referencia común | 69,81 | 109,85 | -104,02 |
| bruma | Control | 65,01 | 49,03 | -3,16 |
| marea | Control | 57,96 | 83,89 | -73,07 |
| alerce | Observatory | 66,06 | 50,04 | 4,43 |
| junco | Observatory | 59,35 | 68,67 | -52,69 |

### Rutas

En el archivo hay 336.776 registros y 224 pares dirigidos origen/destino. El alcance de salida está limitado a tres aeropuertos del área de Nueva York. Una comprobación independiente, entre rutas con al menos 500 llegadas observadas por semestre y frente a las demás rutas del mismo origen, encuentra que EWR→RIC tuvo 48,2 % y 33,7 % de llegadas con al menos 15 minutos de demora, frente a 28,5 % y 23,8 %, respectivamente. Los IDs 448 y 27829 muestran demoras en los dos cortes. Usando el evento de demora de salida, EWR→RIC también registra un exceso de 17,20 y 7,06 puntos frente a las otras rutas de EWR. Los analistas usaron reglas distintas y por eso surgieron distintas prioridades. En LGA→MDW, el exceso de salida del segundo semestre era +11,18 pp al comparar por mes y hora los 1.052 vuelos. Al restringir a los mismos 744 vuelos con referencia dentro de la aerolínea, pasó a +6,24 pp con la referencia de mes y hora y a −0,19 pp al añadir aerolínea. Así se separa el efecto de cambiar la población comparada del de cambiar su referencia. La prioridad de auditoría dependerá del denominador, el costo, los horarios y las alternativas de las sesiones. Para estimar propagación harían falta secuencias completas y ordenadas de aeronaves y conexiones, además de horarios y causas que permitan examinar explicaciones comunes. Datos de vuelos.

### Islas

Biscoe promedia 4.716 g y Dream 3.713 g entre ejemplares con masa observada. Biscoe incluye Gentoo y Dream incluye Chinstrap. Adélie es la única especie común a las tres islas. En 146 Adélie con masa y sexo observados, ajustando por sexo y año, la diferencia Dream menos Biscoe es −17,6 g, con intervalo del 95 % de −142,9 a +107,8 g. La estimación depende del diseño observacional. No hay soporte para extender un efecto de isla a todas las especies. Palmer Penguins.

### Cruce de clima

Las dos claves enlazan exactamente las mismas 335.220 filas de vuelo con la misma fila meteorológica y dejan 1.556 sin pareja. El retraso de salida de al menos 15 minutos se observó en 4.204/12.015 vuelos con baja visibilidad y 68.340/314.978 en el resto, un contraste descriptivo de 13,29 puntos porcentuales. En la tabla meteorológica, la clave local duplica tres claves el 3/11/2013 a la 01:00 por el cambio de hora. Por ejemplo, EWR tiene los IDs 7319 y 7320 en los instantes UTC 05:00 y 06:00. Ningún vuelo del archivo toca esas claves. La igualdad histórica de resultados y la integridad del método candidato en nuevos datos son comprobaciones distintas. Datos meteorológicos.

## Evidencia y alcance

- Asignación de sesiones y fuentes y huellas.
- Resultados independientes, verificador de resultados y verificador de archivos y guías.
- Respuestas originales, scripts y tablas por sesión en Alerce, Junco, Bruma y Marea.
- La prueba no estima activación automática, costo de consulta ni aportes separados de Intelligence y Evolution.

## Decisiones relacionadas

- [Descubrir sin gastar la confirmación](../biblioteca/ciencia-de-datos/inferencia/descubrimiento/reserva.md)

---

[Mapa](../MAPA.md) · doc.dfdb4a2fb8247f
