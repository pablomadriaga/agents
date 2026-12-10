# ¿Hay autocorrelación global?

Con z centrada, n unidades y S suma de pesos, I = (n/S)·(zᵀWz)/(zᵀz). Verificá orden exacto de IDs, diagonal, filas sin vecinos y variación positiva. Una serie constante deja I indefinido. Bajo permutación simple con diagonal cero la esperanza es −1/(n−1).

Para alternativa positiva fijada, permutá valores sobre el grafo fijo si son intercambiables. Con B sorteos y b estadísticas al menos tan grandes usá (b+1)/(B+1). Declará cola, semilla y restricciones. Si población, varianza o exposición cambian sistemáticamente, justificá bloques o simulá bajo un modelo que conserve esas diferencias. Para residuos considerá reajustar el modelo por réplica.

Un promedio global puede ocultar regiones opuestas. Informá sensibilidad a W y puntos influyentes. Usá `python scripts/territorio.py moran archivo.json` para contraste simple de cola superior sobre matriz explícita.

## Para profundizar

[Comprender, explorar, modelar y comunicar](../../../../../vigente/references/ciclo-analisis.md) · [Herramientas de análisis geoespacial](../../../../../vigente/references/herramientas-analisis.md) · [GLOBAL](https://geodacenter.github.io/workbook/5b_global_adv/lab5b.html)

## Decisiones relacionadas

- [Qué lugares deberían influirse](pesos.md)
- [Localizar agrupaciones y valores discordantes](local.md)
- [¿El patrón depende de la división territorial?](../escala.md)

---

[Mapa](../../../../../MAPA.md) · g.moran
