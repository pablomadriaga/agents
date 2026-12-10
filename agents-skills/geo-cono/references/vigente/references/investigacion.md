# Protocolo de investigación

[Volver a geo-cono](../procedimiento-previo.md) · [Bibliografía](bibliografia.md) · [Autores y canales](autores.md) · [Directorio de fuentes](directorio-fuentes.md)

## Tres referencias por duda

Una duda material puede cambiar una clase o un enlace, la interpretación de un dato, el motor o procedimiento elegido, o una afirmación pública. Escribila de forma comprobable. Agrupá preguntas solo si se resuelven con exactamente la misma evidencia. Reutilizá un trío documentado si coincide la pregunta, el estándar, la versión y el ámbito. Reabrí la búsqueda si cambia cualquiera de esas condiciones o si la prueba local contradice la resolución previa.

Una comprobación directa sobre una capa identificada, con método y alcance establecidos, se acredita con su evidencia reproducible. Si en esa comprobación aparece una duda técnica material sobre qué acredita la capa o cómo debe calcularse el resultado, aplicá los pasos de esta sección.

1. **Abrí la fuente responsable.** Buscá el estándar en su publicación oficial, el organismo productor para cobertura y significado, el paper del equipo investigador para resultados y el manual de la versión operada para soporte. Leé la sección que acredita la proposición.
2. **Abrí otra página que permita comprobarla.** Buscá ejemplos oficiales, código, dataset de evaluación, revisión, notas de versión o un caso reproducido. Registrá qué aspecto adicional respalda.
3. **Abrí una tercera página seria.** Buscá otra institución, otro equipo, una implementación independiente o una publicación académica que examine los límites. Si tres URL dependen del mismo experimento, registrá la dependencia y buscale un contraste separado sobre la afirmación que quieras generalizar.
4. **Investigá los autores.** Identificá la firma y enlazá una fuente de identidad o trayectoria. Buscá un blog personal, revista, canal institucional, repositorio de publicaciones o charla del autor. Leé una pieza técnica atribuida y anotá la práctica que aporta, su ámbito y su límite. Si no aparece un blog atribuible, registrá el canal comprobado. Para fuentes institucionales, acreditá al organismo y a la persona cuando la firma figure.
5. **Cerrá con evidencia y una decisión.** Anotá qué respondió cada fuente, versión, jurisdicción, fecha y dependencias. Ejecutá una prueba local cuando el resultado dependa de capacidades o datos particulares. Si la evidencia disponible no permite decidir, guardá qué se verificó y cuál es la afirmación pendiente.

Preferí documentación oficial, artículos de autores, repositorios mantenidos y trabajo publicado por instituciones identificables. Excluí agregadores sin autor y fecha verificable, resúmenes duplicados y resultados sin páginas abiertas. La autoridad es temática. Un manual de base de datos acredita su API y las mediciones de su proveedor, una IDE puede acreditar metadatos y un organismo sectorial puede acreditar el estado de una obra. La cobertura de cada uno se comprueba en la publicación.

## Cómo encontrar autores, blogs y medios técnicos

1. Buscá la pregunta en español, inglés y, cuando corresponda, en la lengua de publicación. Combiná el nombre oficial del proyecto, el término técnico local y el tipo de pieza que buscás. Para Corea del Sur, por ejemplo, probá «Seoul spatial knowledge graph», `공간지식그래프 서울` y `국가기본도 객체 지식 그래프`.
2. Abrí el trabajo original. Tomá de la firma el nombre, variantes de escritura y afiliación al publicar. Contrastá con la página de universidad, laboratorio, repositorio o un ORCID que enlace el trabajo. Agrupá al autor por la afiliación comprobada. Desambiguá transliteraciones cuando varias personas compartan nombre.
3. Buscá un blog o página mantenida por el autor, el archivo de su laboratorio o empleador, una revista técnica, o una charla o entrevista que haya firmado o protagonizado. Conservá el enlace a la pieza leída además del canal general. Si solo encontrás perfil institucional y publicaciones, registrá esos canales.
4. Extraé una decisión verificable por pieza. Identificá qué práctica propone o permite inferir, para qué datos y versión sirve, qué evidencia aporta y qué la refutaría en tu caso. Contrastá antes de generalizar sobre desempeño, adopción nacional o interoperabilidad.
5. Vinculá la práctica con una sección operativa si cambia una decisión. Agregá un control o ejemplo mínimo. Si la idea requiere un volumen, un marco legal o una calidad de entrada que tu proyecto todavía no tiene, registrá la condición de adopción.

Una ficha guarda **nombre original y variantes**, **afiliación**, **obra y rol**, **canal público**, **práctica extraída** y **condición de aplicación**. Contá cada persona una vez aunque aparezca en varios proyectos. Un artículo, un blog y una entrevista sobre un mismo estudio pueden ampliar contexto y siguen siendo una sola línea de evidencia para su resultado.

## Registro compacto

```text
Duda:
Qué decisión cambia:
Páginas abiertas:
  1. URL, sección, tipo, versión y qué demuestra.
  2. URL, sección, tipo, versión y qué comprueba.
  3. URL, sección, tipo, versión, independencia y qué contrasta.
Autoría y canal público:
Discrepancia o límite:
Prueba local y resultado observado:
Decisión y fecha:
```

## Dudas resueltas en la investigación inicial

| Duda | Tres referencias y su función | Decisión |
| --- | --- | --- |
| ¿Puedo asumir que todo WGS 84 usa orden lon/lat? | [GeoSPARQL §10.8](https://docs.ogc.org/is/22-047r1/22-047r1.html) fija los ejes de los literales. [PROJ](https://proj.org/en/stable/faq.html) documenta el manejo práctico. [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) fija el intercambio GeoJSON | Verificar la convención por interfaz y un punto de control |
| ¿La recomendación de usar sameAs basta para fusionar dos registros candidatos? | [DataAIHub](https://www.dataaihub.co/learn/knowledge-graph-best-practices) presenta el consejo. [OWL 2](https://www.w3.org/TR/owl2-syntax/) explica identidad semántica. [Hogan y colegas](https://arxiv.org/abs/2003.02320) separan identidad y contexto en el modelado | Mantener candidatos reversibles hasta probar identidad y propagación |
| ¿GraphDB implementa lo que la especificación permite pedir? | [OGC GeoSPARQL](https://docs.ogc.org/is/22-047r1/22-047r1.html) enumera clases. [GraphDB 11.1](https://graphdb.ontotext.com/documentation/11.1/geosparql-support.html) documenta su plugin. [benchmark de Car y colaboradores](https://arxiv.org/abs/2102.06139) muestra cómo comprobar implementaciones | Probar función, CRS y configuración en la versión instalada. El benchmark metodológico no certifica la instancia |
| ¿El F1 de 0,81 acredita calidad para rutas tras una inundación local? | [Graphwise](https://graphwise.ai/blog/geoai-how-graphrag-unlocks-complex-geospatial-knowledge/) divulga el resultado. [tesis de Groß](https://utheses.univie.ac.at/detail/76126) define el experimento. [GeoQuestions1089](https://cgi.di.uoa.gr/~koubarak/publications/2023/ISWC_2023_GeoQuestions_paper-3.pdf) ofrece una evaluación independiente de preguntas geoespaciales | La nota y la tesis comparten evidencia. Usar una evaluación local con red y cierres verificados |
| ¿Del catálogo paso directamente a una geometría apta? | [OGC Records](https://docs.ogc.org/is/20-004r1/20-004r1.html) especifica descubrimiento. [OGC Features](https://docs.ogc.org/is/17-069r4/17-069r4.html) define acceso a entidades. [IDERA](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf) aporta el significado de objetos para el ámbito argentino | Conservar vínculo entre registro, distribución y capa normalizada. Validar uso contra capa y contrato |

## Decisiones relacionadas

- [Del visor a la capa reproducible](../../biblioteca/territorio/fuentes/servicio.md)
- [¿Quién puede respaldar este atributo?](../../biblioteca/territorio/fuentes/seleccion/autoridad.md)

---

[Mapa](../../MAPA.md) · doc.52ef9db924d633
