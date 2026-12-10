# Entrenar con pasado y puntuar un corte nuevo en Python

Prepará X_ref y X_futuro con columnas numéricas comparables y orden idéntico, una fila por ID. Reservá ID y disponibilidad fuera de la matriz. Ajustá imputación y codificación con pasado. Inspeccioná aparte tasas de faltantes y categorías nuevas. Si descartás filas, preservá su denominador. Elegí m entre dos y la cantidad de filas de referencia. Fijá árboles B y semilla s mediante la evaluación de estabilidad.

En un entorno que ya incluya scikit-learn verificá su versión y ejecutá en este orden. `from sklearn.ensemble import IsolationForest`. Luego `modelo = IsolationForest(n_estimators=B, max_samples=m, contamination="auto", random_state=s, n_jobs=1).fit(X_ref)`. Calculá `rareza = -modelo.score_samples(X_futuro)`. Mayor rareza queda primero. Para conservar política separada guardá `modelo.offset_` además del rango. Elegí desempate por ID antes del corte.

Verificá invariancia al permutar filas de puntuación y deshacer la permutación. Compará con referencia estacional, variación por semilla y una versión sin variables de proveedor. Si el ranking cambia solo por codificar etiquetas ordinalmente, reabrí representación. Congelá nombres y orden de columnas, versión, pesos, configuración y huella de ambas cohortes. El paquete documental funciona sin este motor opcional.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [OUT](https://scikit-learn.org/stable/modules/outlier_detection.html) · [IF](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)

## Decisiones relacionadas

- [Isolation Forest. Cuándo una observación fácil de aislar importa](../bosque.md)
- [Convertir un ranking de anomalías en una cola de revisión](../calibracion.md)
- [Combinar Python, R, Julia y una vista JavaScript](../../../../../../analisis/visual-y-redes/ecosistemas/intercambio.md)
- [Comprobar el mismo bosque entre motores](paridad.md)

---

[Mapa](../../../../../../../MAPA.md) · o.reproducir
