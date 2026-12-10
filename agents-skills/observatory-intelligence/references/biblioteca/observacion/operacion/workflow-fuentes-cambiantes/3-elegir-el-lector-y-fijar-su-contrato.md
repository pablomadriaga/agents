# 3. Elegir el lector y fijar su contrato

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


| Contrato y perfil | Tecnología y método | Salida esperada |
|---|---|---|
| API estructurada, archivo repetitivo o fuente con índice | **dlt** para API, archivos y **CSV**. Cursor con desempate estable, inventario de IDs o snapshot de referencia según contrato. | Recibo de páginas o archivos, límites de extracción y estado de completitud. |
| Web estructurada o cambiante | **Scrapy** para HTTP y HTML, **Firecrawl** cuando se elija una lectura gestionada y **Browsertrix Crawler** para conservar capturas de una navegación que ejecuta **JavaScript**. | Representación original, localizadores y versión de lector. |
| Sistema propio o base con acceso autorizado al log | **Debezium** y **captura de cambios de datos (CDC)**. Fijá posición inicial, retención disponible y semántica de altas, cambios y borrados. | Operaciones con posición reproducible y estrategia de resincronización por pérdida de continuidad. |
| Documentos escaneados y extracción inestable | Lector documental adecuado. Prepará una muestra adjudicada para medir **Character Error Rate (CER)** y exactitud de campos críticos al cierre. | Texto o campos recuperados con localizador y cobertura, más el corpus para la comprobación final. |

Ante una ruptura, preservá versiones e insumos para el cierre o la revisión de Evolution. Para la **comparación cruzada de captura y lector**, ejecutá lectores sobre el mismo material conservado y compará capturas con el mismo lector. Poné en cuarentena extracciones incompatibles con su contrato y conservá por separado la última versión aceptada. [Composición por problema](../../../../knowledge-core/composicion.md) · [Conector PostgreSQL de Debezium](https://debezium.io/documentation/reference/stable/connectors/postgresql.html)

---

[Mapa](../../../../MAPA.md) · doc.f2c64d5dd3ab80
