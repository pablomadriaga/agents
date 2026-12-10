# Cómo lo hacen los proyectos documentados

[Adquisición legal de datos públicos y prácticas de investigación abierta](../../../../../investigacion-observatorios/adquisicion-legal-datos-publicos.md)


| Proyecto o práctica | Técnica observable | Decisión para un observatorio |
|---|---|---|
| [OpenStreetMap, Overpass](https://wiki.openstreetmap.org/wiki/Overpass_API) y [Planet OSM](https://planet.openstreetmap.org/) | La comunidad publica una interfaz de consulta y un canal de datos completos con licencia y replicación. | Usar el servicio de consulta para recortes acotados. Para actualizar una gran cobertura, adoptar los archivos y diffs publicados con un corte de sincronización y atribución del origen. |
| [GH Archive](https://www.gharchive.org/) | Agrupa eventos públicos de GitHub en archivos horarios y ofrece un acceso tabular. | Recuperar intervalos explícitos, registrar qué lotes se recibieron y declarar los límites del inventario y del período. Elegir lotes oficiales o un archivo público cuando una API de eventos tenga retención corta. |
| [api.data.gov](https://api.data.gov/) | Varias agencias ofrecen un canal catalogado para descubrimiento y acceso de sus APIs. | Resolver desde el catálogo al productor y al contrato particular. Registrar claves de acceso, límites y esquemas por agencia en la configuración de despliegue. |
| [OpenRefine, reconciliación](https://openrefine.org/docs/manual/reconciling/) | Vincula datos con referentes externos y presenta candidatos para revisar. | Conservar la cadena entre valor original, candidatos, elección e ID de autoridad. Mantener ambiguos y no vinculados en el inventario para revisar cambios posteriores. |
| [Bellingcat, toolkit colaborativo](https://www.bellingcat.com/resources/2024/09/24/bellingcat-online-investigations-toolkit) y [protocolo del Yemen Archive](https://yemen-archive.bellingcat.com/methodology/collection-protocol/) | Documenta fuentes abiertas, conservación y verificación con procesos diferenciados de recolección y corroboración. | Registrar cómo se encontró y conservó la evidencia, cuál es su origen y qué corroboración sostiene una afirmación. Evaluar exposición de datos personales antes de cualquier redistribución. |
| [Política de divulgación del DOJ](https://www.justice.gov/jmd/vulnerability-disclosure-policy) | Publica una autorización delimitada por activos, actividades y reglas de reporte. | Cuando una tarea dependa de permiso explícito, archivar el alcance concedido, el contacto, los límites y la fecha de vigencia. Consultar al titular cuando la fuente quede fuera del alcance publicado. |

---

[Mapa](../../../../../MAPA.md) · doc.3da1c55ca14a7f
