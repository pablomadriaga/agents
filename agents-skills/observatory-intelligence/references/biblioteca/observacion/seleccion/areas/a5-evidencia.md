# A5 Evidencia

[Áreas de investigación](../../../../investigacion-observatorios/areas.md)


**Pregunta.** ¿Qué se necesita para reconstruir un hallazgo histórico, qué se puede reprocesar sin acceder a la fuente y qué material se puede retener?

- **Disciplinas y métodos.** Preservación digital, procedencia, reproducibilidad y modelado temporal. WARC estructura registros de archivo web. BagIt describe paquetes con manifiestos y comprobaciones de integridad. PROV distingue entidades, actividades y agentes. Para correcciones retroactivas, investigar el tiempo de validez en el dominio y el momento en que el observatorio incorporó el dato. [IIPC WARC](https://iipc.github.io/warc-specifications/) · [RFC 8493 BagIt](https://www.rfc-editor.org/rfc/rfc8493) · [W3C PROV](https://www.w3.org/TR/prov-overview/) · [SQL temporal](https://wiki.postgresql.org/wiki/SQL2011Temporal)
- **Implementaciones y skills.** ArchiveBox y ChangeDetection.io documentan una integración entre el aviso de cambio y la captura. Los snapshots de dbt sirven para historizar registros mutables. Dagster documenta reprocesamiento por particiones y publica skills para su ecosistema. Confirmar conservación de evidencia y resultados con las herramientas que finalmente se prueben. [ArchiveBox](https://docs.archivebox.io/latest/Change-Detection.html) · [dbt Snapshots](https://docs.getdbt.com/docs/build/snapshots) · [Dagster Backfills](https://dagster.io/docs/guides/build/partitions-and-backfills/backfilling-data) · [Dagster Agent Skills](https://github.com/dagster-io/skills)
- **Hipótesis.** Una captura verificable, un manifiesto de entradas y versiones, y una salida versionada permiten repetir el análisis dentro de una cobertura declarada. El hash identifica bytes e integridad del artefacto conservado. La evaluación debe controlar cobertura de la captura, disponibilidad del entorno, caducidad, permisos y equivalencia semántica cuando haga falta. E04 · E05

---

[Mapa](../../../../MAPA.md) · doc.c3ee240e96743c
