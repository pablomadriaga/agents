# Calcular acceso por una red comprobada

Usá esta ficha para costo de viaje, cobertura bajo un umbral o accesibilidad ante una interrupción. Fijá modo de viaje, sentido de la consulta, fecha y hora, cobertura y significado de costo.

## Procedimiento

1. Construí nodos y aristas con IDs, extremos, geometría, sentido, modo, estado, vigencia y evidencia. Conservá aislados y extremos ambiguos. Aplicá restricciones de nivel, giro y continuidad. Usá un grafo dirigido si importa el sentido y un multigrafo si importan tramos paralelos con identidad distinta.
2. Elegí anclajes de origen y destino accesibles. Documentá distancia de ajuste, tolerancia, lado del acceso e impacto del desplazamiento del anclaje. Verificá el tramo elegido, en especial cerca de una barrera, acceso privado o cruce a distinto nivel.
3. Antes de usar Dijkstra, validá costo finito, numérico y no negativo en cada arista habilitada. NetworkX trata como 1 un atributo de peso ausente cuando se pasa por nombre. Conservá unidad, diferencias entre tramos paralelos y dependencia de hora o estado. Si los costos dependen del tramo anterior o de la hora de llegada, representá ese estado y elegí un cálculo compatible.
4. Usá Dijkstra de un origen para presupuesto de costo y bidireccional para un par. Para costo desde cada origen hacia el equipamiento más cercano en una red dirigida, considerá Dijkstra multiorigen a partir de los equipamientos en la red invertida. Reconstruí el sentido original de cada ruta y conservá las aristas elegidas.
5. Guardá nodos y tramos, costo y unidad, anclaje, fecha, cobertura, revisión y restricciones. Diferenciá alcanzable, sin camino sobre el grafo validado e indeterminado por vacíos o estado desconocido. Contrastá el resultado con el cierre del enlace de mayor impacto o con otra hipótesis de accesibilidad defendible.

## Control y resultado

Probá un tramo de sentido único, un cruce vial a distinto nivel sin enlace y dos aristas paralelas con restricciones diferentes. El camino alternativo debe desaparecer o cambiar de costo al retirar una arista crítica donde corresponda. Una distancia en línea recta ayuda a describir proximidad. El estado de paso requiere evidencia sobre la red y su vigencia.

[Redes con NetworkX](../../../../vigente/references/analisis-redes-networkx.md) · [Geometría y accesibilidad](../../../../vigente/references/geometria.md) · [Calidad de relaciones](../../../../vigente/references/calidad-relaciones.md)

## Fuentes y rutas relacionadas

[analisis-redes-networkx.md](../../../../vigente/references/analisis-redes-networkx.md) · [geometria.md](../../../../vigente/references/geometria.md) · [calidad-relaciones.md](../../../../vigente/references/calidad-relaciones.md) · Complementa [geo.fuentes.contrato](../../fuentes/seleccion/catalogo-y-contrato-criterio.md)

## Decisiones relacionadas

- [Llegar realmente a una escuela o servicio](red.md)

---

[Mapa](../../../../MAPA.md) · geo.redes.accesibilidad
