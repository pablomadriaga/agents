# Cómo comprobar una integración

[APIs y geoservicios argentinos](../../../../../vigente/references/apis-argentinas.md)


1. Revisá conectores y capturas existentes. En el Observatorio hay contratos locales que ilustran Georef, las estaciones INA, IDECOR, APRHI y archivos de pronóstico SMN. La incorporación al directorio habilita su evaluación documental. Las consultas del proyecto a fuentes externas siguen el alcance explícito indicado en `AGENTS.md`.
2. Elegí una ruta de muestra acotada y sin efectos de escritura. Registrá organismo, recurso, versión, fecha de consulta, método, filtro y respuesta. Probá `GetCapabilities`, OpenAPI o metadatos cuando baste, y un registro o una ventana pequeña para comprobar el dato.
3. Verificá contenido real además del código HTTP. Una respuesta puede ser JSON válido y contener un error lógico, o identificarse como HTML y traer un archivo de especificación. Probá esquemas, paginación, unidades, ejes, fechas y relación entre catálogo y dato. Conservá tanto un ejemplo válido como un caso sin resultados.
4. Registrá accesibilidad y significado por separado. Un 401 se registra como autenticación requerida para la consulta. Una respuesta incompleta se registra como parcial. Un portal que devuelve HTML acredita el acceso al portal. Una serie válida sin observaciones para el filtro informa el alcance de esa consulta.
5. Antes de unir fuentes, comprobá clases, ID y vigencia, unidad, referencia y soporte espacial o temporal. Conservá el contrato de la [interoperabilidad semántica](../../../../conocimiento/infraestructura/interoperabilidad/contrato-semantico.md).

---

[Mapa](../../../../../MAPA.md) · doc.6d4ded7f78416c
