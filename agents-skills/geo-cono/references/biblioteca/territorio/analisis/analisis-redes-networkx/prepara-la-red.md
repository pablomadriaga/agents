# Prepará la red

[Análisis de redes territoriales con NetworkX](../../../../vigente/references/analisis-redes-networkx.md)


1. **Definí qué representa cada vínculo.** Fijá universo, período, cobertura y unidad de observación. Una red de tramos transitables y una red de flujos origen-destino pueden compartir nodos y representar relaciones diferentes. Conservá la fuente, la revisión y el significado de cada vínculo.
2. **Elegí la clase del grafo.** Usá `Graph` para relaciones simétricas y `DiGraph` cuando el orden origen-destino tenga significado. Usá `MultiGraph` o `MultiDiGraph` si hay vínculos paralelos que deben conservar identidad. Antes de cargar aristas, verificá IDs, nodos aislados, duplicados, sentidos y extremos válidos. Fijá una regla explícita para agregar observaciones si usás un grafo simple.
3. **Nombrá cada atributo por su función.** El costo es una magnitud acumulable que se minimiza. El flujo es un volumen observado o estimado por unidad y período. Para comunidades, el peso representa intensidad de vínculo. Conservá coordenadas y CRS por nodo y asigná la geometría del tramo a su arista cuando corresponda. [Clases de grafos de NetworkX](https://networkx.org/documentation/stable/reference/classes/index.html)

---

[Mapa](../../../../MAPA.md) · doc.b556292fc0661a
