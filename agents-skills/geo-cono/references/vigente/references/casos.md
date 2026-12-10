# Casos de aplicación

[Volver a geo-cono](../procedimiento-previo.md) · [Cálculo](geometria.md) · [Operación](operacion.md)

Los datos de esta página son sintéticos. Las situaciones ilustran preguntas del Observatorio.

## ¿Se puede llegar desde un paraje hasta la escuela?

En el ejemplo, la capa A contiene un punto rotulado «La Cañada» y la capa B contiene un área con el mismo nombre. El punto está dentro del área. El cálculo de distancia directa entre el punto y el acceso de la escuela da 1,6 km. La red tiene un tramo cuya transitabilidad no se conoce.

| Afirmación | Decisión sobre la evidencia |
| --- | --- |
| «Las dos capas registran el mismo lugar» | Correspondencia candidata. Verificá IDs, definición, población o jurisdicción, y vigencia |
| «El punto cae dentro del área» | Publicable como relación derivada entre geometrías identificadas y fechadas |
| «El punto está a 1,6 km de la escuela en línea recta» | Publicable con anclajes, método, unidad y precisión respaldada |
| «Se puede llegar hoy por ese camino» | Acceso indeterminado para ese modo y fecha mientras falte evidencia sobre el tramo crítico |

Un ejercicio ejecutable muestra qué cambia si cambia el estado del tramo. Usa una red dirigida ya anclada. La revisión y el modo son parámetros fijos del fixture. `open` representa aquí evidencia válida y `unknown` representa un estado sin constatación para el momento consultado.

```python
from collections import deque


def path(edges, allowed, start, end):
    outgoing = {}
    for edge_id, origin, destination, status in edges:
        if status in allowed:
            outgoing.setdefault(origin, []).append((edge_id, destination))

    queue = deque([(start, ())])
    visited = {start}
    while queue:
        node, steps = queue.popleft()
        if node == end:
            return steps
        for edge_id, neighbor in outgoing.get(node, ()):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, steps + (edge_id,)))
    return None


base = [
    ("t1", "paraje", "cruce", "open"),
    ("t2", "cruce", "escuela", "unknown"),
]
assert path(base, {"open"}, "paraje", "escuela") is None
assert path(base, {"open", "unknown"}, "paraje", "escuela") == ("t1", "t2")
verified = [base[0], ("t2", "cruce", "escuela", "open")]
assert path(verified, {"open"}, "paraje", "escuela") == ("t1", "t2")
assert path(verified, {"open"}, "escuela", "paraje") is None
blocked = [base[0], ("t2", "cruce", "escuela", "closed")]
assert path(blocked, {"open", "unknown"}, "paraje", "escuela") is None
assert path(base, {"open"}, "paraje", "paraje") == ()
```

La salida para la primera entrada es «ruta cartográfica t1 → t2, acceso indeterminado». Con ambos tramos abiertos acreditados, hay acceso confirmado en el ámbito de la evidencia del fixture. Con el tramo cerrado, el resultado es «sin ruta en esta red bajo las restricciones evaluadas». En producción se agrega cobertura, modo, hora, fuente por tramo, costo, distancia y método de anclaje. El BFS del ejemplo solo prueba conectividad dirigida.

## ¿Qué resultado público corresponde cuando se corta la actualización?

- Revisión activa `r17` con 1.000 filas. La captura `r18` termina con 600 filas y al menos una página responde HTTP 503.
- Guardá fecha, paginación, revisión activa y evidencia del parcial. Retené `r18` fuera de la vista activa. Una diferencia de recuentos no acredita bajas. El mapa puede ofrecer «última revisión validada r17» y la fecha correspondiente, acompañada del estado de actualización. Si la capa representa vigencia que ya venció, etiquetá esos valores como históricos.
- Ejercitá el reintento con la descarga completa del mismo alcance. Inyectá un fallo antes de publicar y comprobá que persisten puntero e índice coherentes. Representá una baja legítima por señal del productor o por diferencia entre revisiones plenamente comparables.

## ¿Qué prueba hace falta antes de responder sobre una obra?

- Una geometría representa el trazado y un anuncio describe una intención. Para afirmar adjudicación, inicio, avance, recepción o pago, exigí el acto o documento que acredita el verbo y su ámbito. Un avance físico documentado puede tener fecha distinta de la de publicación.
- Recuperá la cita exacta y la ubicación en el documento. Si el expediente nombra varias obras, verificá identificador, tramo, jurisdicción y período para evitar transferir un hallazgo entre proyectos.
- Publicá una ficha con afirmación, calificación, responsabilidad acreditada, vigencia, fuente y revisión. Si hay una corrección, conservá la afirmación reemplazada y el motivo.

## ¿Qué La Cañada describe un texto?

Adaptá HeGeL y GeoLOD a la toponimia local. Conservá la frase original, la fuente, la fecha, los IDs candidatos y la relación espacial que usa el texto. Reservá localidades completas para evaluar la transferencia. En una muestra sintética con dos homónimos, «La Cañada al oeste del hito H» produce una sola propuesta cuando solo un candidato cumple el predicado y el hito H está identificado en la revisión usada. «La Cañada» a secas devuelve ambos candidatos y deja abierta la elección. El vínculo de identidad requiere evidencia adicional. [Referencia de Japón](../../biblioteca/territorio/fuentes/autoridades/desarrollos-internacionales/donde-buscar-una-practica.md#japón) · [Referencia de Israel](../../biblioteca/territorio/fuentes/autoridades/desarrollos-internacionales/donde-buscar-una-practica.md#israel).

## Cómo pasar de las capas a una decisión después de una crecida

Pregunta de trabajo para Cruz del Eje. **¿Qué escuelas tienen un acceso comprobado para el modo y la hora consultados luego de una crecida?** La siguiente evaluación usa casos sintéticos.

1. Usá la IDE para identificar establecimientos, accesos, red vial y cauce. Vinculá cada distribución a su productor, identificador y revisión. Si usás una imagen o un producto de inundación, conservá el área efectivamente observada, la fecha y las limitaciones de la medición. Registrá el mapa WMS como inspección visual. Para calcular una intersección, obtené una geometría publicada, una cobertura con valores o un activo analítico georreferenciado y guardá el método. [Servicios geoespaciales](../../biblioteca/territorio/fuentes/servicios/directorio-fuentes/servicios-geoespaciales-ogc.md).
2. Integrá una red dirigida, anclajes a accesos, hora y tramo de los partes. Ejecutá el cálculo de ruta con restricciones vigentes. Vinculá por separado observaciones, cortes informados, intersecciones geométricas y el resultado de red. Registrá alcance, consulta y evidencia por tramo.
3. Publicá estado por escuela, hora, modo y razón. Identificá el organismo que puede acreditar o corregir la información. Una observación vecinal con fuente y fecha puede abrir una revisión. Actualizá el registro público cuando la corrección esté respaldada y conservá el motivo.

| Caso | Salida esperada |
| --- | --- |
| El parte vigente acredita una ruta apta y la conexión de los accesos está verificada | Acceso confirmado para ese modo y hora, con IDs de tramos y fuente |
| La cobertura apta para cálculo muestra que la mancha intersecta la ruta y falta evidencia de transitabilidad en un tramo decisivo | Acceso indeterminado. La intersección queda registrada como resultado geométrico separado |
| Un distrito nunca entregó partes y su red contiene un tramo decisivo | Acceso indeterminado para los trayectos que dependen de ese tramo. Registrá «sin parte recibido» y la cobertura informativa |
| Un cierre acreditado interrumpe el único trayecto de la red evaluada | Sin ruta según esa red y restricciones. Indicá su cobertura y fecha |
| Una nube o un corte del servicio impide observar parte de la zona | Cobertura insuficiente o fuente indisponible, según el insumo. No computar esa falta como prueba de acceso ni de ausencia de agua |

Si el piloto pasa a servicio continuo, documentá quién mantiene la red, quién recibe revisiones y cuánto cuesta actualizar la ficha y volver a calcular. [IDE y GKI](../../biblioteca/conocimiento/infraestructura/infraestructura-conocimiento/como-se-complementan-la-ide-y-la-gki.md) · [Directorio de fuentes](directorio-fuentes.md).

## Qué relación acredita una superposición

Pregunta de revisión para el Observatorio. **¿Qué partes de un polígono de cobertura se solapan con un área de interés y cuáles solo la tocan?** Se usan geometrías sintéticas en un CRS proyectado con unidades métricas. El ejemplo también comprueba un cambio de cobertura con grillas desplazadas y una celda oculta por nubes.

```r
rectangle <- function(xmin, ymin, xmax, ymax) {
  ring <- rbind(
    c(xmin, ymin), c(xmax, ymin), c(xmax, ymax),
    c(xmin, ymax), c(xmin, ymin)
  )
  sf::st_polygon(list(ring))
}

area <- sf::st_sfc(rectangle(500000, 6600000, 500010, 6600010), crs = 32720)
candidates <- sf::st_sfc(
  rectangle(500005, 6600000, 500015, 6600010),
  rectangle(500010, 6600000, 500020, 6600010),
  rectangle(500011, 6600000, 500020, 6600010),
  crs = 32720
)

stopifnot(all(sf::st_is_valid(c(area, candidates))))
stopifnot(identical(as.vector(sf::st_intersects(area, candidates, sparse = FALSE)),
                    c(TRUE, TRUE, FALSE)))
stopifnot(identical(as.vector(sf::st_touches(area, candidates, sparse = FALSE)),
                    c(FALSE, TRUE, FALSE)))
overlap <- sf::st_area(sf::st_intersection(area, candidates))
stopifnot(isTRUE(all.equal(as.numeric(overlap), c(50, 0))))
stopifnot(identical(as.numeric(overlap) > 0, c(TRUE, FALSE)))

grid <- terra::rast(nrows = 2, ncols = 2, xmin = 500000, xmax = 500020,
                   ymin = 6600000, ymax = 6600020, crs = "EPSG:32720")
shifted <- terra::rast(nrows = 2, ncols = 3, xmin = 499995, xmax = 500025,
                      ymin = 6600000, ymax = 6600020, crs = "EPSG:32720")
stopifnot(identical(terra::res(grid), terra::res(shifted)))
stopifnot(!terra::compareGeom(grid, shifted, res = TRUE, stopOnError = FALSE))

# 1 = bosque, 0 = otra cobertura, NA = sin observación por nube.
before <- terra::setValues(grid, rep(1, 4))
same_cover_shifted <- terra::setValues(shifted, rep(1, 6))
same_cover_aligned <- terra::resample(same_cover_shifted, before, method = "near")
stopifnot(terra::compareGeom(before, same_cover_aligned, res = TRUE))
previous <- terra::values(before, mat = FALSE)
stopifnot(identical(previous, terra::values(same_cover_aligned, mat = FALSE)))

after <- terra::setValues(same_cover_aligned, c(1, NA, 0, 1))
observed <- terra::values(after, mat = FALSE)
valid <- !is.na(previous) & !is.na(observed)
loss <- valid & previous == 1 & observed == 0
stopifnot(identical(which(valid), c(1L, 3L, 4L)))
stopifnot(identical(which(loss), 3L))
stopifnot(isTRUE(all.equal(sum(loss) / sum(valid), 1 / 3)))
```

El primer candidato solapa **50 m²**, el segundo comparte borde y el tercero está fuera. El ráster con bosque uniforme conserva sus valores al alinearlo con vecino más cercano. En el escenario siguiente, hay **una celda con pérdida entre tres comparables** y una celda sin observación. Si el mapa preliminar convierte el contacto en afectación o la nube en pérdida, volvé a la exploración y revisá el predicado, la máscara y la leyenda. En un caso real, probá cómo cambian las conclusiones con una alineación y una tolerancia respaldadas por la fuente. [Calidad de la relación resultante](../../biblioteca/territorio/medicion/calidad-relaciones/calidad-de-la-relacion-resultante.md) · [Ciclo de trabajo](../../biblioteca/territorio/analisis/ciclo-analisis/ciclo-de-trabajo.md).

## Pueden compararse dos respuestas hidrológicas

Dos fuentes sintéticas devuelven JSON con el campo `nivel`. La pregunta del fixture es si **sus medias diarias pueden compararse para ese sitio e intervalo**. La correspondencia de estaciones y propiedades, el cero de escala y el intervalo se dan por documentados en el primer ejemplo. Una conciliación de fuentes reales conserva la evidencia de ese mapeo. El código comprueba comparabilidad y convierte unidades. Los dos registros de observación conservan sus IDs de origen aunque coincidan sus valores.

```python
import json
from datetime import datetime
from decimal import Decimal

source_a = json.loads(
    '{"estacion":"a:312","nivel":"2.43","unidad":"m","estadistico":"media"}'
)
source_b = json.loads(
    '{"estacion":"b:89","nivel":"243","unidad":"cm","estadistico":"media"}'
)
time_a = ("2026-01-13T00:00:00-03:00", "2026-01-14T00:00:00-03:00")
time_b = ("2026-01-13T03:00:00+00:00", "2026-01-14T03:00:00+00:00")
next_day = ("2026-01-14T03:00:00+00:00", "2026-01-15T03:00:00+00:00")
site_ids = {"a:312": "sitio:control", "b:89": "sitio:control"}
unit_to_m = {"m": Decimal("1"), "cm": Decimal("0.01")}


def normalize(record, reference, period):
    return {
        "source_id": record["estacion"],
        "site": site_ids.get(record["estacion"]),
        "property": "altura-superficie-agua",
        "reference": reference,
        "aggregation": record["estadistico"],
        "period": tuple(datetime.fromisoformat(t) for t in period),
        "height_m": Decimal(record["nivel"]) * unit_to_m[record["unidad"]],
    }


def comparable_in_same_window(left, right):
    keys = ("site", "property", "reference", "aggregation", "period")
    return all(left[k] is not None and left[k] == right[k] for k in keys)


left = normalize(source_a, "cero-documentado-r4", time_a)
right = normalize(source_b, "cero-documentado-r4", time_b)

assert left["source_id"] != right["source_id"]
assert comparable_in_same_window(left, right)
assert left["height_m"] == right["height_m"]
assert not comparable_in_same_window(left, normalize(source_b, None, time_b))
assert not comparable_in_same_window(left, normalize(source_b, "otro-cero", time_b))
assert not comparable_in_same_window(left, normalize(source_b, "cero-documentado-r4", next_day))
last_reading = dict(source_b, estadistico="instantáneo")
assert not comparable_in_same_window(left, normalize(last_reading, "cero-documentado-r4", time_b))
unmapped = dict(source_b, estacion="b:otra")
assert not comparable_in_same_window(left, normalize(unmapped, "cero-documentado-r4", time_b))
```

La igualdad después de convertir unidades vale para el caso comprobado. Si falta el cero de escala, cambia el período o se compara una lectura instantánea con la media del día, preservá los datos por separado e informá por qué se retiene esa comparación. Si el objetivo fuera medir una variación entre fechas, mantené las condiciones de comparabilidad y calculá la diferencia sobre períodos distintos con un criterio explícito. [Contrato semántico](../../biblioteca/conocimiento/infraestructura/interoperabilidad/contrato-semantico.md) · [Contratos argentinos](apis-argentinas.md).

## Qué cursos de agua están próximos a Neuquén

Adaptación del [caso didáctico de CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html). La pregunta de competencia usa aquí un **umbral de 5 km** y mide distancia mínima entre la superficie urbana y la línea de cada cauce. El umbral y las geometrías de este ejercicio son sintéticos. Para una respuesta sobre la ciudad real, fijá fuente, cobertura y revisión de cada geometría, CRS y método. Recuperá candidatos por clase hidrográfica en todo el universo cubierto. Publicá el conjunto comprobado junto con la cobertura y los casos indeterminados.

```r
city <- sf::st_as_sfc(paste0(
  "POLYGON ((500000 5700000, 501000 5700000, ",
  "501000 5701000, 500000 5701000, 500000 5700000))"
), crs = 32719)
rivers <- sf::st_as_sfc(c(
  "LINESTRING (502000 5700000, 502000 5701000)",
  "LINESTRING (506000 5700000, 506000 5701000)",
  "LINESTRING (506001 5700000, 506001 5701000)",
  "LINESTRING EMPTY"
), crs = 32719)
distance_m <- rep(NA_real_, length(rivers))
valid <- !sf::st_is_empty(rivers)
distance_m[valid] <- as.numeric(sf::st_distance(city, rivers[valid]))

threshold_m <- 5000
answer <- ifelse(is.na(distance_m), "indeterminado",
                 ifelse(distance_m <= threshold_m, "incluido", "excluido"))

stopifnot(identical(distance_m, c(1000, 5000, 5001, NA_real_)))
stopifnot(identical(answer, c("incluido", "incluido", "excluido", "indeterminado")))
stopifnot(identical(which(distance_m <= threshold_m), c(1L, 2L)))
stopifnot(identical(which(is.na(distance_m)), 4L))

municipality <- sf::st_as_sfc(paste0(
  "POLYGON ((499000 5699000, 506001 5699000, ",
  "506001 5702000, 499000 5702000, 499000 5699000))"
), crs = 32719)
stopifnot(sf::st_touches(municipality, rivers[3], sparse = FALSE)[1, 1])
stopifnot(identical(as.numeric(sf::st_distance(municipality, rivers[3])), 0))
```

La regla incluye el borde del umbral y deja indeterminado el cauce sin geometría. El tercer cauce toca el límite geométrico municipal y queda a **5.001 m** de la superficie urbana. Cambiar la representación de la ciudad altera la respuesta. Un vínculo de proximidad registrado, por ejemplo `gn:nearby`, sirve para descubrir candidatos con su procedencia. Si la pregunta requiere un radio medible, usá la distancia calculada sobre el universo y la cobertura declarados. Una afirmación sobre límite jurídico, desembocadura, conectividad o acceso tiene su propia consulta y evidencia.

Para devolver un resultado en RDF, identificá ciudad y cauce por IRI, el resultado derivado por revisión, y sus geometrías fuente por separado. Incluí distancia, unidad, anclaje, método y estado. En SPARQL o GeoSPARQL fijá esos parámetros y comprobá los mismos cuatro resultados en el motor elegido antes de publicar. [De la pregunta a las pruebas](../../biblioteca/conocimiento/geosemantica/vocabularios/diseno-ontologias/de-la-pregunta-a-las-pruebas.md) · [Cálculo geoespacial](geometria.md).

El [segundo ejercicio de Neuquén](graphdb-neuquen.md) usa otros insumos sintéticos para cargar el RDF, consultar con GeoSPARQL y comparar inferencias en GraphDB.

## Qué ventanas pertenecen a una planta de un edificio

El [ejercicio de chatex1](../../biblioteca/conocimiento/geosemantica/edificacion/bim-ifc-geobim/ejemplo-reproducible-chatex1.md) empieza por un IFC sintético, proyecta su jerarquía y su contención a RDF y consulta en GraphDB. Comprueba dos positivos, uno directo y otro a través de una oficina. Somete la consulta a homónimos, referencias cruzadas entre niveles, tipos de producto, ventanas sin contenedor y puertas.

## Controles de regresión para una nueva consulta

| Entrada adversa | Resultado esperado |
| --- | --- |
| Un candidato más cercano tiene nombre igual y tipo distinto | Candidatos separados, sin equivalencia promovida |
| Punto en el borde y luego dentro de un hueco | Se aplica la política de borde acordada. El hueco queda fuera |
| CRS o ejes invertidos en un punto asimétrico | Falla el control de ubicación |
| Partes de distintas fechas tienen conclusiones distintas | Se responde por ámbito temporal y se muestran discrepancias materiales |
| Endpoint devuelve 503 o una página truncada | Estado de fuente parcial o indisponible, sin bajas derivadas |
| El modelo sugiere un predicado espacial sin soporte | La consulta se rechaza o se deriva a una operación comprobada. El estado visible identifica el motivo |

---

[Mapa](../../MAPA.md) · doc.b6070ce4911356
