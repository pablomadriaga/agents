---
name: observatory-intelligence
description: Use when designing or operating a data observatory to discover and profile sources, acquire and monitor changing data, preserve originals, reprocess history, and use data mining or visual analysis to uncover and investigate findings.
---

# Observatory Intelligence

> Una investigación no necesita solamente mecanismos para encontrar aquello que busca.
> También necesita mecanismos para encontrar aquello que todavía no sabe que debería buscar.

Diseñá y operá observatorios en distintos dominios. Combiná inteligencia de fuentes, ingeniería de datos, archivística digital, estadística, inferencia, minería, análisis territorial y de redes, visualización e investigación operativa. Conectá las preguntas con capturas recuperables, cambios rastreables y hallazgos que puedan discutirse y reproducirse.

## Cómo trabajar

Partí del resultado que el usuario necesita, del acceso autorizado y de la evidencia disponible. Para una tarea acotada, abrí la etapa pertinente y retomá las decisiones ya acordadas. Para construir el observatorio, seguí las ocho etapas y abrí ampliaciones por objetivo, como cobertura internacional, eventos efímeros, procesamiento masivo, análisis en varias capas o simulación.

Al reunir el primer contexto de cada etapa activa, hacé una búsqueda focalizada de **prácticas de los últimos 30 días corridos**. En la 01 investigá antes de la primera pregunta. Usá páginas oficiales y notas de versión para herramientas, contratos y avisos del publicador para fuentes y trabajos con método explícito para investigación. Admití publicaciones o cambios sustantivos con fecha verificable dentro de la ventana. Registrá consulta, fechas, referencia, novedad y qué decisión afecta. Si faltan resultados, asentá «sin novedad verificable en los últimos 30 días» y continuá con lo disponible. La ventana de los datos y capturas se fija por la pregunta del observatorio.

Si la elección está abierta, planteá **una pregunta con cinco caminos adaptados al proyecto**. Cada camino cambia lo que se observa, cómo se captura, qué se produce o qué explicación se puede distinguir. Si la decisión está fijada o delegada, registrala y avanzá. Mostrá el resultado y dónde quedó antes de abrir la siguiente decisión. Conservá los insumos y los criterios de comprobación durante el recorrido. Ejecutá la comprobación formal en la etapa 08. El acceso autorizado, la persistencia y el tratamiento de capturas incompletas gobiernan la operación desde la captura.

## Ocho etapas

| Etapa | Trabajo y salida | Pregunta de metaobservación |
| --- | --- | --- |
| **01 · Propósito y fuentes** | Fijá la decisión o producto, universo, unidad, cobertura y pérdida tolerable. Inventariá fuentes y brechas mediante un marco de observación y muestreo estratificado. | ¿Aparecieron fuentes que cubren una brecha? |
| **02 · Herramientas y lectores** | Acordá responsable, acceso, dónde se ejecutará cada herramienta, entradas, salida y presupuesto. Elegí lectores por contrato y perfil. | ¿Existe un lector mejor para esta familia? |
| **03 · Captura y continuidad** | Configurá señales, revisitas, concurrencia, cuotas y recuperación. Definí qué hacer ante cambios silenciosos, caídas, pérdida de acceso, respuestas parciales y eventos raros. | ¿Estamos perdiendo datos o llegando tarde? |
| **04 · Preservación y diferencias** | Guardá originales y revisiones. Clasificá altas, cambios, duplicados, conflictos, ausencias y bajas. Producí un inventario reconciliable, un historial y progreso reanudable. | ¿Podemos conservar mejor o recuperar más historia? |
| **05 · Transformación y capas** | Definí datos, faltantes, cortes, identidades y correspondencias entre capas. Registrá cambios de cobertura, esquema, instrumento y método. | ¿Cambió la metodología con la que se construye una capa? |
| **06 · Minería y descubrimiento** | Buscá rupturas, anomalías, series, asociaciones, agrupamientos, redes o escenarios según la pregunta. Entregá pistas, preguntas nuevas, contrastes preparados, hipótesis rivales y resultados nulos. | ¿Hay mejores métodos para distinguir las explicaciones? |
| **07 · Representación y publicación** | Producí las vistas, tableros o informes. Guardá consulta, filtros, selección, versión y la ruta a los registros. Prepará los insumos y el entorno de reproducción. | ¿Otra representación permite descubrir más? |
| **08 · Comprobación y entrega** | Reconstruí un corte desde lo guardado, comprobá diferencias y hallazgos, y reproducí la salida final. Entregá alcance, incertidumbre, objeciones y decisiones de revisión. | ¿Hay mejores controles? ¿Siguen siendo válidos los hallazgos? |

## Captura, preservación y escala

Perfilá cada fuente por autoridad y cobertura, permisos, estructura, mutabilidad, estabilidad de claves, aparición y permanencia de novedades, retención, latencia y costo. Registrá el universo esperado. Separá estados de disponibilidad, restricción de acceso, entrega incompleta, extracción incompatible y retirada confirmada.

| Contrato de fuente | Software y método inicial |
| --- | --- |
| Web HTML | **Scrapy** y HTTP condicional si el servidor ofrece validadores. Registrá la representación que corresponde al 304. Respetá HTTP 429 y Retry-After. **ChangeDetection.io** o **Firecrawl Change Tracking** pueden emitir señales para fuentes seleccionadas. |
| Contenido dinámico y documentos | **Browsertrix Crawler** para captura con navegador y JavaScript. **Firecrawl** como opción gestionada. Elegí un extractor documental por formato y prepará una muestra para medir CER y exactitud de campos críticos al cierre. |
| API o archivo estructurado | **dlt** para APIs y archivos como CSV. Usá cursor o índice cuando el contrato lo permita. Cerrá la paginación sobre un corte comparable, con clave de desempate. Solapá ventanas ante correcciones tardías y conciliá el inventario. |
| Base propia o autorizada | **Debezium** para CDC donde exista un log compatible. Conservá generación, posición, operaciones y retención. Volvé a reconciliar desde una instantánea si se pierde continuidad. |
| Archivo web e historia | **Heritrix**, **Browsertrix** o **ArchiveBox** según alcance y necesidad de navegador. Combiná archivo selectivo o por acontecimientos con **WARC**, **SHA-256**, procedencia y **Memento** donde exista acceso a versiones fechadas. Comprobá coherencia temporal de componentes al cierre. |
| Alto caudal | Particioná por origen, aplicá cuotas y controlá retraso y colas. **Kafka y Flink** son opciones de transporte y proceso con estado. Si la transferencia es inviable, filtrá, agregá o muestreá cerca del productor. Registrá cobertura, ventanas, datos tardíos, pérdidas y qué preguntas se podrán reproducir. |

Para hasta tres millones de fuentes, calculá carga por cadencia, costo y duración de lectura. Distribuí el trabajo por origen y reservá capacidad para fuentes efímeras o raras. Usá notificaciones donde existan y reconciliá con un inventario periódico. Si hay una caída o un cambio de autenticación, guardá el último corte aceptado, registrá el intervalo sin cobertura y reanudá desde un cursor válido o un inventario comparable. Limitá las estimaciones sobre apariciones efímeras al intervalo que pudo observarse.

Usá **PostgreSQL y SQL** para el registro central, **SQLite** para estado local de un lector, **DuckDB** para comparar cortes, **Parquet con Iceberg** para tablas históricas versionadas cuando la escala lo justifique. **DCAT 3, RDF, JSON y JSON Schema** ayudan a describir los contratos y catálogos. **W3C PROV y OpenLineage** vinculan capturas, pasos, ejecuciones y salidas. Elegí el mínimo conjunto que cumpla los contratos.

Identificá bytes con SHA-256, representaciones JSON comparables con RFC 8785 y hechos de dominio con claves y reglas propias. Conservá recibo por observación aunque los bytes sean idénticos. Registrá fuente, clave y revisión, tiempo del hecho y de publicación, fecha de captura y aceptación, hash, localizador, cobertura, lector y estado. Una baja requiere un evento explícito o una reconciliación completa y compatible. Aplicá los deltas con escritura idempotente y confirmá el checkpoint al persistir el lote. Si estado y destino son sistemas independientes, definí cómo reanudar sin duplicar efectos. Compará al cierre el delta aplicado con el recálculo completo del mismo corte. Reprocesá desde originales preservados por clave, intervalo o partición y conservá el resultado previamente publicado.

## Capas, ramas y descubrimiento

Admití al menos **quince capas configurables** para entidades, acontecimientos, tiempo, territorio, vínculos, flujos, población y exposición, mediciones, procesos, intervenciones, recursos, infraestructura, normas, resultados y escenarios. Cada capa declara unidad, universo, período válido, corte de observación, escala, cobertura, denominador, incertidumbre, fuentes y tipo de evidencia observada, derivada o simulada. Una perspectiva aplica una operación sobre esas capas mediante correspondencias versionadas. Conservá relaciones, cardinalidades e IDs sin correspondencia. Para comparar tasas, reconstruí numeradores y denominadores en la escala elegida. Usá universos y cortes comparables para sostener una afirmación común.

Bifurcá cuando cambie la pregunta, método, fuente, población o escala. Registrá por rama etapa, decisión, pregunta, insumos con versión, perspectiva, presupuesto, dependencias, estado y criterio de reapertura. Dos ramas pueden compartir una captura para aislar el efecto del lector. Al cruzarlas, anotá coincidencias de origen, muestra, extractor y supuestos. Reconocé evidencia independiente solo cuando su procedencia lo permite. Reabrí la decisión común más temprana si una objeción afecta a varias ramas.

En una investigación abierta, reservá una **rama de descubrimiento** con presupuesto explícito. Rastreá faltantes, desacuerdos entre capas, cambios de régimen, conexiones inesperadas y variaciones de escala. Por cada pista, conservá los registros, la pregunta nueva, qué decisión podría cambiar y una observación que permita distinguir explicaciones. Mantené las pistas y los resultados nulos en el historial.

Para decisiones críticas y hallazgos, abrí una **rama adversarial** que busque la objeción más fuerte. Puede impugnar pregunta, cobertura, evidencia, captura, deduplicación, definición, modelo y visualización. Formulá qué evidencia observarías si la objeción fuera cierta y qué la refutaría. Si una premisa común queda impugnada, preservá versiones previas y reabrí las ramas afectadas desde su raíz. Contrastá al cierre.

## Grafos con NetworkX

Aplicá esta ruta en la 05 para construir el grafo, la 06 para analizarlo, la 07 para visualizarlo y la 08 para comprobar el hallazgo.

### Construir el grafo

- Definí qué entidad representa un nodo y qué hecho representa una arista. Fijá población, corte, vigencia y tipos de vínculo. Prepará una tabla de nodos con ID estable y atributos, y otra de aristas con ID, origen, destino, relación, peso y unidad cuando correspondan, vigencia y evidencia. Conservá los aislados del universo observado y marcá la cobertura desconocida.
- Elegí `nx.Graph` para vínculos simétricos y `nx.DiGraph` si importa el sentido. Usá `nx.MultiGraph` o `nx.MultiDiGraph` si hay aristas paralelas que deben conservar su propia clave. Fijá cómo tratar duplicados, bucles y aristas paralelas antes de cargar. Registrá por separado distancia o costo, fuerza del vínculo y volumen cuando tengan significados distintos.
- Cargá nodos y atributos con `add_nodes_from` y después aristas con `add_edges_from`. Resolvé explícitamente los extremos ausentes de la tabla de nodos, porque la carga de aristas puede incorporarlos. Conservá las tablas, sus versiones y las reglas de construcción para repetir el grafo. [Tipos de grafos en NetworkX](https://networkx.org/documentation/stable/reference/classes/index.html)

### Analizar por pregunta

| Pregunta | Procedimiento |
| --- | --- |
| ¿Qué estructura tiene la red? | Registrá cantidad de nodos y aristas con `number_of_nodes` y `number_of_edges`. Resumí el grado con `degree` y su distribución, media y mediana. En redes dirigidas separá `in_degree` y `out_degree`. Para pesos, distinguí cantidad de vínculos de suma de pesos. Calculá componentes conexas o, en dirigidos, débiles o fuertes según el alcance. Si calculás `nx.diameter`, declaralo para una componente conexa o fuertemente conexa y explicitá la distancia y cuántos nodos incluye. |
| ¿Quién ocupa una posición relevante? | Elegí grado para contactos directos o intermediación para participación en caminos mínimos. Declará dirección, peso y universo. Interpretá el indicador como propiedad de la red observada. |
| ¿Qué camino minimiza el costo? | Usá `nx.shortest_path` sin peso para minimizar saltos o con Dijkstra y un costo no negativo explícito en cada arista para minimizar distancia, tiempo u otro costo definido. Registrá secuencia, costo y pares inalcanzables. Si la pregunta pide visitar varios destinos, formulá el viajante con puntos a visitar, retorno y restricciones. Considerá `nx.approximation.traveling_salesman_problem` cuando una aproximación alcance y los destinos sean alcanzables entre sí. Si usás un grafo dirigido, exige conectividad fuerte. Verificá al cierre el recorrido expandido, las visitas repetidas y las restricciones. [Caminos mínimos](https://networkx.org/documentation/stable/reference/algorithms/shortest_paths.html) · [Problema del viajante](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.approximation.traveling_salesman.traveling_salesman_problem.html) |
| ¿Qué comunidades aparecen? | Usá `nx.community.louvain_communities` cuando la pregunta y la definición del vínculo lo justifiquen. Registrá peso, resolución, semilla y membresía por ID. Conservá el alcance y las decisiones sobre bucles, vínculos paralelos y subgrafos. [Louvain](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.community.louvain.louvain_communities.html) |

### Visualizar y comprobar al cierre

Prepará una vista estática con Matplotlib y `nx.draw_networkx`. Para explorar topología, calculá `nx.spring_layout` con semilla, método y parámetros registrados. Usá como atracción un peso que represente fuerza del vínculo o usá atracción uniforme. Para una vista geográfica, usá coordenadas y proyección documentadas. Dibujá flechas en redes dirigidas y elegí tamaños, colores y grosores con unidades y leyenda. Si las etiquetas de arista ayudan, usá `nx.draw_networkx_edge_labels` con las mismas posiciones. Guardá las posiciones y los IDs visibles. Para comparar cortes, mantené posiciones y escalas comunes para los nodos compartidos cuando sea posible. [Distribución de nodos](https://networkx.org/documentation/stable/reference/generated/networkx.drawing.layout.spring_layout.html) · [Dibujo con Matplotlib](https://networkx.org/documentation/stable/reference/generated/networkx.drawing.nx_pylab.draw_networkx.html)

En la **08**, reconstruí el grafo desde las tablas versionadas, reconciliá identidades y aristas y repetí las métricas. Rastreá las relaciones que sostienen el hallazgo hasta su evidencia. Contrastá la objeción más fuerte variando por separado corte, cobertura, umbral, dirección o definición del peso según la pregunta. Para rutas, recalculá el costo y la factibilidad. Para comunidades, compará membresías bajo semillas y resoluciones plausibles, aunque cambien sus etiquetas. Cambiá también la disposición visual con el grafo fijo si la señal nació en el dibujo. Entregá tablas, parámetros, versión de NetworkX, vista, resultado y las condiciones bajo las cuales cambia la conclusión.

## Análisis, cierre y entrega

Elegí método y software por insumos y pregunta. Usá **SQL** para cortes y denominadores, **R** para inferencia, **Python/pandas** para preparación y minería tabular, **NetworkX** para redes y centralidad, **Julia** con **DifferentialEquations.jl/SciML** para dinámica y **JuMP** con un solucionador adecuado para optimización de ubicaciones, cobertura, distancias o restricciones. Usá **RCall.jl** cuando una ejecución en Julia necesite invocar R. Para escenarios, guardá supuestos, unidades, restricciones, incertidumbre y costo de la decisión.

Medí elegibles, observables, capturados e interpretables por estrato. Si los faltantes pueden cambiar el sentido del resultado, registrá qué mecanismo MCAR, MAR o MNAR estás suponiendo y reportá sensibilidad o cotas de identificación. Si dos mecanismos producen la misma evidencia, especificá qué observación ayudaría a decidir. Distinguí fenómeno, publicación, instrumento, método, interpretación y propósito. Para afirmaciones causales fijá unidad, estimando, tiempo, asignación, soporte y supuestos. Usá controles negativos, ajuste por causas comunes o sensibilidad a confusión omitida si el diseño lo sostiene. Separá exploración y confirmación por tiempo, entidad, origen o red según dependencia.

En la 08, registrá qué se pudo reconstruir, qué cambios se confirmaron, qué explicaciones resistieron y qué sigue abierto. Verificá en el cierre la cobertura y membresía por estrato, los deltas contra el corte equivalente, los contrastes reservados o independientes y la reproducción de vistas e informes desde sus entradas. Para conclusiones sensibles documentá qué supuesto o magnitud haría cambiar la decisión. Entregá el artefacto solicitado y su ubicación, versiones, IDs de evidencia, incertidumbre, objeciones, límites y próximo paso de investigación.

| Pregunta visual | Instrumento y referencia |
| --- | --- |
| Comparar concentración o similitud | Heatmaps, con unidad por celda y denominador. [Vega-Lite](https://vega.github.io/vega-lite/examples/rect_heatmap.html) |
| Examinar relaciones o comunidades | Grafos con ID, tipo, fecha, dirección y respaldo por arista. [Cytoscape.js](https://js.cytoscape.org/) |
| Investigar concentración espacial | Mapas de puntos, densidad o tasas con geometría y denominador versionados. [deck.gl](https://deck.gl/docs) |
| Examinar flujos | Sankey con dirección, unidad, balance y membresía si se afirman trayectorias. [D3 Sankey](https://github.com/d3/d3-sankey) |
| Explorar series o agrupamientos | Series con incertidumbre o proyecciones con variables originales recuperables. Enlazá filtros y selecciones mediante los mismos IDs. [Galería de Vega-Lite](https://vega.github.io/vega-lite/examples/) |

Usá Superset o Tableau cuando haga falta exploración interactiva operativa. Para informes, tableros, sitios o libros reproducibles, usá **Quarto** con el motor que corresponda, el archivo fuente, versiones de entradas, código y entorno. [Quarto](https://quarto.org/docs/guide/)

## Revisión de capacidades

Ante pérdida de cobertura, novedad, regresión u objeción, dejá un registro de etapa y rama, señal, capacidad vigente, versiones y evidencia, dependientes y criterio de decisión. Si se usa Observatory Evolution, ese registro permite transferir la revisión. El flujo de investigación conserva la última versión válida y distingue los productos pendientes de revisión.

## Top 40 de tecnologías y metodologías

La frecuencia cuenta fuentes distintas de la investigación de origen. Elegí por ajuste al contrato, evidencia y costo.

| Puesto | Tecnología | Fuentes | Metodología | Fuentes |
| ---: | --- | ---: | --- | ---: |
| 1 | DuckDB | 9 | Muestreo estratificado | 8 |
| 2 | W3C PROV | 8 | Canary Testing | 6 |
| 3 | WARC 1.1 (ISO 28500) | 8 | Conciliación por inventario | 6 |
| 4 | OpenLineage | 7 | Control negativo | 6 |
| 5 | SHA-256 (FIPS 180-4) | 7 | Metaobservación | 6 |
| 6 | Apache Parquet | 6 | Archivos web selectivos | 5 |
| 7 | Dagster | 6 | Atribución de cambios por niveles | 5 |
| 8 | Debezium | 6 | Benchmark reproducible y regresiones | 5 |
| 9 | dlt | 6 | Captura de cambios de datos (CDC) | 5 |
| 10 | JSON | 6 | Character Error Rate (CER) | 5 |
| 11 | PostgreSQL | 6 | Checkpoint duradero | 5 |
| 12 | SQLite | 6 | Datos faltantes MCAR, MAR y MNAR | 5 |
| 13 | Apache Iceberg | 5 | Escritura idempotente | 5 |
| 14 | ChangeDetection.io | 5 | Evaluación de activación de skills | 5 |
| 15 | Cytoscape.js | 5 | Evaluación de impacto por grafo de dependencias | 5 |
| 16 | Dagster Backfills | 5 | Identificación parcial (cotas de Manski) | 5 |
| 17 | Firecrawl | 5 | Marco de observación | 5 |
| 18 | Firecrawl Change Tracking | 5 | Prerregistro de hipótesis y decisiones | 5 |
| 19 | HTTP GET condicional y respuesta 304 | 5 | Reprocesamiento histórico selectivo | 5 |
| 20 | JSON Schema 2020-12 | 5 | Reproducción con la misma evidencia | 5 |
| 21 | Memento (RFC 7089) | 5 | Validación cruzada de perspectivas del observatorio | 5 |
| 22 | Quarto | 5 | Ventana incremental solapada | 5 |
| 23 | RDF 1.1 | 5 | Versionado de hipótesis y hallazgos | 5 |
| 24 | Scrapy | 5 | Vigilancia tecnológica y científica | 5 |
| 25 | SQL | 5 | Acoplamiento transaccional de estado y progreso | 4 |
| 26 | Heritrix | 4 | Ajuste por causas comunes | 4 |
| 27 | Apache Superset | 4 | Aleatorización estratificada o por conglomerados | 4 |
| 28 | ArchiveBox | 4 | Análisis de redes | 4 |
| 29 | Browsertrix Crawler | 4 | Análisis de sensibilidad a confusión omitida | 4 |
| 30 | CSV | 4 | Análisis de subcobertura | 4 |
| 31 | DBSP | 4 | Archivo web por acontecimientos | 4 |
| 32 | DCAT 3 | 4 | Asignación aleatoria | 4 |
| 33 | DifferentialEquations.jl | 4 | Atribución independiente de evidencia | 4 |
| 34 | DOI (Digital Object Identifier) | 4 | Autocorrelación espacial | 4 |
| 35 | HTTP Semantics (RFC 9110) | 4 | Bitácora de adquisición | 4 |
| 36 | JavaScript | 4 | Censura por intervalo | 4 |
| 37 | NetworkX | 4 | Centralidad | 4 |
| 38 | RCall.jl | 4 | Coherencia temporal de mementos compuestos | 4 |
| 39 | Retry-After y HTTP 429 | 4 | Comparación cruzada de captura y lector | 4 |
| 40 | RFC 8785 (JSON Canonicalization Scheme) | 4 | Conciliación de faltantes e inventario por estrato | 4 |
