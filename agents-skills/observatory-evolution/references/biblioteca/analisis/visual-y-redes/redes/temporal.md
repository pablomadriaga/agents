# Caminos imposibles en el grafo agregado

Definí nodos y aristas por unidad, sentido, vigencia y multiplicidad. Conservá tabla de eventos además de la proyección agregada. Especificá si peso representa costo, capacidad o intensidad. Invertir intensidad solo es defendible con un modelo de costo. Dos tramos baratos en fechas incompatibles no forman viaje.

Para llegada temprana procesá salidas ordenadas. Extendé desde nodos alcanzables antes de la salida considerando transferencia y duración. Conservá predecesor y evento. Con tiempos iguales decidí si permitís encadenar dentro del bloque. Para menor costo bajo plazo conservá alternativas no dominadas en costo y llegada.

En comunidades contrastá particiones al variar resolución, dirección y ventana y frente a una red que preserve grados pertinentes. Una proyección bipartita infla vínculos de colectivos numerosos. Verificá con eventos originales y nodos sin observación antes de interpretar intermediación.

## Para profundizar

[Visual Intelligence](../../../../investigacion-observatorios/inteligencia-visual.md) · [Análisis visual territorial y de redes](../../../../knowledge-core/reference/visual-y-redes.md)

## Decisiones relacionadas

- [¿En qué orden ocurre y cuánto tarda?](../../../ciencia-de-datos/mineria/patrones/secuencias.md)
- [Qué mirar cuando todavía falta la pregunta](../galeria.md)
- [¿Un intermediario conecta comunidades o solo comparte un emisor masivo?](../representaciones/redes/proyeccion_bipartita.md)
- [Distinguir conectividad agregada de caminos temporales](orden-de-eventos-criterio.md)
- [Revisar una versión de red y la robustez del hallazgo](../representaciones/redes/robustez-de-grafos-criterio.md)

---

[Mapa](../../../../MAPA.md) · o.temporal
