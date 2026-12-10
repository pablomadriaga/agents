# Incrementalidad y monitoreo

## Amazon S3 Event Notifications

Disparo de lecturas por eventos de objetos con control de entregas duplicadas o desordenadas.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [fuente externa](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html)

## Change Data Capture (CDC)

Propagación de inserciones, actualizaciones y bajas leídas de un registro de cambios.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md) · [fuente externa](https://debezium.io/documentation/reference/stable/)

## ChangeDetection.io

Vigilancia de páginas y datos seleccionados con historial de cambios y notificaciones.

[reutilizacion-y-prueba-comparativa · línea 8](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/reutilizacion-y-prueba-comparativa.md) · [busquedas-2026-12-05 · línea 11](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [a3-fuentes · línea 9](../../../biblioteca/observacion/seleccion/areas/a3-fuentes.md) · [a4-cambios · línea 9](../../../biblioteca/observacion/seleccion/areas/a4-cambios.md) · [a5-evidencia · línea 9](../../../biblioteca/observacion/seleccion/areas/a5-evidencia.md) · [fuente externa](https://github.com/dgtlmoon/changedetection.io)

## Comparación binaria por huella

Detección de cambios en bytes conservados bajo un mismo alcance.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## Comparación cruzada de captura y lector

Atribución de cambios ejecutando lectores distintos sobre los mismos bytes y el mismo lector sobre capturas distintas.

[metodologias-adquisicion-fuentes-adversas.md · relación declarada](../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [evolucion.md · relación declarada](../../../knowledge-core/evolucion.md)

## Comparación estructural por contrato

Detección de cambios de esquema, tipos, claves y cardinalidad mediante reglas versionadas.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [gap-y-reutilizacion.md · relación declarada](../../../investigacion-observatorios/gap-y-reutilizacion.md)

## Comparación semántica por entidad

Alineamiento de versiones por identidad y contraste de unidades, vigencia, definición y valores.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [identidad-deduplicacion-y-revision.md · relación declarada](../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md)

## Conciliación de inventarios por clave

Comparación de población, filtros, membresías y huellas en cortes completos reproducibles.

[scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [observacion.md · relación declarada](../../../knowledge-core/observacion.md) · [composicion.md · relación declarada](../../../knowledge-core/composicion.md)

## Control de validez de HTTP mediante lecturas completas

Muestreo de GET completos para contrastar validadores y representaciones seleccionadas.

[scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Cruce de relojes de publicación, captura y aplicación

Seguimiento independiente de cuándo se publicó, se observó y se incorporó un cambio.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [fuentes-adversas-europa.md · relación declarada](../../../investigacion-observatorios/fuentes-adversas-europa.md)

## DBSP

Modelo algebraico de computación sobre flujos que deriva mantenimiento incremental de consultas.

[computo-incremental-particiones-e-impacto · línea 11](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md) · [busquedas-2026-12-05 · línea 24](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [fuente externa](https://arxiv.org/abs/2203.16684)

## dbt Snapshots

Historización de filas mutables observadas en sucesivos lotes.

[carga-incremental-y-sincronizacion · línea 12](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/carga-incremental-y-sincronizacion.md) · [a5-evidencia · línea 9](../../../biblioteca/observacion/seleccion/areas/a5-evidencia.md) · [fuente externa](https://docs.getdbt.com/docs/build/snapshots)

## Detección de bajas por reconciliación

Confirmación de una desaparición mediante declaración explícita o cortes comparables de alcance válido.

[scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [observacion.md · relación declarada](../../../knowledge-core/observacion.md)

## Detección de desborde de observador de archivos

Activación de un nuevo inventario cuando se pierden eventos en una cola de notificaciones.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Evidently

Medición de deriva de variables y métricas entre cortes de datos comparables.

[senales-y-atribucion · línea 11](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/senales-y-atribucion.md) · [a4-cambios · línea 8](../../../biblioteca/observacion/seleccion/areas/a4-cambios.md) · [fuente externa](https://docs.evidentlyai.com/metrics/preset_data_drift)

## Feldera

Motor de cómputo incremental sobre cambios de datos y vistas derivadas.

[busquedas-2026-12-05 · línea 24](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [referencias-recientes-con-decisiones-asociadas · línea 12](../../../biblioteca/evolucion/revision/gap-y-reutilizacion/referencias-recientes-con-decisiones-asociadas.md) · [fuente externa](https://github.com/feldera/feldera)

## FileSystemWatcher

Eventos del sistema de archivos mediante la API de .NET.

[como-elegir-un-lector-y-una-senal · línea 10](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/como-elegir-un-lector-y-una-senal.md) · [fuente externa](https://learn.microsoft.com/dotnet/api/System.IO.FileSystemWatcher)

## Firecrawl Change Tracking

Comparación de capturas sucesivas de contenido y extracción por campo.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [fuente externa](https://docs.firecrawl.dev/features/change-tracking)

## Firecrawl Monitor

Observación programada de objetivos web con avisos de cambio según configuración.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [fuente externa](https://docs.firecrawl.dev/features/monitoring)

## Git diff

Comparación de revisiones versionadas para ubicar cambios en archivos de una fuente.

[como-elegir-un-lector-y-una-senal · línea 11](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/como-elegir-un-lector-y-una-senal.md) · [fuente externa](https://git-scm.com/docs/git-diff)

## Incremental View Maintenance (IVM)

Actualización de relaciones derivadas al aplicar deltas sobre cambios de las entradas.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [gap-y-reutilizacion.md · relación declarada](../../../investigacion-observatorios/gap-y-reutilizacion.md) · [busquedas-2026-12-05.md · relación declarada](../../../investigacion-observatorios/busquedas-2026-12-05.md)

## inotify

Eventos del sistema de archivos Linux con señales de pérdida de cola y límites de cobertura remota.

[como-elegir-un-lector-y-una-senal · línea 10](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/como-elegir-un-lector-y-una-senal.md) · [busquedas-2026-12-05 · línea 12](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [fuente externa](https://man7.org/linux/man-pages/man7/inotify.7.html)

## Invariante de equivalencia de deltas

Verificación del estado incremental contrastándolo con un cálculo completo desde las mismas entradas.

[observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md)

## Materialize

Mantenimiento incremental de vistas y consultas SQL sobre fuentes que cambian.

[computo-incremental-particiones-e-impacto · línea 8](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md) · [computo-incremental-particiones-e-impacto · línea 11](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md) · [fuente externa](https://materialize.com/docs/sql/create-materialized-view/)

## Modelos incrementales de dbt

Materialización limitada a las filas o particiones que requieren actualización.

[computo-incremental-particiones-e-impacto · línea 10](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md) · [fuente externa](https://docs.getdbt.com/docs/build/incremental-models)

## Polling periódico

Revisitas programadas con intervalo fijo y medición de demora y cambios detectados.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [metodologias-adquisicion-fuentes-adversas.md · relación declarada](../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md)

## PostgreSQL Write-Ahead Logging (WAL)

Registro persistente que sirve a la recuperación y al consumo lógico de cambios.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [fuente externa](https://www.postgresql.org/docs/current/logicaldecoding.html)

## Programación adaptativa de revisitas

Ajuste de frecuencia por cambio esperado, relevancia, duración de observación y presupuesto del origen.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [scraping-fuentes-cambiantes.md · relación declarada](../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [metodologias-adquisicion-fuentes-adversas.md · relación declarada](../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md) · [fuente externa](https://www.microsoft.com/en-us/research/publication/optimal-freshness-crawl-under-politeness-constraints/)

## Prueba de conciliación por ventana

Cotejo de claves, huellas y alcance en ventanas con llegadas tardías, correcciones y bajas.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · experimentos.md · relación declarada · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Recálculo completo de referencia

Generación del estado esperado completo para contrastar cargas o resultados incrementales.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Refresh de vistas materializadas en PostgreSQL

Reconstrucción de una vista materializada a partir de su consulta definida.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [fuente externa](https://www.postgresql.org/docs/current/sql-refreshmaterializedview.html)

## Reinicio por expiración de cursor

Reconstrucción mediante un snapshot compatible cuando termina el historial disponible de una generación.

[consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Reprocesamiento por partición

Reejecución de las particiones afectadas usando reglas declaradas de dependencias y fusiones.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [impacto.md · relación declarada](../../../knowledge-core/impacto.md) · [alternativas.md · relación declarada](../../../investigacion-observatorios/alternativas.md)

## rsync

Transferencia incremental por bloques para archivos con base compartida.

[carga-incremental-y-sincronizacion · línea 12](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/carga-incremental-y-sincronizacion.md) · [fuente externa](https://rsync.samba.org/tech_report/)

## Señales de frescura y retraso de ingestión

Medición de demora desde publicación, captura o aplicación y edad del último corte completo.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Snapshot incremental por bloques

Captura progresiva de una tabla junto a los eventos de CDC que corresponden al intervalo.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [fuente externa](https://debezium.io/documentation/reference/stable/connectors/postgresql.html)

## Snapshot inicial con continuación incremental

Carga de una vista inicial y continuidad del consumo desde una posición del origen.

[monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## systemd.path

Activación de unidades systemd cuando cambia el estado de una ruta.

[como-elegir-un-lector-y-una-senal · línea 10](../../../biblioteca/ingenieria-de-datos/historia/monitoreo-incremental/como-elegir-un-lector-y-una-senal.md) · [fuente externa](https://www.freedesktop.org/software/systemd/man/latest/systemd.path.html)

## Tombstones

Representación explícita de bajas para aplicar eliminaciones y controlar consolidación de estado.

[consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [registro-de-las-30-consultas-web · línea 17](../../../biblioteca/observacion/adquisicion/acceso/scraping-fuentes-cambiantes/registro-de-las-30-consultas-web.md) · [observacion-identificabilidad.md · relación declarada](../../../knowledge-core/reference/observacion-identificabilidad.md)

## Transactional Outbox

Registro transaccional de cambios y eventos para su publicación posterior.

[busquedas-2026-12-05.md · relación declarada](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [fuente externa](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html)

## Ventana de solapamiento incremental

Relectura controlada de períodos recientes para captar correcciones y eventos tardíos.

[consumo-masivo-apis.md · relación declarada](../../../investigacion-observatorios/consumo-masivo-apis.md) · [monitoreo-incremental.md · relación declarada](../../../investigacion-observatorios/monitoreo-incremental.md) · [fuente externa](https://dlthub.com/docs/general-usage/incremental/lag)

## Watchdog

Notificación de cambios de archivos mediante observadores para distintos sistemas operativos.

[busquedas-2026-12-05 · línea 12](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [fuente externa](https://github.com/gorakhargosh/watchdog)

## Watchexec

Ejecución de comandos al detectar cambios en rutas observadas.

[referencias-recientes-con-decisiones-asociadas · línea 10](../../../biblioteca/evolucion/revision/gap-y-reutilizacion/referencias-recientes-con-decisiones-asociadas.md) · [fuente externa](https://github.com/watchexec/watchexec)

## watchfiles

Observación de cambios en rutas del sistema de archivos para activar lecturas.

[busquedas-2026-12-05 · línea 12](../../../investigacion-observatorios/busquedas-2026-12-05.md) · [fuente externa](https://watchfiles.helpmanual.io/)

---

[Mapa](../../../MAPA.md) · doc.4246c899025bc7
