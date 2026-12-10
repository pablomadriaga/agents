# Revisar una versión de red y la robustez del hallazgo

ID `obs.evolucion.grafos`

## Aislar qué cambió
Cotejá nodos, aristas por identidad y clave, vigencia, dirección, pesos, cobertura y tratamiento de faltantes. Fijá el universo, cortes, seeds y funciones. Variar el layout con la red fija prueba sensibilidad visual.

## Contrastar
1. Reconstruí las dos versiones desde insumos versionados. Alineá nodos y distinguilos de ausencias de cobertura.
2. Compara medidas bajo dimensiones constantes. En comunidades medí coasignación o concordancia de particiones con el mismo universo. En rutas revisá factibilidad y costo para el mismo par, y rastreá aristas que hacen cambiar el resultado.
3. Variá cada decisión en forma aislada e inspeccioná el umbral donde cambia una conclusión. Para diferencias por cobertura, calculá cotas o declaralas indeterminadas.
4. Entregá dependencia hacia mapas, tableros o hallazgos. Definí qué se retiene, qué se recalcula y qué observación adicional separa las hipótesis.

## Prueba adversa
Un reemplazo de arista conserva tamaño o grado medio pero altera un puente. La comparación tiene que detectar el cambio de miembros y explicar su efecto en la decisión.

## Fuentes y rutas relacionadas

[visual-y-redes.md](../../../../../knowledge-core/reference/visual-y-redes.md) · [robustez-de-hallazgos.md](../../../../../knowledge-core/reference/robustez-de-hallazgos.md) · procedimiento-previo.md · Requiere [obs.redes.temporal](../../redes/orden-de-eventos-criterio.md) · Complementa [obs.evolucion.linaje](../../../../evolucion/decision/linaje/recalculo-selectivo-criterio.md)

## Decisiones relacionadas

- [Caminos imposibles en el grafo agregado](../../redes/temporal.md)
- [¿Un intermediario conecta comunidades o solo comparte un emisor masivo?](proyeccion_bipartita.md)

---

[Mapa](../../../../../MAPA.md) · obs.evolucion.grafos
