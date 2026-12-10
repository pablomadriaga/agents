# 7. Preservá evidencia y distinguí diferencias

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Elegí qué guardar según el uso. Cuando la fuente ofrece un archivo, preservá sus bytes con los metadatos de petición, fecha, huella y vínculo a la extracción. Si necesitás reconstruir una página y sus recursos, evaluá WARC con registros de petición y respuesta, URI de destino y fecha, identificadores de registro y huellas. Una referencia `revisit` exige conservar y resolver la captura de la que depende. WACZ empaqueta archivos web con índices y metadatos para facilitar el acceso y el replay. Para una vista dinámica, contrastá la reproducción con lo capturado y registrá recursos faltantes, texto o fragmentos esenciales y el alcance de interacciones efectivamente capturadas. Aplicá las condiciones de preservación a cabeceras y contenido y mantené fuera de las capturas compartidas datos de sesión. [Campos WARC](https://iipc.github.io/warc-specifications/guidelines/warc-fields/) · [Guía de implementación WARC](https://iipc.github.io/warc-specifications/guidelines/warc-implementation-guidelines/) · [Especificación WACZ 1.2.0](https://github.com/webrecorder/specs/blob/main/wacz/1.2.0/index.md) · [Control de replay en Browsertrix](https://crawler.docs.browsertrix.com/user-guide/qa/)

| Diferencia | Cómo medirla | Evidencia que conservás |
| --- | --- | --- |
| Bytes | Compará huellas calculadas sobre el mismo nivel de representación. | Versiones originales, variante y momento de captura. |
| Estructura | Compará esquema, cantidad, claves, unidades, dominios y cardinalidad esperados. | Diagnóstico de validación, cambios por campo y versión del contrato. |
| Significado | Alineá entidad o sección y compará valores, vigencia, ámbito, definiciones, unidades y procedencia. | Valores antes y después, fragmentos o cajas de respaldo y razón para promover. |

Normalizá solo con una regla explícita de dominio y versionala. Una representación JSON canónica estabiliza el orden de propiedades y conserva el orden de elementos de arreglos. Si el corpus usa listas cuyo orden es irrelevante, ordenalas por su clave en una transformación de dominio aparte. Preservá listas ordenadas, unidades, signos, vacíos y notas que alteren el sentido. Aplicá el lector vigente a la captura vieja y a la nueva para medir cambios observables de fuente. Aplicá lector vigente y candidato a la misma captura para atribuir diferencias de extracción. Si roles, definiciones o cobertura cambiaron, guardá la revisión de esas diferencias junto a los cambios por registro. [RFC 8785](https://datatracker.ietf.org/doc/html/rfc8785#section-3.2.3) · [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/json-schema-validation) · [Atribución y reprocesamiento](../../../../ingenieria-de-datos/historia/monitoreo-incremental/senales-y-atribucion.md)

---

[Mapa](../../../../../MAPA.md) · doc.0473f60b2bfab9
