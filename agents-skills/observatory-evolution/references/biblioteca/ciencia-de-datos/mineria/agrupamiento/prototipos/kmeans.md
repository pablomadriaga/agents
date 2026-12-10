# K-means y prototipos medios

Minimizá la suma de distancias euclídeas al cuadrado hasta el centro asignado. Alternar asignación y media reduce esa pérdida hasta una solución local. Los centros pueden representar combinaciones imposibles. Comprobá que promediar los atributos tenga sentido. Ajustá escalas en la referencia y guardalas para futuros cortes.

Probá varios k compatibles con el uso, varias inicializaciones separadas y semillas registradas. Compará distribución de inercia, tamaños, dispersión interna y asignaciones entre reinicios. La inercia cae al aumentar k aun sin grupos naturales. Revisá centros vacíos y casos casi equidistantes. Para flujo por lotes actualizá por conteo y auditá sensibilidad al orden y a la deriva.

En grupos curvos o con dispersiones muy distintas, inspeccioná cortes artificiales del grupo ancho. Compará contra densidad. Para explicar cada centro adjuntá miembros cercanos reales y los casos que cambiarían de grupo al variar escala.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html)

## Decisiones relacionadas

- [¿Qué significa que dos casos se parezcan?](../parecido.md)
- [Medoides cuando el representante debe existir](medoides.md)
- [¿Los grupos sobreviven a otra muestra?](../estabilidad.md)
- [Mezclas gaussianas y pertenencia incierta](../mezcla.md)

---

[Mapa](../../../../../MAPA.md) · o.kmeans
