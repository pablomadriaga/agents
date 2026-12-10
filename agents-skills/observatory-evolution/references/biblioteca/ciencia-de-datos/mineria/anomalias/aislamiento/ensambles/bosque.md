# Isolation Forest. Cuándo una observación fácil de aislar importa

En cada árbol se submuestrean casos y se divide al azar una característica separable mediante un corte dentro de su rango. Un caso separado en pocos cortes tiene trayecto corto. Al truncar una hoja con varios casos se suma una estimación de longitud residual. La formulación clásica usa 2 elevado a −E[h]/c(m), donde m es tamaño de submuestra y c(m) la longitud media de búsqueda infructuosa en un árbol aleatorio. Para m>1, c(m)=2H(m−1)−2(m−1)/m, con H suma armónica. Un valor mayor indica aislamiento bajo esta convención. Verificá orientación y escala del motor.

Funciona si una minoría es fácil de separar en los atributos elegidos. El bosque carece de un reloj implícito. Construí rezagos y residuos causales si importa contexto temporal. Excluí identificadores arbitrarios. Registrá faltantes y calidad del lector en una vista paralela para reconocer anomalías del instrumento.

Contrastá contra mediana estacional y rareza local bajo igual número de revisiones. Si solo sobrevive el proveedor con menos registros, medí exposición y repetí por estrato. Una puntuación ordena candidatos. Para atribuir causa hacen falta observaciones adicionales.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [OUT](https://scikit-learn.org/stable/modules/outlier_detection.html) · [IF](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)

## Decisiones relacionadas

- [Elegir muestra, atributos y número de árboles](parametros.md)
- [Convertir un ranking de anomalías en una cola de revisión](calibracion.md)
- [Explicar un aviso sin atribuir causas espurias](explicacion.md)
- [Algo se disparó el martes. ¿Respecto de qué normalidad?](../../residuo.md)
- [Entrenar con pasado y puntuar un corte nuevo en Python](implementacion/reproducir.md)
- [Rareza local entre vecinos de densidad desigual](../../lof.md)

---

[Mapa](../../../../../../MAPA.md) · o.bosque
