# 6. Presupuesto por origen y recuperación

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Asigná por origen y, cuando el publicador comparta infraestructura o cupo, por grupo de orígenes. Definí peticiones por intervalo, concurrencia, bytes, tiempo de navegador, reintentos dentro del cupo y límites por recorrido. Elegí primero los controles de página, documento o lista que tengan mayor costo de detección tardía. Reservá capacidad para conciliación, auditoría de validadores y una muestra de rutas con baja prioridad. Calculá el intervalo máximo a partir del compromiso de frescura y la duración de los eventos cortos que querés detectar. Si la meta supera el cupo, reducís el alcance declarado o buscás un mecanismo de publicación compatible. Los trabajos de frescura web ofrecen modelos para evaluar cadencias bajo presupuesto y límites por anfitrión. [Cho y Garcia-Molina](https://cui.unige.ch/tcs/cours/algoweb/2006/articles/crawler.pdf) · [Kolobov y coautores](https://www.microsoft.com/en-us/research/publication/optimal-freshness-crawl-under-politeness-constraints/)

Persistí el próximo momento admisible y el estado de la cola. Si recibís `429`, o `503` con `Retry-After`, aplicá la espera indicada con alcance de origen o cupo comprometido. Sin espera válida, aplicá reintentos acotados con intervalo creciente y dispersión. Si suben latencia y errores, bajá el ritmo. Un limitador adaptativo, como AutoThrottle de Scrapy, complementa el límite configurado. Contabilizá también reintentos y dependencias de navegador. [RFC 6585, 429](https://datatracker.ietf.org/doc/html/rfc6585#section-4) · [RFC 9110, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#name-retry-after) · [Scrapy AutoThrottle](https://docs.scrapy.org/en/latest/topics/autothrottle.html)

**Checkpoint durable.** Confirmá una página o ventana después de preservar su captura, el resultado y las obligaciones de continuación. Si esos estados viven en componentes distintos, guardá primero un identificador durable del trabajo y hacé idempotente su aplicación. Al reiniciar podés reprocesar una captura ya preservada y retomar desde la frontera confirmada. El directorio de trabajo persistente de Scrapy ayuda a reanudar cola, deduplicación y estado del spider. La consistencia de las escrituras y el cursor de negocio se verifica en el destino. Ensayá la caída antes y después de guardar el resultado. [Pausa y reanudación de Scrapy](https://docs.scrapy.org/en/latest/topics/jobs.html) · [Monitoreo e incrementalidad](../../../../../investigacion-observatorios/monitoreo-incremental.md)

| Fallo observable | Decisión |
| --- | --- |
| Timeout, reset de conexión o cuerpo truncado | Registrá etapa, bytes y posible retorno. Reintentá dentro del presupuesto y conservá la publicación válida. |
| 429, 503 o latencia elevada sostenida | Enfriá el origen y registrá el cupo consumido y la próxima revisión. |
| Redirección fuera del alcance, denegación o restricción de acceso | Detené ese ramo. Revisá la declaración pública del productor antes de ampliar alcance. |
| Tipo esperado PDF y respuesta HTML, o plantilla de error servida con 200 | Clasificá la captura como inválida. Guardá evidencia permitida suficiente para diagnosticar y evitá actualizar el estado del dominio. |
| 304 sin versión local, o validador que discrepa con un GET completo | Recuperá el cuerpo con una petición admisible. Registrá la discrepancia y ajustá la política de validación de esa variante. |
| Página o cursor repetido, recorte de ventana, inventarios divergentes | Marcá recorrido parcial o cobertura indeterminada. Conciliá el tramo y medí la parte faltante. |
| Caída de claves, campos obligatorios nulos o OCR fuera de tolerancia | Poné la nueva extracción en revisión. Reproducí con las capturas previa y actual y el lector vigente. |

Registrá por etapa cantidades y denominadores. Incluí peticiones ejecutadas o diferidas, bytes, respuestas y validaciones por origen, recorridos completos de los planificados, entidades y claves por tramo, campos válidos y extraídos por lector, tiempo desde la última observación completa y retraso de vigencia. Para cada alerta guardá origen, tramo, ventana y vínculos a intentos o capturas. El conteo de páginas correctas describe transporte. Medí cobertura de entidades contra una referencia o declará desconocido ese denominador.

---

[Mapa](../../../../../MAPA.md) · doc.54e8f5f1f9b493
