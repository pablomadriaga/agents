# Detección de comunidades

[Análisis de redes territoriales con NetworkX](../../../../vigente/references/analisis-redes-networkx.md)


1. **Declará qué vínculo debe unir un grupo.** Elegí la intensidad que responde a la pregunta y conservá la dirección si tiene significado. Para aplicar Louvain a flujos, validá pesos no negativos y volumen total positivo. Revisá los lazos, porque Louvain trata los lazos fuertes como agrupaciones ya condensadas.
2. **Calculá la partición.** `community.louvain_communities` admite grafos dirigidos y no dirigidos. Fijá `weight`, `resolution` y `seed`. Una resolución mayor tiende a producir grupos más chicos. Conservá la asignación por ID y verificá que cada nodo del universo aparezca una sola vez.
3. **Comprobá estabilidad e interpretación.** Repetí con varias semillas y resoluciones razonables. Revisá qué nodos permanecen juntos y cuáles cambian. Compará `community.modularity` manteniendo grafo, pesos y resolución fijos. Contrastá los grupos con otra cobertura o período si el hallazgo lo requiere. Si importa la continuidad territorial, comprobala por separado con geometrías o una red de adyacencia.
4. **Entregá la partición con su alcance.** Guardá tamaños, flujos internos y externos, parámetros, versión de NetworkX, regla de preparación, revisión y evidencia del contraste. Describí las comunidades como agrupaciones estimadas para esa red y ese período. [Louvain en NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html) · [Modularidad](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.quality.modularity.html) · [Método de Blondel y colaboradores](https://arxiv.org/abs/0803.0476)

---

[Mapa](../../../../MAPA.md) · doc.e3f581326574b4
