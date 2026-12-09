# Calidad de capas y relaciones derivadas

[Volver a geo-cono](../SKILL.md) · [Cálculo geoespacial](geometria.md) · [Modelado y evidencia](modelado.md) · [Ejemplo verificable en R](casos.md#qué-relación-acredita-una-superposición)

## Índice

- [Aptitud de cada capa](#aptitud-de-cada-capa)
- [Compatibilidad entre capas](#compatibilidad-entre-capas)
- [Calidad de la relación resultante](#calidad-de-la-relación-resultante)
- [Cuándo corregir, limitar o retener](#cuándo-corregir-limitar-o-retener)

Una superposición combina representaciones. La relación que se publica exige una pregunta, capas aptas para esa pregunta y una operación con significado explícito. Por ejemplo, dos líneas pueden cruzarse en planta y representar una ruta sobre un puente y un cauce por debajo. El cruce XY es un resultado geométrico. La conectividad vial, la exposición al agua y la transitabilidad requieren sus propias evidencias.

## Aptitud de cada capa

Trabajá con un original identificable y una revisión de trabajo. Para la pregunta concreta, registrá cómo se comprobó la aptitud y qué parte del universo quedó fuera. Usá estas dimensiones cuando correspondan al producto. [ISO 19157‑1, calidad](https://committee.iso.org/sites/tc211/home/projects/projects---complete-list/iso-19157-1.html) · [OGC/W3C, publicación de datos espaciales](https://www.w3.org/TR/sdw-bp/).

| Dimensión | Verificación y contraprueba |
| --- | --- |
| Cobertura y completitud | Compará extensión, período y tipos esperados con lo recibido. Separá cobertura desconocida, resultado negativo, faltante y error de captura. Contrastá un área sin registros con otra conocida o con el universo declarado. |
| Identidad y consistencia | Revisá granularidad, claves, duplicados, objetos multipartes, geometrías inválidas y reglas topológicas del conjunto. Contá descartes antes y después. Un mismo establecimiento puede tener varias sedes válidas. |
| Calidad posicional | Buscá escala, resolución, exactitud y método de levantamiento. Usá referencias independientes cuando la decisión dependa de un borde fino. La resolución de la celda y el número de decimales describen propiedades distintas de la exactitud. |
| Calidad temática | Confirmá clases, códigos, unidades, denominadores y método de clasificación. Revisá cambios en la leyenda y categorías desconocidas. Si la fuente es un modelo, examiná errores por clase y zonas donde va a usarse. |
| Calidad temporal | Conservá vigencia o adquisición, publicación y captura. Verificá resolución temporal, cobertura, revisiones y compatibilidad con la fecha de la pregunta. |
| Representación de ráster | Inspeccioná CRS y referencia vertical cuando corresponda, grilla, bandas, unidad, escala, factor, NoData, máscara de calidad y huella efectiva. Probá una celda conocida y otra en borde o fuera de cobertura. |

## Compatibilidad entre capas

1. **Definí la relación y las poblaciones que unís.** Identificá entidades y versiones por separado. Anotá si la unión espera una correspondencia única, varias correspondencias válidas o una agregación. Verificá recuento de candidatos, coincidencias, empates, duplicados y registros sin contraparte. En un cruce por área, decidí cómo tratar polígonos superpuestos antes de sumar.
2. **Alineá significado y tiempo.** Comprobá que categorías, períodos y unidades representen fenómenos comparables. Registrá qué se pierde al traducir clases. Si modelás simultaneidad, verificá los intervalos relevantes. Una capa histórica puede servir de contexto de una actual cuando se conservan los dos ámbitos temporales.
3. **Alineá geometrías o grillas.** Usá el CRS, unidades y precisión que requiere el cálculo. Verificá ejes, validez, alineación de grilla, origen, extensión, resolución, máscara y soporte de cada motor. Reproyectá o remuestreá solo con un método adecuado. Para clases discretas preservá clases válidas y probá si cambia la distribución. Para mediciones continuas justificá el método y su efecto en los valores. Un remuestreo más fino conserva el límite informativo del dato original. [Operaciones vectoriales en sf](https://r-spatial.github.io/sf/reference/geos_binary_ops.html) · [Comparación de grillas en terra](https://rspatial.github.io/terra/reference/compareGeom.html) · [Remuestreo en terra](https://rspatial.github.io/terra/reference/resample.html).
4. **Medí en un dominio común.** En una comparación entre fechas, distinguí área objetivo, área observada por cada fuente, intersección con datos válidos y área desconocida. En estadísticas zonales declarale al porcentaje qué denominador usa y cómo contribuyen celdas parciales. Para evitar doble conteo, contrastá suma de fragmentos, superficie de la unión y total esperado. [Extracción zonal de terra](https://rspatial.github.io/terra/reference/extract.html).

## Calidad de la relación resultante

| Relación que querés afirmar | Control positivo y caso adverso |
| --- | --- |
| Solapamiento con superficie | Verificá el área de una intersección conocida. Un borde o vértice compartido solo da contacto de área cero. |
| Contención | Especificá si cuenta tocar el borde. Incluí un punto sobre el límite y otro en un hueco. |
| Proximidad | Probá puntos a ambos lados del umbral y registrá unidades, método y anclajes. Revisá candidatos en la banda de incertidumbre posicional. |
| Vínculo por nombre o categoría | Comprobá identificadores, autoridad, vigencia y granularidad. Probá un homónimo o una clasificación que cambió entre versiones. |
| Conectividad | Probá un cruce a distinto nivel, un enlace de red verdadero y una arista interrumpida. Guardá sentido, modo y estado según la pregunta. |
| Cambio o inferencia ambiental | Comprobá que la diferencia persista con una comparación compatible y que su interpretación se apoye en evidencia adicional. Incluí una modificación de máscara, resolución o clasificación que genere un falso cambio. |

Para relaciones sensibles al borde, ejecutá un contraste con una tolerancia, resolución o versión alternativa respaldada por la fuente. Diferenciá resultado estable, dependiente del supuesto, indeterminado y descartado con evidencia. Un fragmento estrecho puede ser un efecto geométrico o un objeto real. Guardá el original, la regla aplicada y qué cambia antes de corregir, disolver o excluir fragmentos. [DE‑9IM en PostGIS](https://postgis.net/docs/ST_Relate.html) · [GeoSPARQL, relaciones espaciales](https://docs.ogc.org/is/22-047r1/22-047r1.html) · [Estudio de propagación de error en superposición](https://onlinelibrary.wiley.com/doi/10.1111/j.1538-4632.2005.00585.x).

### Qué guardar por relación

- IDs y revisiones de ambas entradas, alcance, fecha o intervalo y relación consultada.
- Operación, parámetros, tolerancia, CRS y motor efectivo. Agregá grilla, resolución y tratamiento de NoData si aplica.
- Resultado, unidad, denominador y área de cobertura efectiva cuando existan. Identificá exclusiones y pruebas de borde.
- Estado de interpretación, evidencia y regla o modelo si hay inferencia. En una afirmación pública, agregá fuente y quién puede revisarla.

## Cuándo corregir, limitar o retener

- **Corregí** cuando el error tenga una solución justificable y trazable. Conservá entradas y compará resultados antes y después. Probá explícitamente que la limpieza mantiene lo que esa capa pretende representar.
- **Limitá** la salida al área, período, clase o resolución que las fuentes sostienen. Si la carencia es importante, mostrá su magnitud o el ámbito desconocido junto al resultado.
- **Retené** la relación como candidata o indeterminada cuando cambiar un supuesto plausible cambie la decisión, el dato no cubra la pregunta o falte la evidencia necesaria. Conservá ese estado con su causa, sin computarlo como ausencia, falsedad ni dato de valor cero.
