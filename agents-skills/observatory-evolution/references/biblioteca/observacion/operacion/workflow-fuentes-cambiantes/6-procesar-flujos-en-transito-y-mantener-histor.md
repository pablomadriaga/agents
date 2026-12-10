# 6. Procesar flujos en tránsito y mantener historia

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


Usá **Apache Parquet con Apache Iceberg** para series de datos y snapshots analíticos versionados. Usá **DBSP** como referencia para comprobar mantenimiento incremental de vistas con correcciones y retractaciones. Para flujos que requieren transporte desacoplado y procesamiento con estado, el stack complementario incluye **Apache Kafka y Apache Flink**. El almacenamiento de objetos sostiene evidencia y tablas fuera del estado del procesador.

Filtrá, agregá o muestreá cerca del origen cuando el volumen exceda el presupuesto de transferencia. Versioná función, esquema, ventana, regla de eventos tardíos, cobertura de entrada, pérdidas y datos retenidos. Conservá tiempo de evento, cursor de consumo y correspondencia con la escritura. Compará el resultado incremental con un recálculo sobre la evidencia retenida. Entregá el contrato de reducción y las preguntas futuras que siguen siendo reconstruibles. [Especificación Iceberg](https://iceberg.apache.org/spec/) · [Procesamiento con estado en Flink](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/stateful-stream-processing/) · [Consumo masivo por APIs](../../../../investigacion-observatorios/consumo-masivo-apis.md)

---

[Mapa](../../../../MAPA.md) · doc.51ffcc42cfe26a
