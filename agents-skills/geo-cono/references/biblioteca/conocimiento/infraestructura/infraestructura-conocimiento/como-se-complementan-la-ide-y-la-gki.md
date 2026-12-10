# Cómo se complementan la IDE y la GKI

[De la IDE a la infraestructura de conocimiento geoespacial](../../../../vigente/references/infraestructura-conocimiento.md)


Una **Infraestructura de Datos Espaciales (IDE)** articula instituciones, políticas, capacidades, catálogos, estándares y servicios que hacen posible descubrir y reutilizar datos. Una **Infraestructura de Conocimiento Geoespacial (GKI)** aprovecha esas capacidades y suma significado compartido, relaciones, reglas, modelos y procesos para interpretar datos en un contexto y apoyar decisiones. La arquitectura puede incluir un grafo interoperable, consultas SIG, procesos ráster, simulación o GeoAI de acuerdo con la pregunta. [Programa GKI de Geospatial World](https://geospatialworld.net/consulting/gki-campaign.html) · [Documento sobre GKI en Interoperable Europe](https://interoperable-europe.ec.europa.eu/collection/elise-european-location-interoperability-solutions-e-government/news/white-paper-geospatial-knowledge-infrastructure).

Probá explícitamente qué puede consumir otro sistema y qué significado se conserva al integrar la información. [Interoperabilidad técnica y semántica](../../../../vigente/references/interoperabilidad.md).

| Paso | Qué debería poder comprobar otra persona |
| --- | --- |
| Descubrimiento y acceso | Qué ofrece el catálogo, quién produce la capa, a qué escala sirve y cómo recuperar la revisión usada |
| Integración técnica | Qué formato, versión de protocolo, CRS y ejes se usaron. Si hay agregación, con qué resolución, unidad y cobertura |
| Integración semántica | Qué significa cada objeto, atributo y vínculo y de qué autoridad, vocabulario o revisión procede |
| Cálculo e interpretación | Qué consulta, regla, modelo o flujo se ejecutó, con qué insumos y qué hipótesis o límites afectan el resultado |
| Uso y revisión | Qué decisión puede apoyar la salida, quién responde por ella y cómo se registra una observación o corrección |

Cuando integres fuentes de dominios distintos, vinculá por identificador, tiempo y representación apropiada. Si incorporás BIM, conservá la versión del modelo, el identificador del objeto, la georreferenciación y su alcance documental. Si incorporás IoT, distinguí sensor, propiedad, procedimiento, tiempo del fenómeno y resultado. Para estadísticas, usá unidad territorial y período acordes al universo y denominador. Materializá un enlace solo si su evidencia y sus consecuencias son comprobables. [Modelado y evidencia](../../../../vigente/references/modelado.md) · [Directorio de fuentes](../../../../vigente/references/directorio-fuentes.md).

### Estándares según la decisión

- Para descubrir recursos, considerá el perfil de metadatos aplicable, ISO 19115, DCAT y catálogos CSW, OGC API Records o STAC según el recurso. En Argentina consultá **el Perfil de Metadatos IDERA** por tipo de recurso y, por separado, **el Catálogo de Objetos Geográficos IDERA** para el significado de las clases.
- Para documentar aptitud, usá la dimensión necesaria de calidad, el método y el resultado de la evaluación. ISO 19157-1 es una referencia para estructurarla. Una declaración sin prueba carece de valor como evaluación.
- Para cruces de jurisdicciones, comprobá el instrumento, el perfil nacional o local y el mapeo adoptado. INSPIRE ofrece una referencia europea para armonización y servicios. La conformidad se acredita contra requisitos concretos.

Fuentes [ISO 19115‑1](https://www.iso.org/standard/53798.html) · [ISO 19157‑1](https://committee.iso.org/sites/tc211/home/projects/projects---complete-list/iso-19157-1.html) · [Perfil de Metadatos IDERA](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) · [Catálogo de Objetos IDERA](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf) · [Base de conocimiento INSPIRE](https://knowledge-base.inspire.ec.europa.eu/index_en).

---

[Mapa](../../../../MAPA.md) · doc.299cb961887204
