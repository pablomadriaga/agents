# 2. Cruzá con cardinalidad comprobada

[pandas para observatorios](../../../../investigacion-observatorios/pandas-para-observatorios.md)


Escribí el grano a ambos lados antes de elegir las llaves. Para una tabla de mediciones que suma atributos de un catálogo, la relación esperada suele ser muchas mediciones a una fila de catálogo por clave. Si el catálogo tiene vigencias, resolvé qué versión aplica a cada medición según la fecha efectiva y verificá que los intervalos por clave sean disjuntos. Separá por regla de negocio las claves incompletas antes del cruce. pandas puede emparejar claves nulas entre ambos lados. [Documentación de merge](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html).

- Usá `validate` para exigir la cardinalidad. En el ejemplo, una validación muchos a uno comprueba que las claves del catálogo son únicas. Para datos uno a uno, exigí unicidad en ambos lados. Si la relación muchos a muchos es deliberada, estimá cuántas filas producirá cada clave multiplicando las ocurrencias de izquierda y derecha. Verificá el total y el sentido del cruce antes de materializarlo. [Cardinalidad en merge](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html), [guía de combinaciones](https://pandas.pydata.org/docs/user_guide/merging.html).
- Usá `indicator` para contar coincidencias y huérfanos. Un cruce izquierdo registra miembros de la izquierda y coincidencias. Para medir claves sobrantes del catálogo, hacé una conciliación aparte con los universos de claves. Compará cantidad de filas, claves únicas, IDs sin vínculo y agregados sensibles antes y después del cruce. Un cruce izquierdo muchos a uno sobre el universo aceptado debe conservar su cantidad de filas. [Indicador de procedencia del cruce](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html).
- Fijá la acción por umbral. Una dimensión con claves repetidas donde se declaró unicidad bloquea la publicación. Si se permite un porcentaje de huérfanos, medilo por período, localidad y fuente, preservá esos IDs y verificá cómo impactan en el denominador de cada indicador. La igualdad de filas al salir deja pendiente verificar el alcance observado. [Controles de cobertura](../../../../investigacion-observatorios/monitoreo-incremental.md).

---

[Mapa](../../../../MAPA.md) · doc.e6971bbdf1b132
