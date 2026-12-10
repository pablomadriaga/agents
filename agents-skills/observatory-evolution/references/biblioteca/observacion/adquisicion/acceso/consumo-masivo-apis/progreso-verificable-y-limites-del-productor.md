# Progreso verificable y límites del productor

[Consumo masivo de información por APIs](../../../../../investigacion-observatorios/consumo-masivo-apis.md)


- **Identificá la representación.** Usá una clave que incluya proveedor, versión de API, ámbito, consulta, representación y contexto de acceso pertinente. Conservá encabezados relevantes y huella de contenido. Un `304` revalida una representación específica en una consulta condicional. Un `429` puede indicar cuándo volver a consultar mediante `Retry-After`. Aplicá el límite al trabajo de ese origen y distribuí la espera de reintentos sin saltarte la cuota. [Semántica HTTP](https://www.rfc-editor.org/rfc/rfc9110.html) · [Código 429](https://www.rfc-editor.org/rfc/rfc6585.html#section-4)
- **Persistí antes de avanzar.** Guardá resultado crudo, registro de la página o evento, identidades normalizadas y checkpoint de forma congruente. Ante una caída entre escritura y avance, la repetición debe encontrar las mismas identidades, hashes y efectos. Los IDs de transporte sirven para deduplicar entregas. Los IDs del dominio y su revisión sirven para reconstruir hechos. No persistas credenciales ni URLs firmadas en salidas destinadas a terceros.
- **Medí el hueco real.** Una serie puede tener páginas entregadas, pero cobertura parcial por filtros, retención o revisiones tardías. Separá observado, elegible, incompleto y no disponible. Confirmá bajas con señales explícitas autorizadas o reconciliación sobre el mismo universo y corte. [Monitoreo e incrementalidad](../../../../../investigacion-observatorios/monitoreo-incremental.md)
- **Dimensioná por origen y modo.** Estimá bytes, páginas, frecuencia de actualización, cardinalidad, tiempo de descarga y costo. Distribuí por fuentes, rangos de tiempo o colecciones cuando los rangos se puedan reconstruir sin solapamiento accidental. Compará solicitudes y lag por registro útil para elegir cuándo pasar de paginación a lote o de polling a flujo.
- **Publicá un corte identificable.** Conservá la lista de segmentos válidos, faltantes, última revisión incorporada, hashes y dependencias de los productos. Al aplicar una corrección tardía, recalculá las salidas afectadas y mantené reproducible el corte anterior. [Cómputo incremental e impacto](../../../../ingenieria-de-datos/historia/monitoreo-incremental/computo-incremental-particiones-e-impacto.md)

---

[Mapa](../../../../../MAPA.md) · doc.280f686ce3f725
