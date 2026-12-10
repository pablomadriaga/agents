# Distinguir conectividad agregada de caminos temporales

ID `obs.redes.temporal`

## Modelado
Conservá tablas de nodos y aristas con ID, dirección, multiplicidad, timestamp, peso y procedencia. Elegí Graph, DiGraph o variantes Multi según esa semántica. Separá costo, duración, capacidad y afinidad: los algoritmos no los interpretan de la misma manera.

## Cálculo
1. Fijá el corte y el universo, incluidos aislados. Reconstruí el grafo desde tablas. Medí componentes, grado y métricas pertinentes; en una red dirigida declarálos de entrada y salida. Si hay componentes, reportá alcance y diámetro por componente.
2. Un camino temporal exige que cada salida siga a la llegada anterior. Ordená eventos por tiempo y definí política para empates y demora. Compará con la proyección agregada y recuperá los IDs de las aristas utilizadas.
3. En pesos de costo no negativos probá ruta mínima frente a un pequeño control conocido. Si hay pesos de afinidad, definí una transformación con unidad justificada. En comunidades compará membresías bajo variación de semillas, pesos y resolución.
4. Fijá layout y semilla al contrastar grafos. Probá variar solo el dibujo para distinguir agrupamiento visual de estructura.

## Salida
Tablas, versión de librería, parámetros, conjuntos de nodos y aristas, resultado y sensibilidad. Un camino estático solo constituye candidato para verificar temporalidad.

## Fuentes y rutas relacionadas

[visual-y-redes.md](../../../../knowledge-core/reference/visual-y-redes.md) · procedimiento-previo.md · Complementa [obs.visual.vistas](../representaciones/interaccion/mapa-y-serie-criterio.md) · Verifica [obs.evolucion.grafos](../representaciones/redes/robustez-de-grafos-criterio.md)

## Decisiones relacionadas

- [Caminos imposibles en el grafo agregado](temporal.md)

---

[Mapa](../../../../MAPA.md) · obs.redes.temporal
