# Combinaciones por pregunta

[Ontologías y vocabularios para geociencias](../../../../../vigente/references/ontologias-geociencias.md)


| Pregunta | Reutilización razonable | Control que puede refutarla |
| --- | --- | --- |
| ¿Qué se midió en una muestra de agua, cuándo y con qué calidad? | SOSA / SSN para observación y muestra, OWL-Time si se necesitan intervalos, ChEBI para analito, NVS o SeaDataNet Vocabularies para parámetros, unidad o calidad según fuente. | Un valor documental preservado con unidad ambigua queda consultable como reportado. La comparación normalizada espera una unidad sustentada. |
| ¿Qué períodos geológicos declara una unidad cerca de un paraje? | GeoSciML y CGI para unidad o litología, Geological Timescale para intervalos referidos, GeoSPARQL para proximidad. | Edad compuesta, un término local distinto y una frontera temporal de otra edición. La mera cercanía espacial nunca decide la edad. |
| ¿En qué cuenca cae una estación y a qué tramo corresponde? | HY_Features para red y cuenca, SOSA / SSN para estación y observaciones, GeoSPARQL para operación espacial. | Punto sobre el borde o próximo a dos tramos con sentidos distintos. Guardá candidatos hasta contar con un anclaje respaldado. |
| ¿Qué activos permiten estudiar cobertura y precipitación de una cuenca? | GCMD Keywords para descubrimiento, ENVO o SWEET para contexto y CF Standard Names para interpretar variables. | Un catálogo etiqueta «precipitación» y el archivo ofrece una tasa promediada. Verificá variable, período y dimensiones antes de calcular un acumulado. |

---

[Mapa](../../../../../MAPA.md) · doc.eca0f5d0ca23b5
