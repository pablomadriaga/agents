# Consultar con SPARQL y GeoSPARQL

[GraphDB con los cursos de agua de Neuquén](../../../../../vigente/references/graphdb-neuquen.md)


Abrí cada archivo en SPARQL Workbench o envialo por HTTP al repositorio. Ejemplo desde el mismo directorio:

```powershell
$repo = "$base/repositories/geo-cono-neuquen-inferido"
curl.exe --fail-with-body -sS -H 'Accept: application/sparql-results+json' --data-urlencode 'query@02-proximidad.rq' --data-urlencode 'infer=false' $repo
```

- **[01 · Inventario SPARQL](../../../../../../examples/graphdb-neuquen/01-inventario.rq).** Recupera cuatro cursos. Usa `rdfs:subClassOf*` como ruta sobre el esquema explícito. La materialización de tipos se prueba aparte.
- **[02 · Proximidad GeoSPARQL](../../../../../../examples/graphdb-neuquen/02-proximidad.rq).** Calcula `geof:distance(?superficie, ?linea, uom:metre)` y `geof:sfIntersects(?superficie, ?linea)` con los WKT. Distingue `sin_geometria`, `sin_wkt` y `calculo_indeterminado`. Si falta el WKT de referencia de la ciudad, conserva las filas con estado `referencia_indeterminada`.
- **[03 · Inferencias y controles](../../../../../../examples/graphdb-neuquen/03-inferencias.rq).** Comprueba tipo afirmado, tipo derivado, relación general e inferencias incorrectas que deben quedar ausentes.
- **[04 · Observación SPARQL](../../../../../../examples/graphdb-neuquen/04-observacion.rq).** Devuelve la lectura sintética del Limay, con propiedad, hora, valor **2,43 m**, cero de escala y procedencia.

Resultados comprobados a 5 km en GraphDB **10.8.14**:

| Curso o control | Distancia aproximada | Intersección | Estado |
| --- | ---: | --- | --- |
| Limay | 1.665 m | Falsa | Incluido |
| Neuquén | 0 m | Verdadera | Incluido |
| Negro | 7.820 m | Falsa | Excluido |
| Cauce sin geometría | Sin valor | Indeterminada | Sin geometría |

La consulta usa un grafo de geometrías ya seleccionado, con a lo sumo una geometría por entidad y un WKT por geometría. Para reutilizarla, elegí la representación por IRI, papel y revisión. Comprobá ambas cardinalidades antes de ejecutar y resolvé selecciones múltiples según la pregunta. Varias representaciones podrían dar estados distintos para el mismo cauce.

Para una consulta real, fijá el límite urbano y la red hidrográfica con fuente y revisión, comprobá cobertura y probá CRS, ejes y unidades. Si el motor carece de la función requerida, calculá con un motor geoespacial probado y vinculá el derivado al grafo con revisión y procedencia. [GeoSPARQL en GraphDB 10.8](https://graphdb.ontotext.com/documentation/10.8/geosparql-support.html) · [Estándar GeoSPARQL](https://www.ogc.org/standards/geosparql/).

---

[Mapa](../../../../../MAPA.md) · doc.027e991bba4468
