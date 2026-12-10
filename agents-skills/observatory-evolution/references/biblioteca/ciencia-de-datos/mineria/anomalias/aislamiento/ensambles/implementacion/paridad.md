# Comprobar el mismo bosque entre motores

Distinguí reentrenar el mismo método de puntuar el mismo artefacto. Para lo segundo necesitás por árbol atributos efectivos, umbrales con precisión, convención de igualdad, hijos, tamaños de hoja, tamaño de muestra y función exacta de corrección de longitud. Si el motor carece de exportación compatible, conservá su ejecución como servicio o lote versionado y transferí resultados con IDs.

Para auditar, seguí cada fila desde raíz. Contá aristas recorridas y sumá corrección de hoja. En la formulación armónica para n>1, en R se obtiene con `2*sum(1/seq_len(n-1))-2*(n-1)/n` y en Julia con `2*sum(1 ./ (1:(n-1)))-2*(n-1)/n`. Para n=1 usá cero. Algunas implementaciones aproximan la suma armónica. Registrá fórmula efectiva antes de exigir paridad. Promediá longitudes antes de la transformación exponencial.

Contrastá igualdad exacta en umbral, vecinos inmediatamente a ambos lados, constantes y nulos según contrato. Localizá el primer nodo divergente antes de comparar promedios. Para bosques reentrenados compará estabilidad de selección, pérdidas y sesgo por estrato. El mismo número de semilla entre R y Julia deja abiertos generación aleatoria y orden de muestras.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [OUT](https://scikit-learn.org/stable/modules/outlier_detection.html) · [IF](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)

## Decisiones relacionadas

- [Entrenar con pasado y puntuar un corte nuevo en Python](reproducir.md)
- [Combinar Python, R, Julia y una vista JavaScript](../../../../../../analisis/visual-y-redes/ecosistemas/intercambio.md)
- [Componer pandas, R, Julia y Quarto con contratos](../../../../../../analisis/visual-y-redes/ecosistemas/publicacion-reproducible-criterio.md)

---

[Mapa](../../../../../../../MAPA.md) · o.paridad
