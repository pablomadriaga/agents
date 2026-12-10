# A4 Cambios

[Áreas de investigación](../../../../investigacion-observatorios/areas.md)


**Pregunta.** ¿Qué observaciones permiten atribuir una anomalía y qué casos deben quedar con causa indeterminada?

- **Disciplinas y métodos.** Observabilidad, detección de cambios, captura de cambios en bases de datos y análisis de deriva. OpenLineage registra ejecuciones y cambios de metadatos. Debezium observa operaciones sobre bases compatibles. Evidently compara distribuciones. Esas señales cubren niveles diferentes de la investigación causal. [OpenLineage](https://openlineage.io/docs/spec/object-model/) · [Debezium](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) · [Evidently Data Drift](https://docs.evidentlyai.com/metrics/preset_data_drift)
- **Implementaciones y skills.** Usar ChangeDetection.io como candidato para cambios web y `data-quality-audit` de Nimrod para frescura, restricciones y reglas de negocio. Comparar captura original, salida del lector, transformaciones y definición de la métrica. [ChangeDetection.io](https://github.com/dgtlmoon/changedetection.io) · [Data Quality Audit](https://raw.githubusercontent.com/nimrodfisher/data-analytics-skills/main/01-data-quality-validation/data-quality-audit/SKILL.md)
- **Hipótesis.** Mantener ejes independientes para origen posible, señal observada, confianza, alcance y decisión. Clasificar origen como realidad, representación o publicación, instrumento, método, conocimiento o propósito. Instrumento abarca lector, herramienta, API o modelo. Método abarca transformaciones, reglas y métricas. Conocimiento abarca hipótesis y criterios para revisar hallazgos. Admitir causas concurrentes. Ejemplo de control con el mismo resultado visible: un 40 % menos de comercios podría venir de cierres, un registro incompleto, un parser, deduplicación, una definición de actividad o un clasificador. E03 · E06

---

[Mapa](../../../../MAPA.md) · doc.8f0007d982df7c
