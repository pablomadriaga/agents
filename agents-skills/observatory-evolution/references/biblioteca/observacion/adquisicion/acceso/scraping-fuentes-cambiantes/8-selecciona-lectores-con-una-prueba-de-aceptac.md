# 8. Seleccioná lectores con una prueba de aceptación

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Armá un corpus de referencia con fechas y plantillas distintas, una ausencia confirmada, una corrección tardía, una respuesta de error con 200, un PDF mixto y una página que adquiere sus datos después del HTML inicial. Incluí un listado que cambia durante el recorrido y un corte que agota presupuesto. Anotá a mano las claves, campos críticos, unidades y localizadores esperados. Para medir cobertura real del listado, conseguí un corte de control de alcance conocido o limitá la afirmación al universo efectivamente contrastado.

1. Compará la lectura más simple compatible con la fuente y el lector candidato sobre el mismo corpus, con las mismas reglas de dominio. Medí claves recuperadas sobre claves de referencia, campos correctos sobre campos anotados, falsas altas y bajas, errores visibles, tiempo, bytes y peticiones por origen.
2. Repetí con el recorrido interrumpido después de captura y antes de checkpoint y con la paginación alterada. Exigí idempotencia, motivos de parada observables, consistencia con el corte de control y preservación de la última publicación validada.
3. Definí umbrales por criticidad antes de comparar. Cualquier valor crítico sin evidencia o baja crítica falsa bloquea la promoción. Elegí entre candidatos que pasen según cobertura de cambios relevantes, costo por observación y tiempo de recuperación. Versioná el contrato y registrá qué tipos de fuente, períodos y variantes se probaron. Vinculá los huecos restantes a la próxima observación. Experimentos del proyecto · [Monitoreo e incrementalidad](../../../../../investigacion-observatorios/monitoreo-incremental.md)

---

[Mapa](../../../../../MAPA.md) · doc.8bafc1ecc211e2
