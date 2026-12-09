# De la IDE a la infraestructura de conocimiento geoespacial

[Volver a geo-cono](../SKILL.md) · [Directorio de fuentes](directorio-fuentes.md) · [Casos de aplicación](casos.md) · [Ciclo de análisis](ciclo-analisis.md)

## Índice

- [Qué aporta el razonamiento geográfico](#qué-aporta-el-razonamiento-geográfico)
- [Cómo se complementan la IDE y la GKI](#cómo-se-complementan-la-ide-y-la-gki)
- [Nueve vías de implementación](#nueve-vías-de-implementación)
- [Cómo decidir si un piloto se sostiene](#cómo-decidir-si-un-piloto-se-sostiene)

## Qué aporta el razonamiento geográfico

Golledge estudia cómo el pensamiento geográfico organiza fenómenos naturales y humanos mediante conceptos y relaciones espaciales. You y Lin estudian cómo integrar información, contexto, reglas y modelos en entornos geográficos virtuales para explicar fenómenos y resolver preguntas. La práctica es escribir primero la pregunta y especificar qué relaciones, operaciones y condiciones permiten contestarla. Elegí un caso que pueda refutar la interpretación. [Golledge, 2002](https://doi.org/10.1111/1467-8306.00276) · [You y Lin, 2016](https://doi.org/10.1080/19475683.2016.1199594).

Ejemplo. Una capa representa el cauce, otra la cobertura forestal y otra el área urbanizada. Una operación geométrica puede establecer cuánto se solapan dentro de la cuenca para las revisiones elegidas. Una afirmación como «el cambio forestal causó el anegamiento» requiere evidencia temporal y un método capaz de evaluar explicaciones alternativas. Una simulación puede explorar ese mecanismo y conserva su condición de escenario, junto con supuestos y límites.

| Tipo de resultado | Condiciones para usarlo |
| --- | --- |
| Hecho reportado u observación | Fuente o sensor, objeto, fecha del fenómeno, método, cobertura y calidad aplicable |
| Relación calculada | Operación reproducible, insumos, CRS, resolución o tolerancia y revisión |
| Inferencia por regla | Regla versionada, hechos que la activaron, ámbito y prueba que distinga un falso positivo |
| Predicción, clasificación o simulación | Modelo, versión, parámetros, datos de entrada, evaluación e incertidumbre. En simulación, también escenario y condiciones iniciales |
| Decisión | Criterio, responsable, evidencia empleada, momento y modo de corrección |

## Cómo se complementan la IDE y la GKI

Una **Infraestructura de Datos Espaciales (IDE)** articula instituciones, políticas, capacidades, catálogos, estándares y servicios que hacen posible descubrir y reutilizar datos. Una **Infraestructura de Conocimiento Geoespacial (GKI)** aprovecha esas capacidades y suma significado compartido, relaciones, reglas, modelos y procesos para interpretar datos en un contexto y apoyar decisiones. La arquitectura puede incluir un grafo interoperable, consultas SIG, procesos ráster, simulación o GeoAI de acuerdo con la pregunta. [Programa GKI de Geospatial World](https://geospatialworld.net/consulting/gki-campaign.html) · [Documento sobre GKI en Interoperable Europe](https://interoperable-europe.ec.europa.eu/collection/elise-european-location-interoperability-solutions-e-government/news/white-paper-geospatial-knowledge-infrastructure).

Probá explícitamente qué puede consumir otro sistema y qué significado se conserva al integrar la información. [Interoperabilidad técnica y semántica](interoperabilidad.md).

| Paso | Qué debería poder comprobar otra persona |
| --- | --- |
| Descubrimiento y acceso | Qué ofrece el catálogo, quién produce la capa, a qué escala sirve y cómo recuperar la revisión usada |
| Integración técnica | Qué formato, versión de protocolo, CRS y ejes se usaron. Si hay agregación, con qué resolución, unidad y cobertura |
| Integración semántica | Qué significa cada objeto, atributo y vínculo y de qué autoridad, vocabulario o revisión procede |
| Cálculo e interpretación | Qué consulta, regla, modelo o flujo se ejecutó, con qué insumos y qué hipótesis o límites afectan el resultado |
| Uso y revisión | Qué decisión puede apoyar la salida, quién responde por ella y cómo se registra una observación o corrección |

Cuando integres fuentes de dominios distintos, vinculá por identificador, tiempo y representación apropiada. Si incorporás BIM, conservá la versión del modelo, el identificador del objeto, la georreferenciación y su alcance documental. Si incorporás IoT, distinguí sensor, propiedad, procedimiento, tiempo del fenómeno y resultado. Para estadísticas, usá unidad territorial y período acordes al universo y denominador. Materializá un enlace solo si su evidencia y sus consecuencias son comprobables. [Modelado y evidencia](modelado.md) · [Directorio de fuentes](directorio-fuentes.md).

### Estándares según la decisión

- Para descubrir recursos, considerá el perfil de metadatos aplicable, ISO 19115, DCAT y catálogos CSW, OGC API Records o STAC según el recurso. En Argentina consultá **el Perfil de Metadatos IDERA** por tipo de recurso y, por separado, **el Catálogo de Objetos Geográficos IDERA** para el significado de las clases.
- Para documentar aptitud, usá la dimensión necesaria de calidad, el método y el resultado de la evaluación. ISO 19157-1 es una referencia para estructurarla. Una declaración sin prueba carece de valor como evaluación.
- Para cruces de jurisdicciones, comprobá el instrumento, el perfil nacional o local y el mapeo adoptado. INSPIRE ofrece una referencia europea para armonización y servicios. La conformidad se acredita contra requisitos concretos.

Fuentes [ISO 19115‑1](https://www.iso.org/standard/53798.html) · [ISO 19157‑1](https://committee.iso.org/sites/tc211/home/projects/projects---complete-list/iso-19157-1.html) · [Perfil de Metadatos IDERA](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) · [Catálogo de Objetos IDERA](https://www.idera.gob.ar/index.php/recursos/catalogo-de-og-y-dbyf) · [Base de conocimiento INSPIRE](https://knowledge-base.inspire.ec.europa.eu/index_en).

## Nueve vías de implementación

Usá el **UN‑IGIF** para revisar qué necesita una IDE o GKI para funcionar y sostenerse. Aplicá en un piloto los aspectos que condicionan su pregunta, su publicación o su continuidad. En un programa institucional, registrá responsables, evidencias y asuntos abiertos para las nueve vías. [Guía de las nueve vías estratégicas](https://ggim.un.org/UN-IGIF/documents/UN-IGIF_Quick_Reference_Guide.pdf).

| Vía | Decisión y evidencia que conviene dejar |
| --- | --- |
| 1. Gobernanza e instituciones | Identificá organismo competente, custodio, operador y responsable de resolver errores o discrepancias. Probá adónde llega una corrección si la capa y su ficha tienen responsables distintos. |
| 2. Marco legal y políticas | Registrá la licencia por distribución, las condiciones para uso, publicación y derivados, y la autoridad que decide excepciones. En información sensible, acordá qué detalle es necesario, quién puede acceder y cómo se publica un agregado defendible. Verificá la disposición aplicable con la fuente competente. |
| 3. Aspectos financieros | Estimá por separado puesta en marcha y operación recurrente. Incluí horas de actualización y soporte, almacenamiento, cómputo, tráfico, acceso a fuentes y licencias según corresponda. Registrá quién financia y mantiene el servicio y qué parte se puede seguir ofreciendo si una fuente o un presupuesto se pierde. |
| 4. Datos | Acordá identificadores, capas de referencia, frecuencia de revisión y calidad para el uso. Probá cobertura, escala, denominador y vigencia con un caso y una carencia conocida. |
| 5. Innovación | Fijá una pregunta, una línea de base, una mejora observable y una condición de adopción. Inspeccioná también falsos positivos, carga de mantenimiento y capacidad de repetir el ensayo. |
| 6. Estándares | Elegí perfiles por contrato. Probá el intercambio o consulta que requiere el proyecto con cliente, servidor, versión y evidencia de conformidad aplicable. |
| 7. Alianzas | Acordá con cada socio qué entrega, con qué licencia y cadencia, quién recibe avisos y cómo se corrige una publicación ya distribuida. Confirmá el acuerdo con una entrega o actualización de prueba. |
| 8. Capacidades y educación | Identificá habilidades de quienes producen, revisan y usan la información. Prepará recorridos cortos para regenerar una capa, revisar un hallazgo y explicar su incertidumbre. Comprobá que otra persona pueda repetir un caso sin asistencia. |
| 9. Comunicación y participación | Diseñá un canal para señalar errores y aportar documentación. Registrá alcance, revisión, evidencia y respuesta de cada corrección sustantiva. Publicá fecha y estado del hallazgo y explicá cómo una persona puede comprobarlo. |

## Cómo decidir si un piloto se sostiene

1. Elegí la decisión territorial y el resultado comprobable que produce la IDE existente. Fijá qué dimensión mejoraría la GKI, por ejemplo tiempo de revisión, cobertura comprobada, detección de errores o capacidad de explicar el resultado.
2. Reproducí la cadena con una fuente válida y un caso difícil, como una capa fuera de fecha, una contradicción o un camino cartográfico sin parte de transitabilidad. Compará el resultado, el tiempo y el costo operativo con la línea de base.
3. Antes de pasar el piloto a operación continua, verificá custodia, permisos, procedimiento de actualización, horas de mantenimiento y modo de corrección. Registrá responsable, frecuencia, costo estimado y qué salida se ofrece ante caída de una dependencia. Si el operador todavía no está asignado, el resultado puede quedar como piloto fechado con alcance explícito. [Guía de financiamiento UN‑IGIF](https://ggim.un.org/UN-IGIF/documents/UN-IGIF_Funding_Guide.pdf) · [Operación y publicación](operacion.md).

En el Observatorio, una pregunta de partida puede ser «¿qué escuelas tienen un acceso comprobado tras una crecida?». El caso combina catálogos y fuentes existentes con un cálculo de red, la evidencia temporal por tramo y una ficha que puede corregirse. [Caso con controles](casos.md#cómo-pasar-de-las-capas-a-una-decisión-después-de-una-crecida).
