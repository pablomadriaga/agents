# Mezclas gaussianas y pertenencia incierta

Modelá la densidad como suma ponderada de componentes. En el paso de expectativa calculá responsabilidades proporcionales a peso por densidad. En el de maximización actualizá peso, media y covarianza con esas responsabilidades. Usá logaritmos y varios inicios. Una componente que colapsa sobre un punto puede inflar la verosimilitud. Regularizá e inspeccioná autovalores y masa efectiva.

Compará covarianzas esféricas, diagonales, compartidas o completas según datos disponibles y dependencia plausible. BIC penaliza parámetros dentro de modelos comparables sobre la misma transformación. Contrastá además densidad fuera de muestra y estabilidad. Una distribución sesgada puede requerir varias gaussianas para una sola población.

Publicá responsabilidades, casos con asignación ambigua y región de baja densidad total. Una responsabilidad casi uno lejos de todas las componentes puede ocultar un caso fuera del soporte.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html)

## Decisiones relacionadas

- [K-means y prototipos medios](prototipos/kmeans.md)
- [¿Los grupos sobreviven a otra muestra?](estabilidad.md)
- [¿Qué significa que dos casos se parezcan?](parecido.md)

---

[Mapa](../../../../MAPA.md) · o.mezcla
