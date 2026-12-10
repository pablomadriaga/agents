# Captura, preservación y escala

[Observatory Intelligence](../../../../operacion/observatory-intelligence.md)


Perfilá cada fuente por autoridad y cobertura, permisos, estructura, mutabilidad, estabilidad de claves, aparición y permanencia de novedades, retención, latencia y costo. Registrá el universo esperado. Separá estados de disponibilidad, restricción de acceso, entrega incompleta, extracción incompatible y retirada confirmada.

| Contrato de fuente | Software y método inicial |
| --- | --- |
| Web HTML | **Scrapy** y HTTP condicional si el servidor ofrece validadores. Registrá la representación que corresponde al 304. Respetá HTTP 429 y Retry-After. **ChangeDetection.io** o **Firecrawl Change Tracking** pueden emitir señales para fuentes seleccionadas. |
| Contenido dinámico y documentos | **Browsertrix Crawler** para captura con navegador y JavaScript. **Firecrawl** como opción gestionada. Elegí un extractor documental por formato y prepará una muestra para medir CER y exactitud de campos críticos al cierre. |
| API o archivo estructurado | **dlt** para APIs y archivos como CSV. Usá cursor o índice cuando el contrato lo permita. Cerrá la paginación sobre un corte comparable, con clave de desempate. Solapá ventanas ante correcciones tardías y conciliá el inventario. |
| Base propia o autorizada | **Debezium** para CDC donde exista un log compatible. Conservá generación, posición, operaciones y retención. Volvé a reconciliar desde una instantánea si se pierde continuidad. |
| Archivo web e historia | **Heritrix**, **Browsertrix** o **ArchiveBox** según alcance y necesidad de navegador. Combiná archivo selectivo o por acontecimientos con **WARC**, **SHA-256**, procedencia y **Memento** donde exista acceso a versiones fechadas. Comprobá coherencia temporal de componentes al cierre. |
| Alto caudal | Particioná por origen, aplicá cuotas y controlá retraso y colas. **Kafka y Flink** son opciones de transporte y proceso con estado. Si la transferencia es inviable, filtrá, agregá o muestreá cerca del productor. Registrá cobertura, ventanas, datos tardíos, pérdidas y qué preguntas se podrán reproducir. |

Para hasta tres millones de fuentes, calculá carga por cadencia, costo y duración de lectura. Distribuí el trabajo por origen y reservá capacidad para fuentes efímeras o raras. Usá notificaciones donde existan y reconciliá con un inventario periódico. Si hay una caída o un cambio de autenticación, guardá el último corte aceptado, registrá el intervalo sin cobertura y reanudá desde un cursor válido o un inventario comparable. Limitá las estimaciones sobre apariciones efímeras al intervalo que pudo observarse.

Usá **PostgreSQL y SQL** para el registro central, **SQLite** para estado local de un lector, **DuckDB** para comparar cortes, **Parquet con Iceberg** para tablas históricas versionadas cuando la escala lo justifique. **DCAT 3, RDF, JSON y JSON Schema** ayudan a describir los contratos y catálogos. **W3C PROV y OpenLineage** vinculan capturas, pasos, ejecuciones y salidas. Elegí el mínimo conjunto que cumpla los contratos.

Identificá bytes con SHA-256, representaciones JSON comparables con RFC 8785 y hechos de dominio con claves y reglas propias. Conservá recibo por observación aunque los bytes sean idénticos. Registrá fuente, clave y revisión, tiempo del hecho y de publicación, fecha de captura y aceptación, hash, localizador, cobertura, lector y estado. Una baja requiere un evento explícito o una reconciliación completa y compatible. Aplicá los deltas con escritura idempotente y confirmá el checkpoint al persistir el lote. Si estado y destino son sistemas independientes, definí cómo reanudar sin duplicar efectos. Compará al cierre el delta aplicado con el recálculo completo del mismo corte. Reprocesá desde originales preservados por clave, intervalo o partición y conservá el resultado previamente publicado.

---

[Mapa](../../../../MAPA.md) · doc.fdaeced3f8f483
