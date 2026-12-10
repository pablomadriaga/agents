# Ejemplo reproducible chatex1

[BIM, IFC y conocimiento geoespacial](../../../../../vigente/references/bim-ifc-geobim.md)


| Archivo | Función |
| --- | --- |
| [chatex1.ifc](../../../../../../examples/bim-chatex1/chatex1.ifc) | Maqueta sintética IFC4X3_ADD2, sin geometría de las ventanas. «Planta 2» se resuelve a `Level 02` de `chatex1`, con `GlobalId` terminado en `004`. El edificio tiene `GlobalId` terminado en `003`. |
| [ifc_a_rdf.py](../../../../../../examples/bim-chatex1/ifc_a_rdf.py) | Proyecta clases seleccionadas y relaciones IFC a un grafo nombrado. Registra esquema, huella SHA‑256 y origen mediante PROV. Los predicados `bim:` son locales y la edición y clase IFC se conservan como datos. |
| [chatex1.trig](../../../../../../examples/bim-chatex1/chatex1.trig) | Proyección lista para importar, con vínculos BOT, contención principal y referencias espaciales separadas. |
| [ventanas-planta-2.rq](../../../../../../examples/bim-chatex1/ventanas-planta-2.rq) | Consulta SPARQL con `VALUES` fijados a los identificadores resueltos y al grafo de arquitectura de la revisión `r01`. |

Para regenerar el RDF con Python y los paquetes `ifcopenshell` y `rdflib` instalados en un entorno aislado, ejecutá desde `examples/bim-chatex1`:

```powershell
python ifc_a_rdf.py chatex1.ifc chatex1.trig
```

Para otra entrega, asigná una IRI de revisión distinta con `--revision`. Actualizá en `VALUES` esa IRI y los `GlobalId` del edificio y la planta seleccionados en esa entrega.

En GraphDB, importá el TriG desde Workbench en un repositorio de pruebas con reglas `empty` y mantené el grafo nombrado. Ejecutá el `.rq` en SPARQL Workbench. También podés enviarlo al repositorio por HTTP desde el mismo directorio:

```powershell
$repo = 'http://127.0.0.1:7200/repositories/bim-prueba'
curl.exe --fail-with-body -sS -H 'Content-Type: application/trig' --data-binary '@chatex1.trig' "$repo/statements"
if ($LASTEXITCODE -ne 0) { throw 'Falló la importación' }
curl.exe --fail-with-body -sS -H 'Accept: application/sparql-results+json' --data-urlencode 'query@ventanas-planta-2.rq' --data-urlencode 'infer=false' $repo
```

Resultados esperados en la maqueta:

| Ventana | `GlobalId` | Contenedor IFC principal | Resultado |
| --- | --- | --- | --- |
| V-201 | `0000000000000000000009` | `Level 02` de chatex1 | Incluida directamente |
| V-202 | `000000000000000000000A` | `Oficina 2A` de `Level 02` | Incluida por el vínculo espacio → planta |
| V-301 | `000000000000000000000B` | `Level 03` de chatex1 | Excluida, aunque esté referenciada en `Level 02` |
| V-201 del edificio vecino | `000000000000000000000C` | Otro `Level 02` | Excluida por identidad de edificio |
| V-sin-ubicación, puerta y tipo de ventana | — | Indeterminada o clase distinta | Excluidos del listado de ventanas de la planta |

El conversor cubre el perfil didáctico edificio → planta → espacios, `IfcWindow`, `IfcDoor` y la identificación de `IfcWindowType`. La ruta `bim:contieneEspacio*` en SPARQL abarca cero pasos para la contención directa o varios para espacios anidados. Se evalúa sobre aristas explícitas dentro del mismo grafo. Para ampliar el perfil verificá qué casos nuevos entran, por ejemplo un nivel parcial o una ventana que forma parte de un ensamblaje. [Rutas de propiedades SPARQL](https://www.w3.org/TR/sparql11-query/#propertypaths) · [GraphDB, comportamiento de las consultas](https://graphdb.ontotext.com/documentation/11.4/query-behavior.html).

---

[Mapa](../../../../../MAPA.md) · doc.e8168bb3fe753e
