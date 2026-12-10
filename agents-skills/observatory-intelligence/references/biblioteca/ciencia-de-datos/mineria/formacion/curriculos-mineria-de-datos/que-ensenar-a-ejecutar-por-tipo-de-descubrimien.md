# Qué enseñar a ejecutar por tipo de descubrimiento

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md)


### Preparación, coherencia y representación

Definí una fila por unidad y tiempo, un universo elegible y el momento en que cada campo estuvo disponible. Inventariá patrones de ausencia, cambios de cobertura, duplicados y conflictos de identidad. Ante un cruce, verificá la cardinalidad y registrá miembros sin correspondencia. En textos, imágenes o tablas dinámicas, guardá localizador, versión del extractor y confianza. Las variables derivadas heredan el corte temporal y la procedencia de los insumos. [Adquisición y gobernanza de datos en ACM](https://www.acm.org/binaries/content/assets/education/curricula-recommendations/dstf_ccdsc2021.pdf#page=71) · [Identidad, deduplicación y revisión](../../../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

### Patrones frecuentes, asociaciones y secuencias

Para patrones frecuentes, fijá qué cuenta como transacción, denominador y período. Registrá soporte, confianza y elevación de las reglas, compará con una frecuencia base y volvé a los IDs. Para secuencias y rezagos usá fecha válida y separación por entidad. Declará la unidad de cada rezago y controlá huecos y estacionalidad. Contrastá una regla prometedora en otras unidades o ventanas. Soporte alto puede deberse a exposición común o a duplicación en la captura. [Stanford CS246](https://web.stanford.edu/class/cs246/) · [Illinois CS412](https://courses.grainger.illinois.edu/CS412DS4/sp2026/)

### Escala, flujos y búsqueda aproximada

Para estados históricos completos, partí de una operación exacta sobre un corte reproducible. Para un flujo con memoria limitada, definí qué estimás, la ventana, el error tolerable y cómo tratás eventos tardíos. Para similitud en espacios grandes, usá recuperación aproximada como generación de candidatos y verificá coincidencias decisivas contra los originales. Medí acierto de candidatos, costo, latencia y memoria sobre casos con distinta densidad. Guardá semilla, partición y método de recomputación. [Minería a escala y flujos en CS246](https://web.stanford.edu/class/cs246/) · [Aprendizaje a escala en Berkeley MIDS](https://ischoolonline.berkeley.edu/data-science/curriculum/)

### Agrupamiento, anomalías y proyecciones

Para buscar grupos, fijá variables, escalado y distancia. Repetí con remuestreo, otras semillas y parámetros admisibles. Guardá qué registros permanecen juntos y cuáles cambian. Para detectar anomalías, definí una referencia temporal o contextual y contrastá cambios de formato, cobertura y estacionalidad. Una proyección sirve como punto de partida para volver a las variables originales. Registrá también resultados nulos para conocer el espacio explorado. [Illinois CS412](https://courses.grainger.illinois.edu/CS412DS4/sp2026/) · [Visualización interactiva en Carnegie Mellon](https://dig.cmu.edu/datavis-fall-2025/)

### Grafos, territorio y cambios por perspectiva

Registrá tipos de nodo y arista, dirección, peso, vigencia y origen de cada relación. Contrastá el grafo con una tabla de vínculos. Separá conectividad observada, exposición y causalidad. En un territorio, repetí tasas con unidades y denominadores defendibles. Al pasar de una capa a otra conservá el método de correspondencia y los IDs implicados. Si cambian grupos o relaciones por una redefinición de límites, dejá ese cambio registrado como resultado. [Stanford CS224W](https://web.stanford.edu/class/cs224w/) · [Inteligencia visual](../../../../../investigacion-observatorios/inteligencia-visual.md)

### Predicción, inferencia, contraste y seguimiento

Separá por tiempo, persona, sitio o red según lo que deba generalizar. Fijá una métrica dependiente de la decisión y contrastá contra una base simple. Para inferencia causal definí la intervención, la población, el desenlace y los supuestos que identifican el efecto. Si se probaron muchas perspectivas, preservá el registro de búsqueda y usá una reserva o corregí la multiplicidad según el diseño. Medí también calibración, cambios de distribución, rendimiento por segmento y costo de los errores después de publicar. [Data 102](https://data102.org/) · [Michigan, currículo aplicado](https://www.si.umich.edu/programs/master-applied-data-science/master-applied-data-science-curriculum) · [Carnegie Mellon, aprendizaje automático](https://www.cs.cmu.edu/~mgormley/courses/10601-s25/syllabus.html)

---

[Mapa](../../../../../MAPA.md) · doc.94af8be557b25d
