# Elegir la entrada y mantenerla al día

[Componer un observatorio por problema](../../../../knowledge-core/composicion.md)


Si el universo combina muchas fuentes con distintas cadencias, caídas, cambios de acceso o flujos de alto caudal, empezá por el [workflow para fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md). Ahí están las combinaciones por etapa, los perfiles de recuperación y los rankings de tecnologías y metodologías.

| Problema observado | Primera opción y alternativa | Qué entrega y qué hay que comprobar |
|---|---|---|
| ¿Dónde se publica lo que necesito y con qué cobertura? | Catálogo oficial, feed, sitemap o API de registros para inventario. Crawl acotado con Scrapy cuando el sitio lo justifica. | Registro de fuente, productor, ámbito, claves, validez temporal, versiones y frecuencia observable. Contrastar rutas de descubrimiento con el universo esperado. |
| API con clave y cursor de cambios | Cliente HTTP para un contrato corto. dlt para conjuntos REST con paginación y persistencia de progreso. Debezium cuando tenés acceso autorizado al log de la base. | Capturas de páginas y recibo de lote; conservar límite superior, empates, IDs/revisiones, solapamiento y política de bajas. Forzar una interrupción y verificar recuperación. |
| HTML visible con enlaces dinámicos o transitorios | HTTP o Scrapy si los datos están en la respuesta. Playwright o Firecrawl para lo que requiere renderizado. Browsertrix cuando el objetivo incluye conservar una sesión reproducible. | Inventario y artefactos recibidos, hash, localizador y cobertura comparable. Verificar página que falta, selector que cambia y capturas sin éxito. Guardar la evidencia requerida antes de delegar el diff a un servicio. |
| Carpeta local con reemplazos, renombres y PDF | Evento del sistema como disparador, inventario periódico como conciliación. Docling para extracción de estructura y OCR cuando el documento lo requiere. | Captura estable, hash, ruta, revisión/ID de negocio si existe, páginas y lector versionado. Un renombre y un cambio de contenido son observaciones diferentes. Medir páginas vacías, celdas y orden de lectura sobre un corpus con verdad de referencia. |
| Mantener actualizado sin releer todo | Webhook o cursor cuando cubren lo necesario, validadores HTTP para representaciones compatibles, inventario completo al reconciliar. | Medir atraso, faltantes, fallos y costo. Una caída, una página vacía y una baja confirmada tienen acciones diferentes. Si no hay evidencia de cobertura, mantener el último resultado aceptado. |

Para la ficha de fuente y los recibos, usá [observación](../../../../knowledge-core/observacion.md). Si el origen entrega solo un listado incompleto, anotá si una ausencia se refiere a publicación, cobertura o fenómeno y qué prueba resolvería la diferencia. Los servicios de crawling, extracción y monitoreo requieren comprobar acceso, costo, datos que reciben y disponibilidad en el entorno del observatorio.

---

[Mapa](../../../../MAPA.md) · doc.3396c04678e4d8
