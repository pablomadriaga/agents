# Compatibilidad entre capas

[Calidad de capas y relaciones derivadas](../../../../vigente/references/calidad-relaciones.md)


1. **Definí la relación y las poblaciones que unís.** Identificá entidades y versiones por separado. Anotá si la unión espera una correspondencia única, varias correspondencias válidas o una agregación. Verificá recuento de candidatos, coincidencias, empates, duplicados y registros sin contraparte. En un cruce por área, decidí cómo tratar polígonos superpuestos antes de sumar.
2. **Alineá significado y tiempo.** Comprobá que categorías, períodos y unidades representen fenómenos comparables. Registrá qué se pierde al traducir clases. Si modelás simultaneidad, verificá los intervalos relevantes. Una capa histórica puede servir de contexto de una actual cuando se conservan los dos ámbitos temporales.
3. **Alineá geometrías o grillas.** Usá el CRS, unidades y precisión que requiere el cálculo. Verificá ejes, validez, alineación de grilla, origen, extensión, resolución, máscara y soporte de cada motor. Reproyectá o remuestreá solo con un método adecuado. Para clases discretas preservá clases válidas y probá si cambia la distribución. Para mediciones continuas justificá el método y su efecto en los valores. Un remuestreo más fino conserva el límite informativo del dato original. [Operaciones vectoriales en sf](https://r-spatial.github.io/sf/reference/geos_binary_ops.html) · [Comparación de grillas en terra](https://rspatial.github.io/terra/reference/compareGeom.html) · [Remuestreo en terra](https://rspatial.github.io/terra/reference/resample.html).
4. **Medí en un dominio común.** En una comparación entre fechas, distinguí área objetivo, área observada por cada fuente, intersección con datos válidos y área desconocida. En estadísticas zonales declarale al porcentaje qué denominador usa y cómo contribuyen celdas parciales. Para evitar doble conteo, contrastá suma de fragmentos, superficie de la unión y total esperado. [Extracción zonal de terra](https://rspatial.github.io/terra/reference/extract.html).

---

[Mapa](../../../../MAPA.md) · doc.4d89ea488def15
