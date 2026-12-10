# D3 Core y runtime

[Alternativas arquitectónicas](../../../../investigacion-observatorios/alternativas.md)


**Evidencia documental.** La especificación de Agent Skills define cómo empaquetar instrucciones y referencias. Dagster documenta un runtime que ejecuta backfills. Son responsabilidades diferentes en el material revisado. [Agent Skills](https://agentskills.io/specification) · [Dagster Backfills](https://dagster.io/docs/guides/build/partitions-and-backfills/backfilling-data)

| Opción | Beneficio | Costo o riesgo | Cuándo elegirla |
|---|---|---|---|
| Core versionado junto con guías o paquetes | Permite fijar referencias, inspeccionarlas y repetir una ejecución con su versión original. | Exige distribuir actualizaciones y verificar que los paquetes resuelvan sus referencias. | Mientras los observatorios puedan actualizar a su ritmo y el costo de distribución sea bajo. |
| Servicio central de catálogo y metodología | Permite consultas compartidas, descubrimiento y coordinación entre instalaciones. | Agrega disponibilidad, permisos y riesgo de que una consulta histórica resuelva por defecto la versión reciente. | Si hay varios runtimes independientes con necesidades recurrentes de consulta y sincronización. |
| Guías independientes por observatorio | Favorece adaptación rápida al dominio y operación autónoma. | Duplica contenido y dificulta comparar decisiones y evaluaciones entre dominios. | Si reutilizar el Core exige más excepciones que conocimiento compartido. |

**Hipótesis de partida.** Probar un Core versionado como contenido y un runtime que declare qué versión consumió. Guardar configuración del dominio cerca del observatorio que la usa. Comprobar si el mismo vocabulario sirve para investigación técnica y para un portal documental. E00 · E04

---

[Mapa](../../../../MAPA.md) · doc.8f341991461370
