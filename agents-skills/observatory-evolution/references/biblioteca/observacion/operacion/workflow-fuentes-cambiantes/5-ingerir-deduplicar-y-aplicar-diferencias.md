# 5. Ingerir, deduplicar y aplicar diferencias

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


Combiná **SHA-256** para igualdad de bytes y **RFC 8785 (JSON Canonicalization Scheme)** para huellas de JSON compatibles con ese esquema. Compará identidad y significado con claves de fuente, revisión y reglas de dominio. Usá **SQL y PostgreSQL** para el estado central, **SQLite** cuando un lector necesite estado local y **DuckDB** para verificar inventarios y cortes analíticos.

Aplicá **checkpoint duradero**, **escritura idempotente** y **acoplamiento transaccional de estado y progreso**. Confirmá el cursor después de confirmar sus datos y manifiesto. Si intervienen sistemas independientes, exigí reanudación con escrituras idempotentes y verificación del tramo comprometido. Con **ventana incremental solapada** y **conciliación por inventario**, clasificá altas, revisiones, duplicados, conflictos, bajas confirmadas y ausencias pendientes. Aplicá los deltas a la vista vigente y retené los inventarios de control que permitan comprobar membresía. Para confirmar una baja, exigí una operación explícita o una comparación de inventarios completos y compatibles. [Continuidad, tiempo y recálculo](../../../../knowledge-core/reference/observacion-identificabilidad.md#continuidad-tiempo-y-recálculo) · [Canonicalización JSON](https://www.rfc-editor.org/rfc/rfc8785.html)

---

[Mapa](../../../../MAPA.md) · doc.df2e4e465dbe44
