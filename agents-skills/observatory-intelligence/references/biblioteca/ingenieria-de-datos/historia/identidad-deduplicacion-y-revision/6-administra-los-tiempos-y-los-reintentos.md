# 6. Administrá los tiempos y los reintentos

[Identidad, deduplicación y revisión en observatorios](../../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)


Guardá `valid_from` y `valid_to` para el tiempo que el dato o vínculo declara en su dominio. Guardá `recorded_from` y `recorded_to` para el período en que ese estado formó parte del conocimiento registrado. `published_at` y `captured_at` preservan otros eventos. Aplicá intervalos semicerrados `[inicio, fin)`, precisión y zona horaria explícitas, y un estado para fecha de vigencia desconocida. Cada corrección retroactiva cierra el tramo observado anterior y abre nuevos tramos con tiempo de registro actual. Conservá las membresías históricas y podés contestar qué era válido a una fecha según lo que se sabía en otra. Reservá exclusiones de solapamiento para proyecciones donde el contrato exige un único valor. Afirmaciones rivales y vigencias inciertas pueden coexistir. [Fowler, historia bitemporal](https://martinfowler.com/articles/bitemporal-history.html) · [IBM Db2, gestión temporal](https://public.dhe.ibm.com/software/dw/data/bestpractices/DB2BP_Temporal_Data_Management_0412.pdf) · [PostgreSQL, restricciones de rangos](https://www.postgresql.org/docs/18/rangetypes.html#RANGETYPES-CONSTRAINT)

| Operación | Clave e insumos | Invariante de persistencia |
| --- | --- | --- |
| Recibir evento de adquisición | Fuente y token de entrega o ID de evento estable, con huella de la solicitud | Una repetición devuelve el resultado registrado. Una captura nueva se registra aunque recupere el mismo objeto. Un ID reutilizado con otra intención genera conflicto auditable. |
| Guardar objeto | Algoritmo, digest y longitud del alcance declarado | El objeto publicado ya está íntegro. La captura referencia una clave válida. Una interrupción entre almacenamiento e índice deja un objeto recuperable por reconciliación o un estado pendiente. |
| Extraer o puntuar | IDs de insumo, perfil y versión del ejecutor, configuración o modelo | La misma operación verifica o devuelve el resultado duradero. Una versión nueva produce un derivado separado. Los candidatos conservan las vías de descubrimiento. |
| Aplicar decisión de identidad | ID idempotente de la orden, actor, miembros y versión esperada del estado | Validación de precondiciones, decisión y actualización de membresías en una transacción. Si cambia la versión, volvé a cargar el caso antes de decidir. |
| Materializar y publicar | Versión de reglas, frontera de insumos y versión de salida | Una salida referenciable contiene el manifiesto de entrada, conteos, estado y huella. La promoción apunta de forma atómica a una salida verificada. |

Limitá las condiciones de unicidad a claves que representen la intención. En PostgreSQL, una restricción única y `INSERT … ON CONFLICT` permiten altas o actualizaciones atómicas bajo concurrencia para esa fila. Una operación que toca varias filas requiere además su propia transacción y control de concurrencia. Confirmá el token idempotente y el estado de negocio juntos. Si el consumidor es externo, registrá la entrega en una tabla de salida dentro de la transacción y hacé idempotente a su consumidor. Definí el alcance y la retención de tokens considerando retrasos y reintentos. Para nuevas revisiones o retractaciones, aplicá la invalidación a la clausura real de dependencias. Validá periódicamente igualdad con un recálculo completo sobre el mismo estado de entradas. [PostgreSQL, INSERT](https://www.postgresql.org/docs/18/sql-insert.html) · [Amazon Builders’ Library, reintentos](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)

Los snapshots de Iceberg ayudan a reproducir el contenido físico de tablas grandes y a publicar cambios mediante una actualización atómica de sus metadatos. Conservá igualmente en los datos los dos ejes temporales, los vínculos de procedencia y las decisiones. Fijá retención de snapshots y referencias según las obligaciones de reconstrucción del observatorio. La expiración puede permitir la eliminación de archivos requeridos por snapshots anteriores. [Especificación de Iceberg](https://iceberg.apache.org/spec/) · [Iceberg, mantenimiento](https://iceberg.apache.org/docs/latest/maintenance/)

---

[Mapa](../../../../MAPA.md) · doc.7acb4c33a7807b
