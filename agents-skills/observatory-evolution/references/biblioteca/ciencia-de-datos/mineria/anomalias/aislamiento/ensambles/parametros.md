# Elegir muestra, atributos y número de árboles

Variá tamaño m manteniendo fija la cohorte evaluada. Con prevalencia p y muestreo independiente, la probabilidad de omitir un subgrupo en un árbol es (1−p)^m. Sin reposición usá el cociente de combinaciones sin ese grupo sobre todas las combinaciones. Una muestra chica puede aislar un colectivo legítimo simplemente por escasez.

Aumentá árboles hasta estabilizar intersección de las listas revisables entre semillas y dispersión de posiciones cerca del corte. Variá fracción de atributos si abundan variables irrelevantes. Duplicar columnas correlacionadas altera su probabilidad de selección. Rotaciones y codificaciones categóricas pueden cambiar qué cortes resultan fáciles. Medí ese efecto.

Fijá corte operativo por separado. En implementaciones que usan contaminación para ubicar el umbral, ese parámetro expresa una política de etiquetado. Inferir prevalencia real a partir de la cuota sería circular. Conservá semillas, transformaciones y conjunto de referencia.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [OUT](https://scikit-learn.org/stable/modules/outlier_detection.html) · [IF](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)

## Decisiones relacionadas

- [Isolation Forest. Cuándo una observación fácil de aislar importa](bosque.md)
- [Convertir un ranking de anomalías en una cola de revisión](calibracion.md)

---

[Mapa](../../../../../../MAPA.md) · o.parametros
