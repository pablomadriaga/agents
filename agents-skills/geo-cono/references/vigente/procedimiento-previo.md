---
name: geo-cono
description: "Usar al investigar o implementar IDE, infraestructuras de conocimiento geoespacial (GKI), grafos geoespaciales, RDF, GeoSPARQL, catálogos territoriales, calidad de cruces de capas, análisis espacial, cartografía temática, rutas, análisis de redes territoriales con NetworkX, Spatial GraphRAG o integración BIM/IFC con grafos y SIG. Abarca el Cono Sur con foco en Argentina y ejemplos del Observatorio Cruz del Eje."
---

# geo-cono

Construí respuestas territoriales que puedan verificarse desde la fuente hasta el resultado. Empezá por una pregunta real y elegí la representación mínima que permita contestarla y reproducir el cálculo.

La IDE aporta acceso a datos y servicios interoperables. Una GKI se apoya en esa base y agrega semántica, contexto, reglas, modelos y procesos para interpretar el territorio y apoyar decisiones.

## Elegí la ruta de lectura

| Qué necesitás resolver | Abrí |
| --- | --- |
| Razonamiento geográfico, relación entre IDE y GKI, gobernanza, financiamiento o adopción de un piloto | [Infraestructura de conocimiento geoespacial](references/infraestructura-conocimiento.md) |
| Encontrar una fuente pública, estadística, satelital o científica y verificar qué entrega su geoservicio | [Directorio de fuentes y geoservicios](references/directorio-fuentes.md) |
| Elegir una API argentina y comprobar su contrato, acceso, datos y alcance | [APIs y geoservicios argentinos](references/apis-argentinas.md) |
| Integrar sistemas y verificar que el intercambio conserve significado, unidades, identidad y reglas | [Interoperabilidad técnica y semántica](references/interoperabilidad.md) |
| Objetos, registros, homónimos, ontología, grafos, observaciones, tiempo, procedencia y SHACL | [Modelado y evidencia](references/modelado.md) |
| Elegir una ontología o vocabulario de geociencias, diseñar preguntas de competencia o aplicar el COG‑IDERA en RDF | [Las 14 entradas de geociencias](references/ontologias-geociencias.md) · [Diseño y verificación de ontologías](references/diseno-ontologias.md) |
| Cargar un grafo en GraphDB, consultar cauces con SPARQL o GeoSPARQL y verificar inferencias | [Ejemplo reproducible de Neuquén](references/graphdb-neuquen.md) |
| Consultar componentes por edificio y planta, enlazar BIM/IFC con RDF o integrar ciudad 3D, navegación interior y sensores | [BIM, IFC y GeoBIM con el ejemplo chatex1](references/bim-ifc-geobim.md) |
| CRS, ejes, geometrías, distancia, topología, grillas, rutas o compatibilidad del motor | [Cálculo geoespacial](references/geometria.md) |
| Calcular rutas de menor costo, cartografiar flujos, medir redes territoriales o detectar comunidades con NetworkX | [Análisis de redes con NetworkX](references/analisis-redes-networkx.md) |
| Aptitud de capas, superposición, compatibilidad y validez de relaciones derivadas | [Calidad de capas y relaciones](references/calidad-relaciones.md) |
| Explicar una discrepancia, descubrir qué oculta un agregado o ver qué cambia al representar el territorio de otra manera | [Descubrimiento territorial](references/descubrimiento-territorial.md) |
| Comprender datos, explorar, modelar, validar y comunicar mediante cartografía temática | [Ciclo de análisis](references/ciclo-analisis.md) |
| Elegir y reproducir cálculos en QGIS, PyQGIS, ArcPy, ArcGIS Notebooks, R, Julia, Python o JavaScript | [Herramientas de análisis](references/herramientas-analisis.md) |
| IDERA, registros de catálogo, APIs argentinas, IDE regionales, cartografía y censos | [Fuentes del Cono Sur](references/fuentes-cono-sur.md) |
| Ingesta, deltas, versionado, pruebas, rendimiento o recuperación | [Operación y publicación](references/operacion.md) |
| Lenguaje natural, generación de consultas, RAG documental o evaluación | [Spatial GraphRAG](references/graphrag.md) |
| Duda técnica, discrepancia, decisión de arquitectura o actualización de la skill | [Protocolo de investigación](references/investigacion.md) |
| Desarrollos en Asia, Europa oriental e Israel que puedan adaptarse a un problema territorial | [Desarrollos internacionales](references/desarrollos-internacionales.md) y [Autores de los seis países](references/autores-internacionales.md) |
| Ejemplo de trabajo y casos adversos reproducibles con datos sintéticos | [Casos de aplicación](references/casos.md) |
| Referencias primarias, evidencia inicial y personas de referencia | [Bibliografía comentada](references/bibliografia.md) y [Autores y canales](references/autores.md) |

## Flujo de trabajo

1. **Precisá la pregunta.** Identificá entidad, área, fecha del hecho, escala, unidad, universo y criterio de resolución. Para acceso, definí anclajes, modo, sentido y evidencia de transitabilidad. Acordá qué salida cabe si faltan datos, existen versiones incompatibles o la fuente está caída.
2. **Leé el contrato existente.** Localizá catálogo, capas originales, datos normalizados, ontología, consultas y pruebas del repositorio. Identificá el productor competente por atributo. Si falta una fuente, buscala por pregunta, jurisdicción, escala y período en el [directorio](references/directorio-fuentes.md) o en [APIs argentinas](references/apis-argentinas.md). Para unir fuentes, probá el intercambio y el mapeo semántico. Conservá IDs, registros originales y revisión. [Interoperabilidad](references/interoperabilidad.md).
3. **Investigá toda duda técnica material.** Buscá y revisá al menos **tres páginas serias y pertinentes por duda nueva o reabierta**. Si ya hay una resolución documentada para el mismo alcance y versión, retomá sus tres fuentes y ejecutá el control local correspondiente. Buscá un estándar o productor, un artefacto verificable y un contraste independiente cuando existan. Identificá a los autores y seguí sus publicaciones firmadas desde su blog, revista o canal institucional. Registrá qué resuelve la duda y qué queda pendiente. [Protocolo completo](references/investigacion.md).
4. **Comprendé, explorá y probá.** Confirmá estructura, calidad y significado. Para un cruce, verificá cada capa, su compatibilidad con las otras y qué relación acredita el resultado. Elegí la prueba que puede refutarlo. Para una ruta inspeccioná aristas y restricciones. Para identidad exigí evidencia entre IDs. Para un hallazgo documental conservá localizador, revisión y origen. Cuando una prueba falle, volvé a explorar los casos y corregí insumos o hipótesis según la causa. [Ciclo de análisis](references/ciclo-analisis.md).
5. **Entregá una salida revisable.** Incluí hallazgo, calificación, ámbito y fecha, método observable, identificadores, versiones, evidencia y la carencia concreta si afecta el resultado. Distinguí ausencia documentada, cobertura insuficiente, fuente indisponible y resultado vacío válido. Adjuntá consulta, receta o prueba cuando sea parte del trabajo. Si corregís una afirmación publicada, guardá qué cambió, por qué, con qué fuente y desde cuándo.

Si el encargo busca explicar una diferencia, encontrar un patrón territorial o comprobar si cambia una prioridad, guardá el resultado principal y seguí [Descubrimiento territorial](references/descubrimiento-territorial.md). Localizá las entidades que más cambian la conclusión y contrastá una explicación rival antes de informar un hallazgo adicional.

## Decisiones que evitan falsos resultados

- Identidad, relación espacial, conectividad, acceso acreditado y responsabilidad institucional requieren evidencias diferentes. Una capa oficial acredita lo que su productor afirma con su cobertura, escala y fecha.
- Una geometría representa un objeto bajo una fuente, un método y una revisión. Conservá CRS, ejes, unidades y anclajes. Primero verificá la operación y los límites del motor con un control positivo y otro negativo.
- RDF y los grafos nombrados organizan aserciones. PROV describe cómo se obtuvieron. SHACL verifica condiciones explícitas. La validez geométrica y la verdad de una afirmación requieren controles adicionales.
- Para incorporar una ontología o vocabulario, fijá la pregunta que resuelve, el término y versión, el significado de cada vínculo y la prueba que puede refutarlo. Diferenciá referencias, mapeos e importaciones de axiomas.
- Una relación calculada, una inferencia y una simulación conservan el método, la revisión y las condiciones que les dan sentido. Una decisión pública tiene responsable y evidencia de respaldo.
- Indexá y materializá cuando una consulta representativa justifique la operación. Conservá una revisión anterior utilizable y una forma de reproducir el resultado. Tratá errores de servicio y parciales como incidencias de ingesta.
- En GraphRAG, el modelo propone una consulta o redacta a partir de evidencia devuelta. El servicio valida y ejecuta. La respuesta cita registros y revisiones. Los resultados del modelo, inferencias del motor y hechos de las fuentes conservan su origen.
- En BIM, resolvé edificio y planta dentro de una revisión y devolvé instancias con `GlobalId` y relación IFC comprobable. Separá contención principal, referencia a otra planta y coincidencia geométrica. [Guía BIM](references/bim-ifc-geobim.md).

## Aplicación al Observatorio Cruz del Eje

- Aplicá `AGENTS.md` y las convenciones del área. Si extendés el prototipo en R, abrí `prototipo-r/ARQUITECTURA.md`. Reutilizá catálogo y conectores existentes. Las consultas nuevas a fuentes territoriales requieren la acción explícita que fija el proyecto.
- Usá IDERA para el tipo de objeto, GeoSPARQL para representar y consultar geometrías, PROV para linaje y OGC API Records para descubrimiento cuando corresponda. Medí el soporte concreto de la instancia de GraphDB. Preservá los contratos de HTTP, casos de uso, cálculo y acceso a fuentes.
- Verificá la propuesta con una pregunta del departamento y un caso que pueda refutarla. Vinculá por identificadores los grafos de entidades territoriales, observaciones, documentos históricos y resultados derivados. Conservá publicación, vigencia del hecho y registro en el Observatorio.
- Una ficha pública de rendición de cuentas lleva hallazgo, calificación, responsabilidad acreditada, revisión y fuente. Aplicá el mismo criterio a cualquier gestión y registrá correcciones sustantivas.

---

[Mapa](../MAPA.md) · doc.c7618bf21178fa
