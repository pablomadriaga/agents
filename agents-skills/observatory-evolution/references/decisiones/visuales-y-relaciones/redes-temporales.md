# Distinguir un camino observado de una conexión agregada

¿Puede circular algo entre estas entidades respetando el orden y tipo de los vínculos?

Determinar si existe un recorrido admisible por orden, identidad y tipo de vínculos.

[Abrir el fundamento](../../knowledge-core/reference/visual-y-redes.md#redes-flujos-y-tiempo)

## Insumos

- eventos dirigidos con identidades y tiempos
- regla de continuidad y tiempo

## Evidencia

- secuencia testigo de IDs o primer salto imposible
- diferencia frente a la red agregada

## Criterio y detención

Separar vínculo, flujo y accesibilidad. Exigir una trayectoria compatible con fechas, dirección y latencia.

Si las aristas carecen de orden o semántica, informar conectividad agregada o enumerar casos compatibles.

- Se necesita volver de una arista seleccionada a sus eventos → [Volver desde una selección visual a observaciones y denominadores](interaccion-reproducible.md)
- Complementa [Volver desde una selección visual a observaciones y denominadores](interaccion-reproducible.md)
- Complementa [Reconstruir qué ocurrió, qué se observó y qué se sabía](../observacion-y-tiempo/tiempo-y-recalculo.md)

---

[Mapa](../../MAPA.md) · sol.redes-temporales
