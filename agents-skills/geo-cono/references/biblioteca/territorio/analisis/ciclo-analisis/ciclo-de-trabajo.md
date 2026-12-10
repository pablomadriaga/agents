# Ciclo de trabajo

[Comprender, explorar, modelar y comunicar](../../../../vigente/references/ciclo-analisis.md)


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

---

[Mapa](../../../../MAPA.md) · doc.ad33d2580c6a16
