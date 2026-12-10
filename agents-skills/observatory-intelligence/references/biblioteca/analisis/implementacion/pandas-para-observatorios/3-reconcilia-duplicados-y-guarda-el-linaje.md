# 3. Reconciliá duplicados y guardá el linaje

[pandas para observatorios](../../../../investigacion-observatorios/pandas-para-observatorios.md)


| Situación | Acción | Evidencia mínima |
|---|---|---|
| La misma captura reaparece | Reutilizá el contenido identificado por hash al reprocesar. Si hubo una nueva observación de la fuente, vinculá su recibo a los mismos bytes. | Captura, hash, intento y versión del lector. |
| Dos registros tienen igual clave, revisión y contenido canónico | Marcá las ocurrencias y consolidá la fila derivada. Conservá la procedencia de cada ocurrencia porque puede corresponder a controles distintos. | Clave de negocio, revisión, hash canónico, IDs de captura y localizadores. |
| La misma clave y revisión tienen contenido diferente | Mandá el grupo a revisión. Elegí un ganador automáticamente solo cuando exista una precedencia documentada y un desempate determinista. | Valores en disputa, fuente de la precedencia, regla aplicada y revisión del resultado. |
| Llegó una revisión posterior o fuera de orden | Preservá el historial. Calculá la versión efectiva usando la vigencia y la política declaradas. Recalculá períodos afectados si cambia una fecha o alguna clave de partición. | Versiones anterior y nueva, tiempo efectivo y de observación, regla y alcance del reproceso. |

`DataFrame.duplicated` detecta repeticiones con las columnas que elijas. Una etiqueta de índice duplicada es otra condición y se comprueba aparte. Aplicá la política de duplicados de forma global mediante una etapa con estado por clave o una reconciliación posterior. Una misma clave puede aparecer en dos trozos, archivos o fechas de publicación. Hacé reproducible el vínculo desde una fila publicada hasta la captura y el localizador que la originaron. [Filas duplicadas en pandas](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html), [etiquetas duplicadas](https://pandas.pydata.org/docs/user_guide/duplicates.html), [versiones y evidencia](../../../observacion/seleccion/areas/a5-evidencia.md).

---

[Mapa](../../../../MAPA.md) · doc.35e8d30f837514
