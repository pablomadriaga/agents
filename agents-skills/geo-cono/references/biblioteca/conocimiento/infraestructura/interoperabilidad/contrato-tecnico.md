# Contrato técnico

[Interoperabilidad técnica y semántica](../../../../vigente/references/interoperabilidad.md)


1. **Descubrí y elegí la distribución.** Un registro de CSW u OGC API Records permite localizar servicios, documentación y descargas. Guardá identificador del registro y de la distribución, emisor, versión y licencia.
2. **Comprobá qué se puede intercambiar.** WMS y WMTS sirven imágenes y teselas para visualización. WFS y OGC API Features sirven entidades. WCS sirve coberturas con valores. REST y ArcGIS REST declaran sus recursos, esquemas y parámetros. Elegí la distribución de acuerdo con la operación. [Matriz de protocolos y pruebas](../../../territorio/fuentes/servicios/directorio-fuentes/servicios-geoespaciales-ogc.md).
3. **Hacé una lectura reproducible.** Registrá consulta, revisión, formatos, campos, IDs, CRS, ejes, unidad, zona horaria y tratamiento de nulos. Probá un recurso conocido, un filtro sin resultados y un fallo representativo. Comprobá autenticación, paginación y alcance por separado. Validá el contrato documentado y la respuesta que realmente devuelve el servidor.
4. **Retené diferencias útiles.** Conservá los originales. Una normalización puede cambiar coordenadas, unidades o representación de fechas. Registrá qué cambió, el método y las pérdidas. En el Observatorio, preservá el contrato HTTP de la interfaz y aislá el acceso a fuentes del cálculo.

---

[Mapa](../../../../MAPA.md) · doc.f61354c6bee851
