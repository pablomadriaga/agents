# Observación y adquisición

[Mapa de la biblioteca](../MAPA.md) · [Cambios e impacto](impacto.md) · [Laboratorio](laboratorio.md)

**Entradas.** Objetivo, fuentes o ámbito autorizado, urgencia, presupuesto de consultas y pérdida tolerable, y evidencia previa si existe. **Salidas.** Perfil versionado, lector, política de monitoreo y conciliación, y recibo de observación.

1. **Inventariar.** Al descubrir fuentes, registrar quién publica, qué representa cada registro, cómo se delimita la cobertura y cómo se accede. Cuando exista una fuente independiente, utilizarla para contrastar alcance y correcciones. Identificar registros y documentos por claves de origen cuando se puedan verificar. Guardar versiones del contrato de lectura.
2. **Perfilar cada fuente en ejes independientes.** Registrar estructura y formato, identidad y estabilidad de claves, volumen, frecuencia y regularidad, mutabilidad histórica, eliminaciones y duración del contenido, acceso a versiones, paginación, validadores, permisos y costo. Una fuente volátil puede admitir un lector determinista. Medir cobertura por campos, registros y períodos.
3. **Elegir la señal más barata que sostenga la cobertura.** La tabla orienta la decisión. Registrar cuándo corresponde una lectura completa para reconciliar. Diferenciar descubrimiento de fuentes nuevas, operación sobre las conocidas y segundo canal para confirmación.
4. **Guardar y verificar.** Adquirir la representación necesaria, preservarla según política junto con su hash, fecha, origen y alcance, y comparar con el último estado aceptado. En local, esperar una escritura estable o el marcador de publicación acordado. En listas paginadas, comprobar paginación completa antes de reconciliar faltantes. Pasar a [decisión e impacto](impacto.md) con evidencia y estado explícitos.
5. **Ajustar la cadencia.** Empezar con un intervalo inicial, límite mínimo de espera y tope de atraso por fuente. Usar señales de publicación, eventos y rendimiento observado para ajustar. Reducir lecturas de fuentes estables solo mientras la latencia y pérdida sigan dentro del objetivo. Limitar ráfagas y registrar costo, cambios útiles, retraso y fallos. Reconciliar inventario después de un error o un hueco y periódicamente según el contrato.

| Perfil observado | Señal y lector candidatos | Comprobación antes de actualizar |
|---|---|---|
| Archivos o carpetas locales | Eventos para despertar, inventario periódico, tamaño/fecha como antecedente y hash para confirmar cambios. Leer por formato. | El observador de archivos puede desbordar su cola. Verificar archivos completos, reemplazos y renombres mediante inventario. [FileSystemWatcher](https://learn.microsoft.com/dotnet/api/System.IO.FileSystemWatcher) |
| API con cursor o feed de eventos | Lectura incremental por clave y cursor, webhook o feed de descubrimiento. | Conservar cursor después de confirmar escritura. Cubrir empates, llegadas tardías, duplicados, eliminaciones y huecos según el contrato. [dlt](https://dlthub.com/docs/general-usage/incremental/cursor) · [Debezium](https://debezium.io/documentation/reference/stable/connectors/postgresql.html) |
| HTTP con validadores | `If-None-Match` o `If-Modified-Since` para la misma representación aceptada. | Un `304` se refiere a esa representación. Auditar revalidaciones cuando se sospeche un validador incorrecto. [HTTP, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#name-conditional-requests) |
| Web o documento mutable con URL estable | Inventario de URLs, descarga HTTP o captura adaptada a contenido dinámico y hash. Extraer campos o texto con lector específico. | Capturar cambios, ejemplares que desaparecen y fallos de acceso por separado. Buscar discrepancias entre alcance esperado y contenido visible. [Firecrawl Skills](https://github.com/firecrawl/skills) · [ChangeDetection.io y ArchiveBox](https://docs.archivebox.io/latest/Change-Detection.html) |
| Mirror que expone bloques o protocolo diferencial | Sincronización de bytes donde el origen y sus permisos la permiten. | Validar versión completa reconstruida y su hash. Evaluar cambio semántico después de reconstruir. [Algoritmo rsync](https://rsync.samba.org/tech_report/) |

**Recibo mínimo.** `source_id`, contrato y versión del lector, localizador, hora de observación, fecha del dato si consta, cobertura, estado (`sin_cambio`, `captura`, `incompleta`, `no_disponible`), hash y referencia a la evidencia, y último estado aceptado. Registrar desaparición solo con evidencia de ámbito y cobertura comparables. HTTP `404`, una consulta incompleta o un archivo ausente pueden requerir más de una observación y canales de contraste.

Para profundizar en eventos, detección diferencial, CDC o cadencia, consultá [Monitoreo e incrementalidad](../investigacion-observatorios/monitoreo-incremental.md).

---

[Mapa](../MAPA.md) · doc.a56af50d75f856
