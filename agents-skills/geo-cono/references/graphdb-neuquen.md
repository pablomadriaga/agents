# GraphDB con los cursos de agua de Neuquén

[Volver a geo-cono](../SKILL.md) · [Diseño de ontologías](diseno-ontologias.md) · [Inventario de geociencias](ontologias-geociencias.md)

## Índice

- [Qué contiene el grafo](#qué-contiene-el-grafo)
- [Cargar dos repositorios de prueba](#cargar-dos-repositorios-de-prueba)
- [Consultar con SPARQL y GeoSPARQL](#consultar-con-sparql-y-geosparql)
- [Verificar las inferencias](#verificar-las-inferencias)
- [Probar el índice GeoSPARQL](#probar-el-índice-geosparql)

## Qué contiene el grafo

El [archivo RDF en TriG](../examples/graphdb-neuquen/neuquen.trig) usa identificadores locales para Limay, Neuquén y Negro. La AIC documenta que los dos primeros forman el río Negro. Las geometrías, la superficie urbana, el cauce de control y la lectura hidrológica son **sintéticos**. Las distancias del ejercicio corresponden a esas representaciones. [AIC, la cuenca](https://www.aic.gob.ar/Sitio/lacuenca) · [Ejercicio de ontologías de CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html).

| Grafo nombrado | Contenido |
| --- | --- |
| `nqn:esquema` | Clases locales y axiomas RDFS que se probarán. |
| `nqn:hidrografia` | Ríos y relaciones directas, con fuente enlazada en el grafo de procedencia. |
| `nqn:referenciasExternas` | Enlace didáctico a GeoNames, atribuido por separado. |
| `nqn:geometrias` | Superficie de prueba y ejes de cauces, con WKT en CRS84, longitud y latitud. |
| `nqn:control` | Curso de prueba sin geometría, consultable aunque la distancia quede indeterminada. |
| `nqn:observaciones` | Lectura sintética con propiedad observada, instante, valor, unidad y cero de escala. |
| `nqn:procedencia` | Referencia a la AIC y actividad de generación sintética. |

El perfil usa **GeoSPARQL** para geometrías, **SOSA / SSN** mediante los términos SOSA de observación y resultado, **OWL-Time** para el instante y el **NERC Vocabulary Server** para el código de la unidad metro en P06. **HY_Features** es la referencia conceptual hidrográfica. Los axiomas de prueba son locales. Una integración completa con HY_Features requiere comprobar las clases y relaciones del perfil elegido. Para ampliar a calidad, cobertura o NetCDF, seleccioná términos de SeaDataNet, ENVO o CF Standard Names según lo que acredite la fuente. [SOSA / SSN](https://www.w3.org/TR/vocab-ssn/) · [OWL-Time](https://www.w3.org/TR/2017/REC-owl-time-20171019/) · [P06, metro](https://vocab.nerc.ac.uk/collection/P06/current/ULAA/) · [HY_Features](https://docs.ogc.org/is/14-111r6/14-111r6.html).

Extracto del esquema y un hecho, con los prefijos definidos en el TriG:

```trig
nqn:esquema {
    nqn:Rio rdfs:subClassOf nqn:CursoDeAgua .
    nqn:contribuyeAFormar rdfs:subPropertyOf nqn:vinculoHidrograficoDirecto .
}
nqn:hidrografia {
    nqn:limay a nqn:Rio ;
        nqn:contribuyeAFormar nqn:negro .
}
```

## Cargar dos repositorios de prueba

Creá dos repositorios dedicados, uno con reglas `empty` y otro con `rdfsplus-optimized`. Importá el mismo TriG en ambos desde **Import** en Workbench y conservá los grafos nombrados del archivo. También podés crearlos por REST con [la configuración explícita](../examples/graphdb-neuquen/repositorio-explicito.ttl) y [la configuración con inferencias](../examples/graphdb-neuquen/repositorio-inferido.ttl). [Inferencias en GraphDB](https://graphdb.ontotext.com/documentation/10.8/inference.html) · [Administración REST](https://graphdb.ontotext.com/documentation/11.4/manage-repos-with-restapi.html).

Ejecutá este ejemplo PowerShell desde `examples/graphdb-neuquen`. Ajustá `$base` al puerto de tu instancia de prueba en ejecución. Los nombres de repositorio deben estar disponibles para creación.

```powershell
$base = 'http://127.0.0.1:7200'
foreach ($modo in @('explicito', 'inferido')) {
    $repo = "$base/repositories/geo-cono-neuquen-$modo"
    curl.exe --fail-with-body -sS -F "config=@repositorio-$modo.ttl" "$base/rest/repositories"
    if ($LASTEXITCODE -ne 0) { throw "Falló la creación de $modo" }
    curl.exe --fail-with-body -sS -H 'Content-Type: application/trig' --data-binary '@neuquen.trig' "$repo/statements"
    if ($LASTEXITCODE -ne 0) { throw "Falló la importación de $modo" }
}
```

## Consultar con SPARQL y GeoSPARQL

Abrí cada archivo en SPARQL Workbench o envialo por HTTP al repositorio. Ejemplo desde el mismo directorio:

```powershell
$repo = "$base/repositories/geo-cono-neuquen-inferido"
curl.exe --fail-with-body -sS -H 'Accept: application/sparql-results+json' --data-urlencode 'query@02-proximidad.rq' --data-urlencode 'infer=false' $repo
```

- **[01 · Inventario SPARQL](../examples/graphdb-neuquen/01-inventario.rq).** Recupera cuatro cursos. Usa `rdfs:subClassOf*` como ruta sobre el esquema explícito. La materialización de tipos se prueba aparte.
- **[02 · Proximidad GeoSPARQL](../examples/graphdb-neuquen/02-proximidad.rq).** Calcula `geof:distance(?superficie, ?linea, uom:metre)` y `geof:sfIntersects(?superficie, ?linea)` con los WKT. Distingue `sin_geometria`, `sin_wkt` y `calculo_indeterminado`. Si falta el WKT de referencia de la ciudad, conserva las filas con estado `referencia_indeterminada`.
- **[03 · Inferencias y controles](../examples/graphdb-neuquen/03-inferencias.rq).** Comprueba tipo afirmado, tipo derivado, relación general e inferencias incorrectas que deben quedar ausentes.
- **[04 · Observación SPARQL](../examples/graphdb-neuquen/04-observacion.rq).** Devuelve la lectura sintética del Limay, con propiedad, hora, valor **2,43 m**, cero de escala y procedencia.

Resultados comprobados a 5 km en GraphDB **10.8.14**:

| Curso o control | Distancia aproximada | Intersección | Estado |
| --- | ---: | --- | --- |
| Limay | 1.665 m | Falsa | Incluido |
| Neuquén | 0 m | Verdadera | Incluido |
| Negro | 7.820 m | Falsa | Excluido |
| Cauce sin geometría | Sin valor | Indeterminada | Sin geometría |

La consulta usa un grafo de geometrías ya seleccionado, con a lo sumo una geometría por entidad y un WKT por geometría. Para reutilizarla, elegí la representación por IRI, papel y revisión. Comprobá ambas cardinalidades antes de ejecutar y resolvé selecciones múltiples según la pregunta. Varias representaciones podrían dar estados distintos para el mismo cauce.

Para una consulta real, fijá el límite urbano y la red hidrográfica con fuente y revisión, comprobá cobertura y probá CRS, ejes y unidades. Si el motor carece de la función requerida, calculá con un motor geoespacial probado y vinculá el derivado al grafo con revisión y procedencia. [GeoSPARQL en GraphDB 10.8](https://graphdb.ontotext.com/documentation/10.8/geosparql-support.html) · [Estándar GeoSPARQL](https://www.ogc.org/standards/geosparql/).

## Verificar las inferencias

Ejecutá [03 · Inferencias y controles](../examples/graphdb-neuquen/03-inferencias.rq) en `empty` con `infer=true` y en `rdfsplus-optimized` con `infer=true` y `infer=false`. En Workbench usá el control de inclusión de inferencias. Por HTTP enviá `infer` como en el ejemplo de arriba.

| Qué comprueba la consulta | `empty` con inferencias | `rdfsplus-optimized` con inferencias | `rdfsplus-optimized` con `infer=false` |
| --- | --- | --- | --- |
| Limay es un `Rio` afirmado | true | true | true |
| Limay es un `CursoDeAgua` derivado | false | true | false |
| Limay tiene vínculo hidrográfico directo con Negro | false | true | false |
| Inversa, relación entre tributarios y geometría inventada del control | false | false | false |

Para verificar el origen por otro mecanismo, ejecutá estas consultas **por separado** en el repositorio inferido con inferencias habilitadas:

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
ASK FROM <http://www.ontotext.com/implicit>
WHERE { nqn:limay a nqn:CursoDeAgua }
```

Esperá `true`. El seudografo de GraphDB permite consultar los triples implícitos del grafo por defecto. Los dos controles siguientes acreditan que el tipo original está en su contexto y el tipo derivado queda fuera de ese grafo nombrado:

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
ASK WHERE { GRAPH nqn:hidrografia { nqn:limay a nqn:Rio } }
```

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
ASK WHERE { GRAPH nqn:hidrografia { nqn:limay a nqn:CursoDeAgua } }
```

Esperá `true` y `false`, respectivamente. Si cambia el resultado, revisá reglas, contextos y triples afirmados. Los controles negativos describen qué quedó sin inferir con estos datos y reglas. `geof:distance` devuelve un valor calculado al consultar. En un perfil real, verificá la conformidad con formas SHACL que seleccionen sus clases y propiedades, con un nodo válido y otro inválido que sepas que las formas alcanzan. [Almacenamiento en GraphDB](https://graphdb.ontotext.com/documentation/10.8/storage.html) · [Consulta de explícitos e implícitos](https://graphdb.ontotext.com/documentation/11.4/query-behavior.html).

## Probar el índice GeoSPARQL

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
