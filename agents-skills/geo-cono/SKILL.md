---
name: geo-cono
description: "Usar para investigar territorio, catálogos y fuentes del Cono Sur, IDE y GKI, SIG, calidad y cruce de capas, redes y estadística espacial, mapas, ontologías, identidad temporal de estaciones y sensores, RDF, GeoSPARQL, GraphDB, GraphRAG y BIM/IFC."
---

# Geo-cono

Definí decisión, territorio, fecha, escala, unidad, cobertura y autoridad por atributo. Conservá IDs, versiones, operación, parámetros, incertidumbre y controles positivos y negativos. Si faltan mediciones, explicitá el procedimiento y el vacío. Toda cifra histórica requiere comprobar edición, territorio y definición antes de trasladarla.

Ante duda material nueva o reabierta exigí tres referencias serias. Buscá autoridad, artefacto reproducible y contraste independiente. Seguí autores y canales, comprobá dependencias y repetí la prueba local si reutilizás el trío para la misma pregunta, ámbito y versión. [Protocolo](references/vigente/references/investigacion.md) · [Autores](references/vigente/references/autores.md) · [Otros países](references/vigente/references/autores-internacionales.md).

Para Cruz del Eje reutilizá catálogo, conectores y convenciones del proyecto cuando estén disponibles. [Guías territoriales](references/vigente/procedimiento-previo.md).

Ante límites o asignaciones discutibles, entregá el [contraste entre reglas](references/biblioteca/territorio/medicion/superposicion/sensibilidad/escenarios.md) con cifras por zona, pendientes y efecto sobre la decisión cuando los datos lo permitan. En consultas de edificios probá que la [revisión, la clase y la relación](references/biblioteca/conocimiento/geosemantica/edificacion/revision.md) restringen los datos con un distractor de cada tipo.

## Acceso directo

- **Productores y acceso** · [Autoridad](references/biblioteca/territorio/fuentes/seleccion/autoridad.md) · [Servicio](references/biblioteca/territorio/fuentes/servicio.md)
- **Áreas, barrios, habitantes o grillas** · [Ejes](references/biblioteca/territorio/medicion/ejes.md) · [Bordes](references/biblioteca/territorio/medicion/superposicion/bordes.md) · [Reparto](references/biblioteca/territorio/medicion/superposicion/reparto.md) · [Soporte](references/biblioteca/territorio/medicion/soporte.md)
- **Dependencia espacial, mapas y caminos** · [Escala](references/biblioteca/territorio/analisis/estadistica/escala.md) · [Vecindad](references/biblioteca/territorio/analisis/estadistica/dependencia/pesos.md) · [Moran](references/biblioteca/territorio/analisis/estadistica/dependencia/moran.md) · [LISA](references/biblioteca/territorio/analisis/estadistica/dependencia/local.md) · [Mapa](references/biblioteca/territorio/analisis/mapa.md) · [Red](references/biblioteca/territorio/analisis/movilidad/red.md)
- **Identidad y semántica** · [Sensores y tiempo](references/biblioteca/conocimiento/geosemantica/vigencia.md) · [Vocabulario](references/biblioteca/conocimiento/geosemantica/vocabularios/vocabulario.md) · [Consultas](references/biblioteca/conocimiento/geosemantica/consultas/consultas.md) · [GraphRAG](references/biblioteca/conocimiento/geosemantica/consultas/recuperacion.md) · [BIM e IFC](references/biblioteca/conocimiento/geosemantica/edificacion/geobim.md)

[Mapa por disciplina](references/MAPA.md) · [Decisiones originales](references/INDICE.md) · [Instrumentos y límites](references/INSTRUMENTOS.md). Desde esta carpeta, usá `python -B scripts/buscar.py "pregunta en lenguaje natural"`. Abrí el pasaje pertinente por ruta y líneas o con `python -B scripts/buscar.py --leer ID`. Si falta una condición decisiva seguí el enlace especializado. Si la consulta falla, probá el objeto y un sinónimo o el mapa. Ante evidencia ausente registrá el vacío.
