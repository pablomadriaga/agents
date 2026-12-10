# Inventario y proximidad con GeoSPARQL

Usá esta ficha para contestar una pregunta espacial sobre un catálogo RDF cuando el universo de entidades y la disponibilidad de geometrías son diferentes. Determiná si se mide desde borde, centroide o anclaje, y si las pruebas aplican a distancia planar o geodésica.

## Procedimiento

1. Recuperá primero el universo de entidades por IRI estable, clase, grafos y revisión. Cotejá identidades, homónimos y revisiones. Conservá filas sin medición desde este inventario.
2. Elegí la representación geométrica por un criterio explícito de revisión, autoridad, vigencia y propósito. Para cada IRI contá cuántas representaciones elegibles quedan. Usá `OPTIONAL` para traer la representación, incluida su serialización WKT. Declarar una preferida exige resolver empates y reconocer una cardinalidad inesperada. `DISTINCT` preserva combinaciones diferentes de columnas.
3. Fijá la revisión de la geometría de referencia. Verificá CRS de ambas entradas, orden de ejes, rango de coordenadas, validez geométrica, unidades del motor y soporte de la función en la versión instalada. Conservá la unidad de la llamada y convertí el umbral a esa unidad. En un WKT CRS84 las coordenadas son longitud y latitud.
4. Calculá la distancia para las filas medibles y guardá unidad y criterio de inclusión. Mantené estados diferenciados para referencia no medible, ausencia de geometría, literal WKT faltante o inválido, error de cálculo, dentro y fuera. Evitá filtros de distancia en la consulta que produce el inventario total si eliminan resultados sin valor. Si falta soporte del motor, calculá con un motor espacial verificado y adjuntá el derivado con parámetros y procedencia.
5. Consolidá por IRI bajo la política de representación decidida. Publicá recuentos de incluidos, excluidos, indeterminados y total del universo, con el ámbito cubierto. Guardá la consulta con los grafos y revisiones usados.

## Control y resultado

Prepará una entidad a cada lado del umbral, una sobre el umbral, otra sin WKT y un par con dos geometrías candidatas. La fila sin WKT queda indeterminada y permanece en el total. Verificá que un WKT con ejes invertidos falle o sea detectado contra un anclaje conocido, aun cuando los dos valores entren en rangos válidos por separado. Al ejecutar con y sin inferencia, registrá los resultados y distinguí los triples afirmados, inferidos y calculados.

El ejemplo de Neuquén incluye un objeto de control sin geometría. Su registro histórico es para GraphDB 10.8.14. La prueba del umbral y de cardinalidad se repite sobre el repositorio y la revisión efectivos.

[Procedimiento GraphDB y resultados](../../../../vigente/references/graphdb-neuquen.md) · [Contrato geométrico](../../../../vigente/references/geometria.md) · [Consulta de proximidad](../../../../../examples/graphdb-neuquen/02-proximidad.rq)

## Fuentes y rutas relacionadas

[geometria.md](../../../../vigente/references/geometria.md) · [graphdb-neuquen.md](../../../../vigente/references/graphdb-neuquen.md) · [02-proximidad.rq](../../../../../examples/graphdb-neuquen/02-proximidad.rq) · Complementa [geo.modelado.ontologias](../vocabularios/preguntas-de-competencia-criterio.md)

## Decisiones relacionadas

- [Contrastar hechos, inferencias y cálculo espacial](consultas.md)

---

[Mapa](../../../../MAPA.md) · geo.modelado.geosparql
