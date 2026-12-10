# Probar el índice GeoSPARQL

[GraphDB con los cursos de agua de Neuquén](../../../../../vigente/references/graphdb-neuquen.md)


Las funciones `geof:` del ejemplo se ejecutan sin habilitar el índice. Para comprobar un **predicado indexado**, habilitá el índice en el repositorio de prueba:

```sparql
PREFIX gs: <http://www.ontotext.com/plugins/geosparql#>
INSERT DATA { [] gs:enabled "true" }
```

Consultá las IRI de geometría cargadas:

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
PREFIX geo: <http://www.opengis.net/ont/geosparql#>

SELECT ?geom WHERE {
    VALUES ?geom { nqn:geomLimay nqn:geomNeuquenRio nqn:geomNegro }
    nqn:geomUrbana geo:sfIntersects ?geom .
}
```

En la prueba devuelve solo `nqn:geomNeuquenRio`, el mismo positivo que `geof:sfIntersects`. Confirmá el soporte y el comportamiento en la versión, configuración y repositorio que vas a usar. [Funciones y predicados indexados](https://graphdb.ontotext.com/documentation/10.8/geosparql-support.html).

---

[Mapa](../../../../../MAPA.md) · doc.8f895963ff38dd
