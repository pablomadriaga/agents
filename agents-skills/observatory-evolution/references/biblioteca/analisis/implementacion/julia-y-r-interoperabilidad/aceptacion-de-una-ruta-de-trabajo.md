# Aceptación de una ruta de trabajo

[Julia y R en un mismo observatorio](../../../../investigacion-observatorios/julia-y-r-interoperabilidad.md)


1. **Fijá la comparación.** Escribí la pregunta, el método candidato y el motivo para incorporar el segundo runtime. Congelá un recorte real con autorización de uso, su hash y su esquema. Elegí una referencia de un solo lenguaje o una solución de control pequeña con resultado independiente. Acordá antes de medir el máximo de tiempo y memoria, las tolerancias estadísticas y numéricas, y las condiciones de recuperación.
2. **Probá ambas direcciones.** Ejecutá R → Julia → R y Julia → R → Julia con datos preparados por separado. Hacé el cruce real con cada formato o puente que vayas a adoptar. Compará exactamente esquema acordado, claves, faltantes, cantidades enteras, fechas civiles y zonas preservadas. Aplicá tolerancias absolutas y relativas preestablecidas a magnitudes continuas. Probá orden de filas distinto, lote vacío, una columna que cambia de tipo y pérdida del CRS. Cuando sea posible, inspeccioná el esquema con un lector independiente. [Pruebas entre lenguajes de Apache Arrow](https://arrow.apache.org/docs/format/Integration.html).
3. **Medí el flujo completo.** Repetí con carga habitual y un lote grande representativo. Registrá arranque, compilación inicial, transferencia, cómputo, escritura, pico de memoria y tiempo total. Medí en frío y con sesión caliente, con entrada y hardware iguales. Informá mediana y dispersión con pocas corridas. Estimá percentiles de cola únicamente con repeticiones suficientes. Para un puente, sumá reinicios, bloqueos, timeouts y cantidad de cruces.
4. **Forzá fallos y repetí.** Interrumpí entre escritura y publicación, usá un artefacto incompleto, ejecutá dos lotes competidores y repetí un lote idempotente. Verificá que el último producto aceptado pueda reconstruirse desde sus hashes y que una actualización de librería preserve los resultados aceptados o genere un cambio explicado por ID.
5. **Tomá la decisión.** Exigí paridad del contrato, validez del método y recuperación antes de comparar costos. Aceptá el puente directo cuando el lote o la interacción incumplen un presupuesto medido con la ruta de archivos y el puente satisface los mismos criterios de paridad y recuperación. Si ambos flujos cumplen con diferencias menores que el costo operativo acordado, elegí el de procesos separados para el ciclo recurrente. Registrá configuración probada, resultados y fecha de próxima revisión.

---

[Mapa](../../../../MAPA.md) · doc.225d5509d39340
