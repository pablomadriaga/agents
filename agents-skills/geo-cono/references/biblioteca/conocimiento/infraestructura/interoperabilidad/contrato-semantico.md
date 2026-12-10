# Contrato semántico

[Interoperabilidad técnica y semántica](../../../../vigente/references/interoperabilidad.md)


Definí primero qué pregunta debe responder la integración. Para cada concepto que interviene, redactá su definición, el tipo de entidad al que se aplica y qué relaciones autoriza. Usá vocabularios y catálogos de objetos cuando su semántica coincida con el dominio. El perfil de metadatos describe el recurso. El catálogo de objetos describe el significado de las clases o atributos. [Perfil de Metadatos IDERA](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) · [Spatial Data on the Web Best Practices](https://www.w3.org/TR/sdw-bp/).

En Argentina, verificá los estándares de códigos y nombres de entidades compartidas. Guardá identificadores con ceros significativos como texto. Para fracciones, radios u otras unidades que cambian entre ediciones, fijá el marco geoestadístico y el período. Comprobá si el ID identifica la misma entidad administrativa, estadística o territorial en cada fuente. [Guía argentina de entidades interoperables](https://datosgobar.github.io/paquete-apertura-datos/guia-interoperables/).

Para mapear una capa al COG‑IDERA en RDF, verificá la entrada del catálogo, su clase o propiedad implementable, el IRI y la revisión. [Uso del COG‑IDERA](../../geosemantica/vocabularios/diseno-ontologias/usar-el-catalogo-de-objetos-geograficos-de-ider.md) · [Ontologías y vocabularios para geociencias](../../../../vigente/references/ontologias-geociencias.md).

| Qué reconciliar | Qué registrar y probar |
| --- | --- |
| Identidad de entidad | ID y espacio de nombres por productor, tipo, autoridad, evidencia de correspondencia y vigencia. Probá códigos reutilizados, homónimos y estaciones cercanas. |
| Clase o vocabulario | Término de origen, concepto de destino, versión, significado, alcance y regla de correspondencia. Explicá categorías más amplias o más estrechas y límites de la traducción. |
| Atributo u observación | Propiedad observada, entidad o fenómeno, procedimiento, unidad, referencia, intervalo, estadístico y calidad. Convertí solo unidades o referencias con reglas justificadas. |
| Geometría y relación | ID de representaciones, CRS, ejes, escala, período y predicado exacto. Probá igualdad espacial, contacto de borde y conectividad por separado si afectan la pregunta. |
| Regla o inferencia | Premisas, versión, criterio, ámbito y evidencia que activa la conclusión. Probá un caso positivo y uno parecido que deba quedar fuera. Conservá el estado de inferencia. |

Guardá una tabla de correspondencias con **productor y término de origen**, **IRI o código de destino**, **tipo de mapeo**, **transformación**, **versión y vigencia**, **evidencia** y **decisión de revisión**. Para dos vocabularios usá mapeos SKOS donde corresponda. Una similitud candidata se conserva con su evidencia y estado. `owl:sameAs` expresa identidad de individuos y requiere una comprobación más fuerte porque propaga propiedades y tipos. [SKOS](https://www.w3.org/TR/skos-reference/) · [OWL 2](https://www.w3.org/TR/owl2-primer/) · [Identidad y correspondencias](../../geosemantica/vocabularios/modelado/identidad-y-correspondencias.md).

---

[Mapa](../../../../MAPA.md) · doc.76a2330e37a24f
