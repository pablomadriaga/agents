# Metodologías

[Inventario de tecnologías y metodologías para observatorios](../../../../investigacion-observatorios/inventario-tecnologias-y-metodologias.md)


### Adquisición, preservación y operación

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Acceso escalonado a evidencias | Gobernanza y acceso | Separar material de preservación interna de salidas públicas según autorización, sensibilidad y finalidad. | D01, D12 |
| Acoplamiento transaccional de estado y progreso | Operación, datos y trazabilidad | Confirmación del avance de lectura junto al estado derivado o a un identificador estable de aplicación. | D05, D15, D21, D37 |
| Auditoría de reference rot | Archivo web y preservación | Separación de enlaces desaparecidos y cambios de contenido bajo el mismo localizador a lo largo del tiempo. | D10, D19, F108 |
| Binarización de imágenes para OCR | OCR y extracción documental | Transformación de imágenes escaneadas para distinguir texto y fondo en páginas degradadas. | D11 |
| Bitácora de adquisición | Operación, datos y trazabilidad | Registro del localizador, ventana, variante, captura, herramienta y resultado reproducible de una lectura. | D11, D13, D24, D33 |
| Búsqueda léxica e híbrida | Almacenamiento, consulta y distribución | Localización de referencias combinando claves exactas, vocabulario e índices de texto. | D02, D03 |
| Captura de adjuntos y dependencias | Adquisición y scraping | Preservación de relaciones entre listado o documento y los recursos necesarios para revisar su alcance. | D11, D24 |
| Captura web con renderizado | Adquisición y scraping | Observación de tablas, filtros y material entregado después del HTML inicial mediante navegación pública autorizada. | D11, D24 |
| Cola de revisión de entidades | Operación, datos y trazabilidad | Gestión explícita de casos ambiguos entre umbrales de vinculación o rechazo. | D15 |
| Consulta incremental por índice o fecha | APIs y conectores | Lectura acotada por marca temporal y desempate estable, con preservación del último corte confirmado. | D05, D21, D24 |
| Contrato de acceso y reutilización | Gobernanza y acceso | Registrar canal, licencia, autorización, atribución, cuota, vigencia, retención y restricciones por fuente. | D01, D33 |
| Contrato de extracción por familia de páginas | Adquisición y scraping | Versionado de reglas de selección, campos, alcances, cardinalidad y evidencia de origen. | D24, D28, D33 |
| Control de validez de HTTP mediante lecturas completas | Incrementalidad y monitoreo | Muestreo de GET completos para contrastar validadores y representaciones seleccionadas. | D21, D24 |
| Corrección de OCR por desacuerdo | OCR y extracción documental | Priorización de discrepancias entre versiones y validación con muestras transcritas. | D13 |
| Corroboración por fuentes independientes | Operación, datos y trazabilidad | Registro de procedencias comunes y cotejo de evidencias para distinguir copias de observaciones independientes. | D01, D11, D15 |
| Cosecha especial de una sola vez | Archivo web y preservación | Preservación puntual de material efímero o en riesgo documentado de retirada. | D13 |
| Crawl acotado por semilla y origen | Adquisición y scraping | Recorrido de orígenes y rutas elegibles con fronteras de profundidad, tiempo, concurrencia y volumen. | D24, D28, D33 |
| Cruce de relojes de publicación, captura y aplicación | Incrementalidad y monitoreo | Seguimiento independiente de cuándo se publicó, se observó y se incorporó un cambio. | D13, D21, D37 |
| Depósito de publicaciones nacidas digitales | Adquisición y scraping | Incorporación de publicaciones mediante entrega autorizada cuando la colección requiere preservación y procedencia. | D10, D12, D13 |
| Descarga masiva por snapshot | APIs y conectores | Arranque histórico o recuperación mediante ediciones completas y manifiestos de archivos. | D05, D21 |
| Descubrimiento por texto de anclaje | Adquisición y scraping | Identificación de recursos ausentes mediante enlaces y texto asociado en páginas preservadas. | D10, D19, F105 |
| Detección de bajas por reconciliación | Incrementalidad y monitoreo | Confirmación de una desaparición mediante declaración explícita o cortes comparables de alcance válido. | D21, D24, D33 |
| Detección de desborde de observador de archivos | Incrementalidad y monitoreo | Activación de un nuevo inventario cuando se pierden eventos en una cola de notificaciones. | D21 |
| Escritura idempotente | Operación, datos y trazabilidad | Aplicación repetible de un lote o evento con la misma clave y efecto final. | D05, D15, D21, D24, D37 |
| Evaluación de OCR de extremo a extremo | OCR y extracción documental | Medición conjunta de maquetación, reconocimiento y recuperación, con resultados por etapa. | D11, D13, D19 |
| Exportaciones masivas asíncronas | APIs y conectores | Persistencia del identificador de trabajo y descarga de su salida con validación de cobertura y caducidad. | D05 |
| Extracción de tablas por geometría | OCR y extracción documental | Recuperación de celdas y correspondencias entre encabezados, filas, unidades y notas. | D11, D24 |
| Extracción documental con evidencia localizada | OCR y extracción documental | Vinculación de valores extraídos a página, región o celda con método y versión de lectura. | D11, D19, D24 |
| Extracción nativa de PDF | OCR y extracción documental | Recuperación de texto, cajas y tablas desde una capa textual disponible en el original. | D24 |
| Ingestión multimodal | Método de adquisición | Extraer información de tablas, documentos e imágenes con validación por formato. | F119 |
| Intercambio por procesos de lote | Orquestación y reproducibilidad | Ejecución separada de lectores o lenguajes con manifiestos, entradas y salidas verificables. | D07, D17 |
| Inventario de rutas y archivos | Adquisición y scraping | Enumeración reproducible de directorios locales o montados, con verificación contra avisos de cambio. | D21, D33 |
| Inventario multicanal de localizadores | Adquisición y scraping | Comparación de catálogos, listados, sitemaps, feeds y capturas con cobertura definida para cada canal. | D19, D24, D33 |
| Lectura de metadatos y muestra previa | Método de adquisición | Inspeccionar tamaño y forma de la entrada antes de cargar su contenido. | F119 |
| Minimización de datos personales | Gobernanza y acceso | Limitar los datos identificatorios preservados o difundidos a los justificados por el alcance. | D01, D12 |
| Modelos incrementales de dbt | Incrementalidad y monitoreo | Materialización limitada a las filas o particiones que requieren actualización. | D21, F48 |
| Muestreo de cobertura en captura web | Adquisición y scraping | Comparación de semillas elegibles, sitios recuperados, páginas reproducibles y registros disponibles. | D11, D13, D19 |
| Negociación de contenido HTTP | Adquisición y scraping | Identificación de idioma, formato y demás variantes que condicionan la representación capturada. | D19, D24, F198 |
| Observación de cobertura de no respuesta | Operación, datos y trazabilidad | Separación de unidades e ítems faltantes, subcobertura, duplicación y mecanismos de omisión por estrato. | D10, D13, D19 |
| OCR con diacríticos y ligaduras | OCR y extracción documental | Evaluación de caracteres, marcas y ligaduras por grafía y representación de referencia. | D11, D12, D13 |
| OCR por página o región | OCR y extracción documental | Elección localizada de renderizado y reconocimiento según el texto nativo y la geometría disponible. | D11, D24 |
| Otsu | OCR y extracción documental | Binarización de imágenes para separar texto y fondo a partir de la distribución de intensidades. | D11 |
| Paginación por desplazamiento | APIs y conectores | Consulta de bloques indexados por posición y detección de desplazamientos causados por cambios concurrentes. | D24 |
| Política de retención y retiro | Gobernanza y acceso | Conservar versiones y decidir vencimientos, restricciones o retiros sin perder el historial de la decisión. | D01, D15, D31 |
| Polling periódico | Incrementalidad y monitoreo | Revisitas programadas con intervalo fijo y medición de demora y cambios detectados. | D19, D21, D24 |
| Poscorrección de OCR | OCR y extracción documental | Corrección de errores de reconocimiento mediante léxico o contexto evaluada sobre originales. | D11, D13 |
| Preservación por contenido | Archivo web y preservación | Almacenamiento por huella con vínculo separado a intentos, URLs, fechas y representaciones. | D24, D28, D33, D46 |
| Presupuesto de adquisición por origen | Operación, datos y trazabilidad | Administración de cupo, concurrencia, bytes, tiempo y capacidad de recuperación por productor. | D05, D19, D24 |
| Programación adaptativa de revisitas | Incrementalidad y monitoreo | Ajuste de frecuencia por cambio esperado, relevancia, duración de observación y presupuesto del origen. | D19, D21, D24, F181 |
| Protección de autorizaciones por canal | Operación, datos y trazabilidad | Control del alcance, frecuencia y condiciones de captura, conservación y publicación según origen. | D01, D11, D24 |
| Prueba de conciliación por ventana | Incrementalidad y monitoreo | Cotejo de claves, huellas y alcance en ventanas con llegadas tardías, correcciones y bajas. | D09, D21, D37 |
| Prueba de recuperación de documentos OCR | OCR y extracción documental | Medición de precisión y recuperación de consultas anotadas sobre documentos digitalizados. | D13 |
| Pruebas de equivalencia de lectores | Operación, datos y trazabilidad | Comparación de candidatos sobre las mismas evidencias y métricas de cobertura, campos y costos. | D09, D21, D24, D30 |
| Pruebas de recuperación e interrupción | Operación, datos y trazabilidad | Validación de checkpoints, reintentos y continuidad al simular caídas o pérdida de cursores. | D09, D21, D24, D37 |
| Recálculo completo de referencia | Incrementalidad y monitoreo | Generación del estado esperado completo para contrastar cargas o resultados incrementales. | D21, D37 |
| Recibos de ejecución y cobertura | Operación, datos y trazabilidad | Registro de versión de fuente, método, parámetros y corte para reconstrucción y auditoría. | D32, D33, D34, D37 |
| Reconocimiento con y sin diccionario | OCR y extracción documental | Comparación controlada del efecto de un léxico sobre los errores de caracteres y palabras. | D13 |
| Reconocimiento de texto manuscrito (HTR) | OCR y extracción documental | Transcripción automática de texto manuscrito con modelos ajustados al tipo de escritura. | D13 |
| Referencia diplomática y transliteración | OCR y extracción documental | Conservación de grafía original y representación derivada con correspondencia al facsímil. | D11, D12, D13 |
| Reinicio por expiración de cursor | Incrementalidad y monitoreo | Reconstrucción mediante un snapshot compatible cuando termina el historial disponible de una generación. | D05, D21, D37 |
| Reintento con backoff y jitter | Operación, datos y trazabilidad | Reintento acotado con espera creciente y dispersión para limitar presión simultánea sobre un origen. | D05, D21, D24 |
| Reprocesamiento por partición | Incrementalidad y monitoreo | Reejecución de las particiones afectadas usando reglas declaradas de dependencias y fusiones. | D02, D21, D31 |
| Retención de versiones y retractaciones | Operación, datos y trazabilidad | Preservación de correcciones, bajas, alcance y dependencias para consultas y reprocesamientos. | D15, D21, D37 |
| Salida auxiliar de OCRmyPDF | OCR y extracción documental | Exportación del texto reconocido para comprobación junto con las capas del PDF original. | D24 |
| Segmentación de artículos | OCR y extracción documental | Reconstrucción de unidades de publicación a partir de líneas, páginas y límites anotados. | D13 |
| Segmentación de regiones y líneas | OCR y extracción documental | Identificación de columnas, zonas y líneas para preservar el orden de lectura en documentos complejos. | D11, D13, D19 |
| Señales de frescura y retraso de ingestión | Incrementalidad y monitoreo | Medición de demora desde publicación, captura o aplicación y edad del último corte completo. | D05, D21, D37 |
| Snapshot incremental por bloques | Incrementalidad y monitoreo | Captura progresiva de una tabla junto a los eventos de CDC que corresponden al intervalo. | D05, D21, F27 |
| Snapshot inicial con continuación incremental | Incrementalidad y monitoreo | Carga de una vista inicial y continuidad del consumo desde una posición del origen. | D05, D21, D37 |
| Umbral adaptativo gaussiano | OCR y extracción documental | Binarización con umbral local ponderado según el entorno de cada píxel. | D11 |
| UPSERT transaccional | Operación, datos y trazabilidad | Inserción o actualización atómica por clave con restricciones de unicidad. | D15, D21, F186 |
| Verificación del replay | Archivo web y preservación | Comparación de recursos, texto, secuencia de navegación y cobertura entre captura y reproducción. | D10, D11, D24, F20 |
| Verificación visual de valores críticos | Operación, datos y trazabilidad | Cotejo de una extracción documental con facsímil y campos anotados en páginas o regiones de control. | D11, D13, D24 |

### Identidad, calidad, temporalidad y trazabilidad

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Ajuste Benjamini–Hochberg | Calidad, faltantes y auditoría | Controlar proporción esperada de falsos descubrimientos en evidencia exploratoria múltiple. | D06, D20, D35 |
| Ajuste Benjamini–Yekutieli | Calidad, faltantes y auditoría | Controlar falsos descubrimientos en pruebas con dependencias bajo su criterio y supuestos. | D20 |
| Ajuste por frecuencia de términos | Métodos de identidad | Reducir el peso de coincidencias demasiado comunes en la comparación de registros. | D15 |
| Almacenamiento direccionado por contenido | Métodos de identidad | Compartir el mismo objeto binario entre capturas identificadas y conservar cada relación de procedencia. | D15, D21 |
| Análisis de sensibilidad a datos faltantes | Calidad, faltantes y auditoría | Evaluar cuánto cambian estimaciones al variar supuestos de ausencia, cobertura y tolerancia al sesgo. | D12, D19, D37 |
| Aprendizaje activo para enlace | Métodos de identidad | Adjudicar pares informativos o inciertos para entrenar un modelo con menos etiquetas. | D15 |
| Aprendizaje sobre grafos | Grafos y evidencia relacional | Comparar predicciones o patrones relacionales con cortes temporales y controles de filtración. | D06, D40 |
| Archivo web por acontecimientos | Procedencia y preservación | Abrir una campaña temática delimitada antes, durante o después de un evento. | D03, D12, D13, D19 |
| Archivos web selectivos | Procedencia y preservación | Capturar un conjunto curado con criterios explícitos y mayor profundidad o frecuencia. | D03, D10, D12, D13, D19 |
| Aritmética de deltas y retractaciones | Temporalidad y reconciliación | Corregir agregados retirando contribuciones anteriores e incorporando las nuevas por grupo o ventana. | D31, D37 |
| Asignación bipartita | Métodos de identidad | Resolver correspondencias entre dos fuentes cuando el contrato permite un único enlace por unidad. | D15 |
| Assurance 2.0 y defeaters | Calidad, faltantes y auditoría | Exponer objeciones que cuestionan evidencia, inferencia o conclusión y documentar su resolución. | D34 |
| Atribución de cambios por linaje | Operación, datos y trazabilidad | Propagación de una revisión de fuente o instrumento a productos y particiones relacionados. | D21, D30, D31 |
| Atribución independiente de evidencia | Calidad, faltantes y auditoría | Agrupar copias, republicaciones o traducciones por origen primario antes de dar peso al respaldo. | D11, D15, D19, D34 |
| Auditoría de integridad del protocolo por ancla autenticada | Calidad, faltantes y auditoría | Fijar y verificar hashes del corpus y los criterios fuera del control del candidato evaluado. | D34, D38 |
| Auditoría de puentes de agrupación | Métodos de identidad | Revisar aristas que incorporarían muchas relaciones implícitas entre componentes. | D15 |
| Auditoría de registros sin candidato | Calidad, faltantes y auditoría | Estudiar falsos negativos del bloqueo con revisiones de omitidos o búsquedas de contraste. | D15 |
| Backfill por particiones | Temporalidad y reconciliación | Reconstruir períodos o segmentos afectados conservando insumos y versión de cada ejecución. | D21, D31, D37 |
| Bloqueo de candidatos | Métodos de identidad | Generar pares plausibles con reglas complementarias antes de puntuar. | D06, D15 |
| Búsqueda de observación discriminante | Calidad, faltantes y auditoría | Planear un contraste que produce resultados distintos entre explicaciones rivales. | D35, D37, D39 |
| Cadena de custodia | Procedencia y preservación | Registrar traspasos, integridad, responsable y restricciones de acceso de un objeto preservado. | D01, D03, D12 |
| Calibración de probabilidad de enlace | Métodos de identidad | Verificar la correspondencia entre una probabilidad asignada y la frecuencia de coincidencias verdaderas. | D15 |
| Canary Testing | Calidad, faltantes y auditoría | Comparar control y candidato en una exposición acotada antes de promover cambios de método. | D02, D03, D21, D30, D34, F154 |
| Canonicalización no destructiva | Métodos de identidad | Crear claves comparables conservando valores, localizadores y reglas originales versionados. | D15, D24 |
| Captura de cambios de datos (CDC) | Temporalidad y reconciliación | Consumir altas, actualizaciones y bajas de un registro de cambios con offsets y esquema versionados. | D05, D21, D31, D37, F26 |
| Captura de evidencia a través de archivos parciales complementarios | Calidad, faltantes y auditoría | Combinar fuentes archivadas con procedencia y alcance separados para corroborar piezas de una publicación. | D10, D13, D19 |
| Character Error Rate (CER) | Calidad, faltantes y auditoría | Calcular inserciones, eliminaciones y sustituciones por carácter de referencia bajo una normalización fijada. | D11, D12, D13, D19, D24 |
| Checkpoint duradero | Temporalidad y reconciliación | Registrar posición cerrada y lote confirmado para reanudar adquisición y aplicación tras fallos. | D05, D21, D24, D31, D37 |
| Clasificación de faltantes por causa | Calidad, faltantes y auditoría | Separar cero, ausencia, fuera de alcance, extracción fallida, inaccesibilidad y estimación. | D12, D19, D37 |
| Claves de idempotencia | Temporalidad y reconciliación | Desambiguar reintentos de pedidos nuevos con token, huella de intención y control de concurrencia. | D05, D15, D37 |
| Cobertura de pares del bloqueo | Métodos de identidad | Medir el porcentaje de pares verdaderos recuperados antes de su clasificación. | D15 |
| Coherencia temporal de mementos compuestos | Procedencia y preservación | Comprobar fechas y contenido de la página raíz y de los recursos usados al reproducir un archivo. | D03, D10, D19, F10 |
| Comparabilidad de cobertura | Calidad, faltantes y auditoría | Exigir la misma definición, alcance y período operativo antes de atribuir una variación al fenómeno. | D31, D37 |
| Comparación binaria por huella | Incrementalidad y monitoreo | Detección de cambios en bytes conservados bajo un mismo alcance. | D15, D21, D24 |
| Comparación byte a byte | Métodos de identidad | Confirmar igualdad estricta de objetos o investigar anomalías de integridad. | D15 |
| Comparación cruzada de captura y lector | Incrementalidad y monitoreo | Atribución de cambios ejecutando lectores distintos sobre los mismos bytes y el mismo lector sobre capturas distintas. | D19, D24, D30, D37 |
| Comparación estructural por contrato | Incrementalidad y monitoreo | Detección de cambios de esquema, tipos, claves y cardinalidad mediante reglas versionadas. | D14, D21, D24 |
| Comparación por manifiestos de partición | Temporalidad y reconciliación | Detectar particiones divergentes con inventarios de claves y hashes del mismo corte. | D21, D37 |
| Comparación prospectiva y por corte retrospectivo | Calidad, faltantes y auditoría | Contrastar información emitida originalmente con correcciones posteriores manteniendo ambas versiones. | D11, D21, D37 |
| Comparación semántica por entidad | Incrementalidad y monitoreo | Alineamiento de versiones por identidad y contraste de unidades, vigencia, definición y valores. | D15, D21, D24 |
| Componentes conexas | Métodos de identidad | Agrupar registros conectados por caminos de coincidencias, controlando puentes y errores transitivos. | D15 |
| Conciliación de faltantes e inventario por estrato | Operación, datos y trazabilidad | Medición de elegibles, capturas y extracciones con denominadores independientes por etapa y población. | D10, D11, D13, D19 |
| Conciliación de valores con población y unidad | Calidad, faltantes y auditoría | Comparar las cifras derivadas con el productor, los registros elegibles y los códigos originales. | D11, D19, D22 |
| Conciliación por inventario | Temporalidad y reconciliación | Cotejar altas, revisiones, bajas y huecos en un marco de cobertura declarado. | D19, D21, D24, D28, D33, D37 |
| Conectividad con caminos respetuosos del tiempo | Grafos y evidencia relacional | Evitar rutas imposibles al exigir un orden temporal válido a las aristas de cada recorrido. | D40 |
| Consolidación de atributos dependientes | Métodos de identidad | Mantener tuplas coherentes al seleccionar valores, unidades o partes de una dirección. | D15 |
| Contención de Broder | Métodos de identidad | Medir en forma direccional cuántos fragmentos de un documento aparecen en otro. | D15 |
| Contextual Retrieval | Catálogos y semántica | Anexar contexto al fragmento indexado para recuperar evidencia más pertinente. | D02, D03 |
| Contradicciones entre afirmaciones | Métodos de identidad | Conservar valores rivales, alcance y pruebas pendientes en vez de sobreescribir evidencia incompatible. | D15, D34 |
| Contrato de tipos, unidades y faltantes | Formatos y contratos de intercambio | Validar esquema, precisión numérica, zona horaria, unidades, codificación y reglas de ausencia. | D17, D19, D22 |
| Control cruzado de consistencia física | Calidad, faltantes y auditoría | Detectar combinaciones imposibles en variables relacionadas antes de cotejar el registro original. | D12 |
| Control de cardinalidad en joins | Operación, datos y trazabilidad | Comprobación de unicidad y correspondencias antes de promover una unión tabular. | D15, D22 |
| Control de desactualización por versión de entidad | Temporalidad y reconciliación | Evitar que un evento repetido o atrasado revierta una revisión más reciente. | D15, D37 |
| Control por equivalencia de lectores | Calidad, faltantes y auditoría | Medir cobertura, registros y valores extraídos sobre insumos idénticos antes de sustituir un lector. | D09, D21, D24 |
| Corte as-of | Temporalidad y reconciliación | Recuperar estados o afirmaciones según la versión disponible y aceptada en el corte de consulta. | D15, D37 |
| Cosecha web por dominio | Procedencia y preservación | Establecer un marco de sitios y captar un corte amplio de un dominio autorizado. | D03, D12, D13, D19 |
| Crítica de fuentes digitales | Procedencia y preservación | Examinar selección, sesgo, contexto y fidelidad de un archivo antes de sostener un resultado. | D03, D10 |
| CSV por lotes con esquema explícito | Formatos y contratos de intercambio | Controlar memoria, parseo, claves y fallos entre partes de una misma captura. | D22 |
| Decisión con dos umbrales de enlace | Métodos de identidad | Confirmar, rechazar o revisar pares según evidencia, riesgo y capacidad de revisión. | D15 |
| Deduplicación exacta por huella y longitud | Métodos de identidad | Identificar archivos binariamente iguales dentro de un alcance de hash declarado. | D15, D21 |
| Deduplicación por ID de evento | Métodos de identidad | Aplicar una entrega repetida una sola vez y retener su procedencia para auditar reintentos. | D15, D21, D37 |
| Depósito legal digital | Procedencia y preservación | Organizar ingreso, preservación y acceso de publicaciones electrónicas según autoridad y ámbito institucional. | D03, D10, D12 |
| Descomposición de pérdidas por etapa | Calidad, faltantes y auditoría | Medir pérdidas de marco, descubrimiento, captura, extracción, enlace y recuperación con denominadores compatibles. | D11, D13, D19 |
| Descomposición del error estadístico | Calidad, faltantes y auditoría | Descomponer cobertura, medición y no respuesta como fuentes distintas de error estadístico. | D10, D19 |
| Detección de cambios de significado | Calidad, faltantes y auditoría | Alinear entidades o fragmentos para comparar definiciones, unidades, cobertura y períodos. | D21, D31 |
| Detección de deriva de esquema | Calidad, faltantes y auditoría | Comparar claves, tipos, cardinalidad, dominios y vigencia al cambiar una fuente u observación. | D03, D21, D24 |
| Detección de deriva del lector | Calidad, faltantes y auditoría | Repetir una captura con distintas revisiones de extracción y localizar la primera discrepancia. | D10, D19, D21, D24 |
| Distancia de Hamming | Métodos de identidad | Contar bits distintos para filtrar firmas SimHash. | D15 |
| Distancia de Levenshtein | Métodos de identidad | Cuantificar el costo de edición de texto o comparar OCR con transcripción de referencia. | D12, D15 |
| Doble revisión y adjudicación | Calidad, faltantes y auditoría | Obtener etiquetas independientes para resolver desacuerdos y conservar incertidumbre residual. | D15 |
| Edición de clústeres (cluster editing) | Métodos de identidad | Resolver inconsistencias de transitividad minimizando cambios de aristas en una agrupación propuesta. | D15 |
| Empalme de series con período puente | Temporalidad y reconciliación | Comparar definiciones sobre insumos compartidos y limitar el tramo comparable. | D37 |
| Evaluación con conjunto reservado por entidad | Calidad, faltantes y auditoría | Impedir que registros de la misma entidad aparezcan simultáneamente en entrenamiento, calibración y evaluación. | D15 |
| Exactitud de campo y tupla | Calidad, faltantes y auditoría | Evaluar si valor, unidad, contexto y relaciones entre campos coinciden con la evidencia original. | D11, D19, D24 |
| Falacia ecológica | Grafos y evidencia relacional | Controlar extrapolaciones indebidas de relaciones observadas en agregados a personas o registros. | D40 |
| Falsas fusiones y falsos desdoblamientos | Métodos de identidad | Medir contaminación y fragmentación de entidades con denominadores de grupo y de par. | D15 |
| Fichas de capacidades versionadas | Catálogos y semántica | Catalogar entradas, salidas, dependencias, alternativas y evidencias de evaluación por capacidad. | D03, D18, D23, D27 |
| Fusión de registros con control de cardinalidad | Métodos de identidad | Detectar cruces uno a muchos inesperados y conservar filas sin correspondencia. | D15, D22 |
| Fusión multifuente con dependencias explícitas | Calidad, faltantes y auditoría | Evitar ponderar dos veces información que comparte mediciones, simulaciones u origen documental. | D11, D19 |
| Fusión y separación reversibles | Métodos de identidad | Versionar membresías y continuidad de IDs al confirmar o revocar correspondencias. | D15 |
| Gestión de datos maestros (MDM) | Métodos de identidad | Materializar entidades consolidadas y conservar los registros aportantes y su historial. | D15 |
| Grafo bipartito | Grafos y evidencia relacional | Distinguir clases de nodos y controlar pérdida de detalle en la proyección entre miembros. | D40 |
| Grafo de dependencias | Grafos y evidencia relacional | Recorrer consumidores afectados por cambios en una captura, dato, método o definición. | D02, D31, D34, D40 |
| Grafo de procedencia | Grafos y evidencia relacional | Conectar fuentes, capturas, transformaciones, ejecuciones, versiones y hallazgos. | D03, D31, D34, D40 |
| Grafo temporal | Grafos y evidencia relacional | Representar relaciones con intervalos y consultar caminos que respetan el orden temporal. | D40 |
| Homogeneización de series | Calidad, faltantes y auditoría | Ajustar efectos documentados de cambios de instrumento, estación u observación antes de comparar cortes. | D12 |
| Huella de contenido normalizado | Métodos de identidad | Identificar representaciones extraídas equivalentes bajo el mismo lector y perfil versionado. | D15, D24 |
| Identidad por grano | Métodos de identidad | Distinguir localizador, captura, objeto, edición, registro, afirmación y entidad al vincular o contar. | D15, D24, D37 |
| Identificación de fragmentos de evidencia | Procedencia y preservación | Apuntar a página, región, registro, campo o celda que respalda un valor o afirmación. | D03, D15, D19, D37 |
| Identificadores de origen con espacio de nombres | Métodos de identidad | Separar claves de cada productor y detectar reuso antes de unir registros. | D15, D22 |
| Imputación por no respuesta | Operación, datos y trazabilidad | Estimación documentada de valores faltantes con método, validez y alcance separados de la observación original. | D10, D12, D19 |
| Índice de Jaccard | Métodos de identidad | Medir semejanza entre conjuntos de características mediante intersección y unión. | D06, D15 |
| Instantánea consistente | Temporalidad y reconciliación | Fijar una visión del conjunto durante un barrido, una paginación o la reconstrucción de un lote. | D05, D21, D37 |
| Intervalos semiabiertos de vigencia | Temporalidad y reconciliación | Expresar rangos sin solapamientos ambiguos y aplicar correcciones retroactivas a segmentos afectados. | D15, D37 |
| Linaje a nivel de columna | Operación, datos y trazabilidad | Registro de dependencias entre campos de entrada y salida para acotar impacto y recálculo. | D21, D31, F125 |
| Manifiesto de evidencia | Procedencia y preservación | Inventariar artefactos, huellas, alcance y referencias que permiten reconstruir una salida. | D03, D21, D34, D37 |
| Mantenimiento de extractores (wrapper maintenance) | Calidad, faltantes y auditoría | Detectar un extractor roto y evaluar un candidato de reparación sobre la misma evidencia. | D10, D19, F177 |
| Mantenimiento incremental de vistas (IVM) | Temporalidad y reconciliación | Propagar altas y retractaciones para sostener la equivalencia con un recálculo completo. | D04, D14, D21, D37 |
| Marca de agua de tiempo de evento (watermark) | Temporalidad y reconciliación | Aproximar el cierre de ventanas en presencia de eventos tardíos, con política de reapertura. | D37, F70 |
| Matriz cruzada de capturas y cadenas | Calidad, faltantes y auditoría | Cruzar captura antigua y nueva con lector y transformación antiguos y nuevos para localizar interacciones. | D19, D21, D37 |
| Matriz de confusión OCR | Calidad, faltantes y auditoría | Cuantificar sustituciones recurrentes y detectar errores compartidos por varias versiones. | D12, D13 |
| Método de contraste de robustez de hallazgos | Calidad, faltantes y auditoría | Probar variantes admisibles, localizar el punto de quiebre y registrar la observación útil para decidir. | D31, D39 |
| Métricas B³ (B-cubed) | Métodos de identidad | Evaluar precisión y sensibilidad de agrupación por registro o mención. | D15 |
| Modelado bitemporal | Temporalidad y reconciliación | Consultar qué era válido en una fecha según el conocimiento registrado en otro corte. | D15, D21, D37 |
| Modelo Fellegi–Sunter | Métodos de identidad | Puntuar comparaciones de registros con razones de verosimilitud de acuerdo y desacuerdo. | D15 |
| Modelo nulo temporal de redes | Grafos y evidencia relacional | Contrastar patrones de red controlando estructura y dinámica de referencia. | D40 |
| Modelos gráficos de datos faltantes | Calidad, faltantes y auditoría | Estudiar si una magnitud se recupera bajo supuestos causales explícitos sobre la observación. | D19, D37 |
| Muestreo de auditoría estratificado | Operación, datos y trazabilidad | Construcción de referencias por familia de fuente, idioma, período o tipo de fallo para estimar cobertura y errores. | D11, D13, D15, D19 |
| Normalización de identificadores por contrato | Métodos de identidad | Preservar ceros a la izquierda, puntuación y tipos cuando son significativos para la clave original. | D15, D22 |
| Paginación por cursor | Protocolos y representación versionada | Evitar omisiones por reordenamiento y documentar la frontera realmente capturada. | D05, D21, D24, D37 |
| Patrón Transactional Outbox | Temporalidad y reconciliación | Persistir estado de negocio y entrega pendiente juntos para reintentar efectos externos de forma segura. | D04, D15, D37, F28 |
| Ponderación por probabilidad inversa de inclusión | Calidad, faltantes y auditoría | Estimar resultados poblacionales cuando el diseño observa algunos estratos o tipos de caso con mayor frecuencia. | D10, D15, D19 |
| Precisión y recuperación de búsqueda | Calidad, faltantes y auditoría | Verificar consultas contra objetivos anotados para medir efectos del OCR, entidades y segmentación. | D13, D19 |
| Precisión y sensibilidad de enlace | Calidad, faltantes y auditoría | Estimar pares correctos entre los aceptados y fracción de verdaderos encontrados en el marco elegible. | D15 |
| Precisión y sensibilidad por pares de miembros | Métodos de identidad | Medir agrupamientos según los pares de registros que resultan juntos frente a una referencia. | D15 |
| Principios de recolección de Bellingcat | Procedencia y preservación | Registrar procedencia, alcance y condiciones de publicación al conservar evidencias de fuentes abiertas. | D01, D03 |
| Procedencia visual | Procedencia y preservación | Guardar filtros, IDs, datos, consultas y versiones que originaron una vista o una selección. | D03, D16, D40 |
| Protocolo de recolección del Yemen Archive | Procedencia y preservación | Documentar recolección autorizada, conservación y corroboración de evidencia pública. | D01, D03, F219 |
| PROV-O | Procedencia y preservación | Expresar procedencia y revisiones mediante una ontología RDF interoperable. | D03, D15, F208 |
| Proyección regenerable de grafo | Grafos y evidencia relacional | Construir una vista de relaciones desde una versión declarada del almacén primario. | D02, D40 |
| Prueba de equivalencia incremental | Temporalidad y reconciliación | Comparar por clave, alcance y criterio la salida incremental y la reconstrucción completa en el mismo corte. | D21, D31, D37 |
| Pruebas conductuales CheckList | Calidad, faltantes y auditoría | Organizar invariancias, casos mínimos y efectos direccionales para comparar cambios de capacidad. | D34 |
| Pruebas de referencia con casos centinela | Calidad, faltantes y auditoría | Retener una promoción si falla un caso crítico aunque mejore la métrica global. | D34 |
| Reconciliación con registro de autoridad | Métodos de identidad | Conservar valor original, candidatos, autoridad consultada, elección y ambigüedades vigentes. | D01, D15 |
| Reconciliación de recorridos por versión y clave | Calidad, faltantes y auditoría | Detectar cambios compensados en miembros aunque coincidan recuentos del listado. | D21, D22, D37 |
| Reconocimiento de entidades nombradas (NER) | Calidad, faltantes y auditoría | Extraer menciones de personas, lugares, fechas u organizaciones para indexación y evaluación. | D13 |
| Reducción del espacio de pares | Métodos de identidad | Medir la fracción de pares evitados respecto del universo de comparaciones elegible. | D15 |
| Reference rot | Procedencia y preservación | Cotejar persistencia de un enlace con persistencia de la versión de contenido originalmente citada. | D03, D10, D19 |
| Reglas de supervivencia por campo | Métodos de identidad | Elegir valores consolidados por fuente, vigencia, verificación y prioridad con justificación rastreable. | D15 |
| Reglas must-link y cannot-link | Métodos de identidad | Registrar evidencia confirmada de identidad o incompatibilidad al agrupar candidatos. | D15 |
| Regresión con estación donante | Calidad, faltantes y auditoría | Completar tramos de series usando estaciones comparables, con parámetros y períodos documentados. | D12 |
| Reintentos con resultado persistido | Temporalidad y reconciliación | Devolver el resultado de una operación repetida y registrar conflicto si cambia la intención. | D15, D37 |
| Relaciones tipadas en tablas | Grafos y evidencia relacional | Modelar vínculos trazables mediante claves, tipos de relación, integridad y consultas recursivas. | D02, D40 |
| Reobservación de no respondentes | Calidad, faltantes y auditoría | Recuperar evidencia de una parte de los no respondentes y evaluar sesgo de cobertura. | D10, D19 |
| Rescate de páginas faltantes por referencias entrantes | Procedencia y preservación | Reconstruir evidencia indirecta de una página con enlaces y textos de anclaje preservados. | D03, D10, D19 |
| Rescate y digitalización de observaciones originales | Calidad, faltantes y auditoría | Completar una base desde soportes originales y rastrear correcciones hasta el cuaderno, página o imagen. | D11, D12 |
| Resolución de entidades | Métodos de identidad | Vincular registros que apuntan al mismo referente bajo reglas y evidencia explícitas. | D01, D15, D22 |
| Reutilización adaptativa de conjuntos reservados | Calidad, faltantes y auditoría | Controlar la filtración producida por consultas repetidas en la validación de descubrimientos. | D20, D34, D35 |
| Revisión de evidencia con control de umbral | Calidad, faltantes y auditoría | Rastrear qué miembros cambian al variar filtros o instrumentos y revisar el efecto sobre la afirmación. | D37, D39, D40 |
| Revisión manual de enlace | Métodos de identidad | Adjudicar pares y grupos con sus fuentes, estados, actor y motivo de decisión. | D15 |
| Revisión por pares de software de rOpenSci | Calidad, faltantes y auditoría | Organizar revisión técnica y estadística previa a incorporar o publicar herramientas científicas. | D07, D30 |
| Schema diff | Método de comparación de esquemas | Comparación de esquemas versionados para detectar cambios de contrato en datos adquiridos. | D14, D21 |
| Segmentación de maquetación y orden de lectura | Calidad, faltantes y auditoría | Separar regiones, columnas, líneas y artículos, preservando su correspondencia visual. | D11, D12, D13 |
| Selección archivística de recursos web | Procedencia y preservación | Declarar criterios principales y auxiliares de incorporación, exclusiones y fecha de vigencia. | D03, D10, D12 |
| Selección por completitud de series | Calidad, faltantes y auditoría | Aplicar y documentar filtros de continuidad, homogeneidad, representatividad y calidad para una fuente. | D12 |
| SimHash | Métodos de identidad | Construir huellas binarias para buscar textos de peso de características similar. | D15, F05 |
| Tiempo de evento, publicación, captura y aceptación | Temporalidad y reconciliación | Separar relojes y precisiones para reconstruir cuándo ocurrió y cuándo se pudo conocer un cambio. | D15, D19, D37 |
| Tombstones (bajas explícitas) | Temporalidad y reconciliación | Representar eliminaciones y distinguirlas de pérdidas de cobertura o acceso. | D05, D21, D24, D37 |
| Transcripción diplomática | Calidad, faltantes y auditoría | Preservar el texto y ortografía originales como referencia de lectura frente a derivados normalizados. | D13, D19 |
| Transliteración con procedencia | Calidad, faltantes y auditoría | Conservar correspondencia entre grafía original y transcripción en otro sistema de escritura. | D13, D19 |
| UPSERT atómico | Temporalidad y reconciliación | Insertar o actualizar por clave explícita bajo concurrencia. | D15, D21, D37 |
| Validación de contrato por corpus adjudicado | Calidad, faltantes y auditoría | Conservar entradas, revisiones esperadas, desacuerdos y resultados medidos para comparar candidatos. | D15, D24, D34 |
| Validación por bloques temporales | Calidad, faltantes y auditoría | Reservar tramos de tiempo para probar reconstrucción y cambios sin contaminar la evaluación. | D06, D12 |
| Validación semántica de tablas extraídas | Protocolos y representación versionada | Validar que encabezados, notas y unidades se conserven al extraer celdas de diversas plantillas. | D11, D19 |
| Ventana incremental solapada | Temporalidad y reconciliación | Volver a leer períodos recientes para recuperar correcciones o eventos tardíos. | D05, D21, D31, D37, F34 |
| Versionado de tablas por snapshot | Almacenamiento, consulta y distribución | Consulta de un corte fijado y reconstrucción de salidas con política explícita de retención. | D15, D21, D28, F100 |
| Vistas coordinadas y brushing and linking | Grafos y evidencia relacional | Trazar las mismas unidades base entre vistas, conservando filtros, IDs y denominadores. | D08, D16, D40 |
| Word Error Rate (WER) | Calidad, faltantes y auditoría | Medir errores por palabra de referencia y contrastar el efecto de normalización y segmentación. | D12, D13 |

### Minería de datos y aprendizaje automático

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Agrupamiento espectral | Algoritmo de minería | Usar el espectro de una representación de similitud para separar grupos. | F16 |
| Agrupamiento jerárquico | Algoritmo de minería | Construir grupos anidados según distancia y enlace. | F16 |
| Agrupamiento por densidad | Algoritmo de minería | Detectar regiones densas y casos aislados con parámetros explícitos. | F16 |
| Ajuste adaptativo de tasa de aprendizaje | Método de aprendizaje a escala | Cambiar el paso de optimización según la señal de entrenamiento. | F173 |
| Análisis de causa raíz | Método de análisis | Comprobar hipótesis para atribuir una anomalía al proceso, a la evidencia o al método. | F90 |
| Análisis de cohortes | Método de análisis | Comparar grupos definidos por origen o momento y seguir su evolución. | F90 |
| Análisis de embudo | Método de análisis | Medir transiciones y pérdidas entre etapas de un proceso. | F90 |
| Análisis de estabilidad del agrupamiento | Método de minería | Repetir con nuevas semillas, muestras, escalados y parámetros para detectar pertenencias frágiles. | D06, D20 |
| Análisis de residuos | Método de minería | Estudiar desvíos respecto de una línea base o modelo. | D06, D20 |
| Análisis de rezagos | Método de minería | Comparar relaciones temporales atendiendo entidad, unidades, huecos y estacionalidad. | D06, D20 |
| Análisis exploratorio de datos (EDA) | Método de análisis | Perfilar datos y formular preguntas a partir de patrones observados. | D06, D20 |
| Aprendizaje no supervisado | Método de minería | Buscar estructura en observaciones sin etiquetas de objetivo. | F172 |
| Aprendizaje por refuerzo | Método de minería | Evaluar políticas bajo recompensas y decisiones sucesivas. | F25, F172 |
| Aprendizaje supervisado | Método de minería | Estimar una relación predicción–objetivo sobre datos etiquetados. | F172 |
| Apriori | Algoritmo de minería | Reducir candidatos usando la propiedad antimonótona del soporte. | D06, F16, F166 |
| Árboles de decisión | Método de minería | Modelar predicciones mediante particiones basadas en reglas. | F172 |
| Brier score | Método de minería | Medir el error cuadrático de predicciones probabilísticas. | D35 |
| Búsqueda aproximada de vecinos (ANN) | Algoritmo de minería | Limitar candidatos y medir lo que se pierde respecto del cálculo exacto. | D06, F16, F166 |
| Calibración predictiva | Método de minería | Comparar probabilidades emitidas con las frecuencias observadas. | D06, D20 |
| Compresión y cuantización de modelos | Método de minería | Reducir memoria o cómputo supervisando el impacto sobre el resultado. | F173 |
| Conciliación de métricas | Método de análisis | Explicar discrepancias entre preguntas, denominadores, granos y fuentes. | F90 |
| Conjuntos frecuentes | Algoritmo de minería | Contar combinaciones por transacción, población y ventana. | D06, F16, F166 |
| Control óptimo | Método de predicción y decisión | Seleccionar acciones secuenciales según un objetivo y una dinámica. | F25 |
| Descenso de gradiente estocástico (SGD) | Método de minería | Utilizar gradientes estimados con ejemplos o lotes de ejemplos. | F173 |
| Detección contextual de anomalías | Método de minería | Comparar con referencias específicas por período o grupo. | D06, D20 |
| Detección de deriva de datos | Método de minería | Medir cambios en la distribución, el proceso de medición o el desempeño. | D03, D06, D20, D21 |
| Detección de fuga de información | Método de minería | Excluir predictores o cruces inaccesibles en el momento real de predicción. | F75 |
| Detección de novedades | Método de minería | Buscar observaciones nuevas incompatibles con el patrón de entrenamiento. | D06, D20 |
| Entrenamiento distribuido | Método de minería | Repartir la optimización entre nodos con medición de comunicación y rendimiento. | F173 |
| Evaluación contra línea base | Método de minería | Medir si un método aporta más que un comparador simple declarado. | D06, D20 |
| Filtrado colaborativo | Algoritmo de minería | Recomendar elementos desde patrones de interacciones compartidas. | F166, F170 |
| FP-Growth | Algoritmo de minería | Extraer conjuntos frecuentes a partir de un árbol de patrones. | F16, F94 |
| Hashing sensible a la localidad (LSH) | Algoritmo de minería | Hacer probable la coincidencia de candidatos similares. | D06, D15, F16, F166 |
| Isolation Forest | Método de minería | Detectar anomalías multivariadas según su facilidad de aislamiento. | D06, D20 |
| K-means | Algoritmo de minería | Particionar observaciones que pueden representarse por centroides. | F16 |
| Línea base estacional | Método de minería | Medir cambios respecto de patrones periódicos comparables. | D06, D20 |
| MapReduce | Algoritmo de minería | Distribuir cálculos como operaciones de transformación, agrupación y reducción. | F166 |
| Mediana y desviación absoluta mediana (MAD) | Método de minería | Construir una referencia robusta frente a extremos. | D06, D20 |
| Métodos de ensamble | Método de predicción y decisión | Combinar predictores y comparar rendimiento con sus componentes. | F25 |
| Minería de patrones secuenciales | Algoritmo de minería | Encontrar ordenamientos recurrentes con separación por entidad y por tiempo. | D06, F16, F166 |
| MinHash | Algoritmo de minería | Estimar similitud de Jaccard con firmas de conjuntos. | D06, D15, F16, F166 |
| Minilotes (mini-batches) | Método de aprendizaje a escala | Estimar actualizaciones con conjuntos acotados de observaciones. | F173 |
| Modelos bayesianos jerárquicos | Método de predicción y decisión | Compartir información entre grupos mientras se estima su heterogeneidad. | F25 |
| Modelos de recomendación por factores latentes | Algoritmo de minería | Representar preferencias y atributos con factores aprendidos. | F166 |
| Modelos estratificados | Método de minería | Comparar relaciones dentro de grupos con composiciones diferentes. | D06, D20 |
| Naive Bayes | Método de minería | Clasificar mediante probabilidades condicionales y un supuesto de independencia entre atributos. | F172 |
| Optimización de hiperparámetros | Método de aprendizaje a escala | Buscar configuraciones bajo un criterio y presupuesto comparables. | F173 |
| Optimización estocástica | Método de minería | Ajustar modelos con aproximaciones por submuestras. | F173 |
| Particiones por tiempo, sitio, entidad o red | Método de minería | Evaluar generalización sin mezclar unidades dependientes. | D06, D20 |
| PELT | Método de minería | Detectar múltiples puntos de cambio optimizando una función de costo penalizada. | D06, D20 |
| Pronóstico de series temporales | Método de minería | Estimar resultados futuros con cortes y horizontes reproducibles. | D06, D20 |
| Puntos de cambio | Método de minería | Localizar rupturas en un régimen temporal. | D06, D20 |
| Q-learning | Método de minería | Aprender valores de acciones a partir de interacciones observadas. | F25 |
| Redes neuronales | Método de minería | Ajustar representaciones no lineales a partir de capas de transformaciones. | F172 |
| Registro de búsqueda analítica | Método de análisis | Anotar ramas, filtros, hipótesis y resultados nulos de la exploración. | D06, D20 |
| Reglas de asociación | Algoritmo de minería | Medir soporte, confianza y elevación respecto de la frecuencia base. | D06, F16, F166 |
| Regresión lineal | Método de minería | Cuantificar cambios de una respuesta mediante predictores y supuestos declarados. | D35, F172 |
| Regresión logística | Método de minería | Modelar probabilidades de un resultado discreto. | F172 |
| Segmentación | Método de análisis | Comparar grupos por perfiles o comportamiento con definiciones explícitas. | F90 |
| Selección de variables | Método de minería | Elegir atributos pertinentes y buscar dependencia con el objetivo que invalide la evaluación. | F75 |
| Shingling | Algoritmo de minería | Representar documentos como conjuntos de secuencias contiguas para comparar contenido. | D06, D15, F16, F166 |
| Síntesis de hallazgos | Método de análisis | Agrupar resultados y asociarlos con evidencia, pregunta y decisión. | F90 |
| Sistemas de recomendación | Algoritmo de minería | Estimar relevancia por contenido o interacción. | F166 |
| Submuestreo para cómputo a escala | Método de aprendizaje a escala | Estimar cantidades sobre una fracción del universo y evaluar el error. | F173 |
| Tablas de contingencia | Método de minería | Contabilizar frecuencias conjuntas y marginales bajo un mismo denominador. | D06, D20 |
| Thompson sampling | Método de predicción y decisión | Seleccionar acciones muestreando creencias sobre sus resultados. | F25 |
| Transformers | Método de aprendizaje a escala | Aprender representaciones secuenciales mediante mecanismos de atención. | F173 |
| Validación cruzada | Método de minería | Evaluar rendimiento fuera de muestra usando particiones reproducibles. | D06, F172 |

### Investigación, inferencia, simulación y decisiones

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Accuracy, precisión, recall y F1 | Método de evaluación | Evaluar clasificación desde acierto total y aciertos por clase. | F76, F78 |
| Ajuste por causas comunes | Diseño estadístico e inferencia | Buscar variables previas para cerrar caminos de confusión compatibles con el diseño. | D19, D35, D37, F25 |
| Aleatorización estratificada o por conglomerados | Diseño estadístico e inferencia | Alinear la intervención y su evaluación con la agrupación de las unidades. | D19, D35, D37, F25 |
| Análisis de sensibilidad a confusión omitida | Diseño estadístico e inferencia | Cuantificar qué fuerza tendría que tener un confusor para cambiar la conclusión. | D19, D35, D37, F25 |
| Análisis de sensibilidad de escenarios | Método de modelado y decisión | Variar supuestos y parámetros y comprobar dónde cambia la acción preferida. | D20, D36 |
| Análisis de subcobertura | Diseño estadístico e inferencia | Estimar qué parte del universo quedó fuera o con observación desigual. | D19, D35, D37, F25 |
| Análisis dimensional | Método de investigación científica | Comprobar compatibilidad de unidades a lo largo de un cálculo. | F89 |
| Análisis por casos completos | Diseño estadístico e inferencia | Delimitar qué estimación producen las filas observadas en todas las variables requeridas. | D10, D19, D35 |
| Arquitectura de información | Método de investigación | Diseñar navegación por problemas de investigación y referencias reutilizables. | D03 |
| Asignación aleatoria | Diseño estadístico e inferencia | Definir un contraste cuyo mecanismo de asignación puede verificarse. | D19, D35, D37, F25 |
| Automatización analítica recurrente | Método de revisión | Volver a ejecutar componentes acordados de un sistema de análisis. | F178 |
| Bonferroni | Diseño estadístico e inferencia | Ajustar el umbral por el número de comparaciones. | F25, F75 |
| Bootstrap (remuestreo) | Diseño estadístico e inferencia | Estimar variabilidad empírica por reextracción con un diseño acorde a la dependencia. | F25 |
| Capas de realidad y perspectivas | Método de medición | Representar cada lectura por fenómeno, unidad, universo, fecha válida, fecha de observación, escala, representación y criterio de correspondencia. | D19, D37 |
| Censura por intervalo | Diseño estadístico e inferencia | Acotar el momento de una publicación o cambio entre observaciones. | D19, D35, D37, F25 |
| Chequeo de desbalance de asignación (SRM) | Diseño estadístico e inferencia | Verificar si las proporciones observadas de variantes son incompatibles con el diseño. | F79 |
| Comparación de escenarios | Método de modelado y decisión | Mantener insumos y supuestos versionados y estudiar diferencias por acción. | D20, D36 |
| Comparación de marcos de cobertura | Método de medición | Registrar qué unidades agrega o pierde cada marco y reconciliar con referencias independientes. | D19, D37 |
| Comparación de modelos rivales | Método de modelado y decisión | Buscar qué observación distingue explicaciones compatibles. | D20, D36 |
| Control de la tasa de falsos descubrimientos (FDR) | Diseño estadístico e inferencia | Acotar la proporción esperada de falsos positivos entre resultados declarados. | D19, D35, D37, F25 |
| Control negativo | Diseño estadístico e inferencia | Probar un resultado que comparte sesgos plausibles y no puede responder a la intervención. | D15, D19, D34, D35, D37, F25 |
| Corrección por comparaciones múltiples | Diseño estadístico e inferencia | Adaptar el contraste a la cantidad de hipótesis o subgrupos examinados. | D19, D35, D37, F25 |
| Correlación de Pearson | Método de evaluación | Cuantificar asociación lineal. | F76, F78 |
| Costo de equivocarse | Método de modelado y decisión | Cuantificar la pérdida de tomar una acción bajo distintos estados del mundo. | D20, D36 |
| CRISP-DM | Método de investigación | Organizar comprensión del problema y los datos, preparación, modelado, evaluación y despliegue. | D03 |
| Curvas ROC y precisión-recall | Método de evaluación | Evaluar el rendimiento de umbrales y rankings de predicción. | F76, F78 |
| Datos faltantes MCAR, MAR y MNAR | Diseño estadístico e inferencia | Distinguir supuestos sobre el proceso que oculta observaciones. | D10, D19, D35, D37, F25 |
| Diagnóstico de pretrends | Diseño estadístico e inferencia | Examinar trayectorias previas al contraste causal con atención a la potencia. | D35 |
| Diátaxis | Método de documentación | Organizar documentación según tutorial, procedimiento, referencia y explicación. | D03, F30 |
| Diferencias en diferencias (DiD) | Diseño estadístico e inferencia | Comparar variaciones temporales entre grupos bajo supuestos explícitos. | D35 |
| Discontinuidad en regresión (RDD) | Diseño estadístico e inferencia | Estimar un efecto local a partir de un umbral que determina la asignación. | D35 |
| Diseño cruzado (crossover) | Método de investigación científica | Alternar intervenciones dentro de unidades con control de orden. | F89 |
| Diseño de muestreo | Diseño estadístico e inferencia | Definir selección, unidades y unidades elegibles para la inferencia. | D19, D35, D37, F25 |
| Diseño factorial y factorial fraccional | Método de investigación científica | Medir factores e interacciones con conjuntos completos o reducidos de combinaciones. | F89 |
| Diseño secuencial | Método de investigación científica | Incorporar reglas de evaluación durante la acumulación de datos. | F89 |
| Diseños cuasiexperimentales | Diseño estadístico e inferencia | Usar reglas, tiempos o cambios de política como base de comparación. | D19, D35, D37, F25 |
| Equivalencia observacional | Diseño estadístico e inferencia | Comparar mecanismos distintos capaces de producir la misma evidencia. | D19, D35, D37, F25 |
| Estimación por intención de tratar (ITT) | Diseño estadístico e inferencia | Comparar por la asignación original incluso cuando no se cumple la exposición asignada. | D35 |
| Estimando causal | Diseño estadístico e inferencia | Definir intervención, unidad, población, horizonte y desenlace del efecto. | D19, D35, D37, F25 |
| Experimentos A/B | Diseño estadístico e inferencia | Comparar variantes con unidad de asignación, métrica y umbral declarados. | F75, F90 |
| Exploración y confirmación en reserva | Diseño estadístico e inferencia | Contrastar en datos que no intervinieron en la búsqueda. | D19, D35, D37, F25 |
| Fechas placebo | Diseño estadístico e inferencia | Repetir el contraste en un período en que el efecto propuesto no debería aparecer. | D19, D35, D37, F25 |
| Flujo con perfilado, limpieza, análisis y controles | Método de revisión | Separar las etapas analíticas y agregar verificaciones antes de comunicar resultados. | F178 |
| Grafos causales dirigidos acíclicos (DAG) | Diseño estadístico e inferencia | Representar supuestos causales, caminos de confusión, colisionadores y mediadores. | D19, D35, D37, F25 |
| Identificabilidad de parámetros | Método de modelado y decisión | Evaluar si parámetros distintos pueden producir la misma observación. | D20, D36 |
| Identificación del mecanismo de observación | Método de medición | Evaluar qué evidencia separa un cambio real de cambios de visibilidad, fuente o instrumento. | D19, D37 |
| Identificación parcial (cotas de Manski) | Diseño estadístico e inferencia | Calcular el conjunto de valores compatibles con los datos y supuestos. | D11, D19, D35, D37, F25 |
| Imputación múltiple | Diseño estadístico e inferencia | Propagar incertidumbre combinando varios conjuntos de valores plausibles. | D10, D19, D35 |
| Imputación simple | Diseño estadístico e inferencia | Completar un faltante con un valor estimado conservando su carácter derivado. | D10, D12, D19, D35 |
| Índice de estabilidad poblacional (PSI) | Método de evaluación | Estimar diferencias entre distribuciones de referencia y actuales. | F76, F78 |
| Inferencia bayesiana | Diseño estadístico e inferencia | Actualizar incertidumbre usando una distribución previa y evidencia observada. | D36, F25 |
| Información mutua | Método de evaluación | Medir dependencia estadística entre atributos y objetivo. | F76, F78 |
| Informe ad hoc en slides | Método de revisión | Entregar una síntesis puntual en formato de presentación. | F178 |
| Interferencia y difusión | Diseño estadístico e inferencia | Modelar cómo la exposición propia y vecina puede cambiar los resultados. | D19, D35, D37, F25 |
| Intervalo de Wilson | Diseño estadístico e inferencia | Cuantificar incertidumbre para una proporción. | D40, F79 |
| Intervalos de confianza | Diseño estadístico e inferencia | Cuantificar incertidumbre muestral según el diseño o modelo estadístico. | D19, D35, D37, F25 |
| KDD (Knowledge Discovery in Databases) | Método de investigación | Articular selección, preparación, minería e interpretación iterativas. | D03 |
| Localización de instalaciones | Método de modelado y decisión | Comparar ubicaciones, demanda, desplazamientos y capacidades disponibles. | D07, D20 |
| MAE, MSE, RMSE y R² | Método de evaluación | Evaluar errores y ajuste en predicción numérica. | F76, F78 |
| Marco de observación | Diseño estadístico e inferencia | Distinguir universo de interés, fuentes conocidas, observables, adquiridas e interpretables. | D13, D19, D35, D37, F25 |
| Matriz de confusión | Método de evaluación | Contabilizar aciertos y errores por clase. | F76, F78 |
| Maximización de cobertura | Método de modelado y decisión | Optimizar la población o demanda cubierta dadas las restricciones. | D20, D36 |
| Medición explícita de latencia de notificación o captura | Método de medición | Medir cuánto tarda en aparecer un evento y cuánto demora el observatorio en detectarlo. | D19, D37 |
| Minimización de distancia o costo | Método de modelado y decisión | Buscar asignaciones con menor desplazamiento o costo agregado. | D20, D36 |
| Minimización de pérdida esperada | Método de modelado y decisión | Elegir una acción según distribución de resultados y costo de equivocarse. | D20, D36 |
| Muestreo estratificado | Diseño estadístico e inferencia | Separar grupos con cobertura, composición o dinámica distintas. | D10, D11, D13, D15, D19, D35, D37, F25 |
| Muestreo por bloques | Diseño estadístico e inferencia | Representar dependencia por sitio, red, organización o período. | D19, D35, D37, F25 |
| Optimización bajo restricciones | Método de modelado y decisión | Buscar una función objetivo respetando condiciones de presupuesto o capacidad. | D20, D36 |
| Paradoja de Simpson | Diseño estadístico e inferencia | Examinar inversiones entre relaciones agregadas y estratificadas. | D19, D35, D37, F25 |
| Potencia, tamaño muestral y efecto mínimo detectable | Diseño estadístico e inferencia | Dimensionar experimentos con pérdidas y magnitudes relevantes. | F75 |
| Predicción performativa | Diseño estadístico e inferencia | Evaluar efectos de las decisiones inducidas por un pronóstico sobre los datos futuros. | D19, D35, D37, F25 |
| Prerregistro de hipótesis y decisiones | Diseño estadístico e inferencia | Fijar qué se verifica y cómo se evalúa antes de revisar la evidencia confirmatoria. | D19, D20, D35, D37, F25 |
| Presupuesto de incertidumbre GUM | Método de investigación científica | Combinar contribuciones de incertidumbre de medición con su procedencia. | F89 |
| Privacidad diferencial | Diseño estadístico e inferencia | Medir la divulgación atribuible a la contribución de una unidad en un análisis liberado. | F25 |
| Programación lineal y programación entera | Método de modelado y decisión | Formular problemas de decisión con variables continuas, discretas y restricciones específicas. | D20, D36 |
| Prueba chi-cuadrado | Diseño estadístico e inferencia | Comparar conteos en tablas con supuestos de frecuencia esperada. | F79 |
| Prueba de dos proporciones (z) | Diseño estadístico e inferencia | Comparar frecuencias entre dos grupos con supuestos comprobables. | F75 |
| Prueba de Kolmogórov–Smirnov (KS) | Método de evaluación | Medir la mayor separación entre distribuciones acumuladas. | F76, F78 |
| Prueba de Mann–Whitney | Diseño estadístico e inferencia | Comparar rangos entre dos grupos. | F79 |
| Prueba t de Welch | Diseño estadístico e inferencia | Comparar medias sin exigir igualdad de varianzas. | F79 |
| Prueba t pareada | Diseño estadístico e inferencia | Comparar medidas vinculadas de una misma unidad. | F79 |
| Pruebas por permutación | Diseño estadístico e inferencia | Construir distribuciones nulas con reasignación compatible con el diseño. | D19, D35, D37, F25 |
| Registro y promoción de modelos | Método de evaluación | Comparar versiones de modelos y conservar la decisión de despliegue. | F76, F78 |
| Resultados potenciales | Diseño estadístico e inferencia | Representar resultados bajo tratamientos alternativos. | D19, D35, D37, F25 |
| Revisión de afirmaciones analíticas | Método de integridad analítica | Verificar que causalidad, magnitud, unidad y alcance del texto se sostienen con los datos. | F77 |
| Revisión de literatura y gestión de citas | Método de investigación científica | Localizar antecedentes y conservar el vínculo entre afirmación y fuente. | F89 |
| Robustez a especificaciones alternativas | Diseño estadístico e inferencia | Variar ventanas, unidades, soporte e imputaciones y conservar qué cambió. | D35, D39 |
| ROC-AUC y precisión promedio (AP) | Método de evaluación | Resumir la discriminación y el ranking evaluado. | F76, F78 |
| Simulación basada en agentes | Método de modelado y decisión | Representar reglas y heterogeneidad de agentes en escenarios configurables. | D07 |
| Simulación de eventos discretos | Método de modelado y decisión | Modelar evolución mediante eventos que cambian estados del sistema. | D07 |
| Simulación Monte Carlo | Método de modelado y decisión | Propagar incertidumbre explorando realizaciones de los parámetros. | D07, D36 |
| Sistemas dinámicos y ecuaciones diferenciales | Método de modelado y decisión | Estudiar trayectorias de estado bajo reglas y parámetros definidos. | D07 |
| Soporte común (positividad) | Diseño estadístico e inferencia | Comprobar que las alternativas tienen datos comparables en la población analizada. | D19, D35, D37, F25 |
| Tamaño del efecto | Diseño estadístico e inferencia | Medir la magnitud de la diferencia para interpretación y decisión. | F79 |
| Validación de simulación contra observaciones | Método de modelado y decisión | Comprobar si un modelo reproduce regularidades pertinentes en datos independientes. | D20, D36 |
| Valor de la información | Método de modelado y decisión | Priorizar una observación por cuánto puede mejorar una decisión después de su costo. | D20, D36 |
| Verificación de cifras en informes | Método de integridad analítica | Cruzar porcentajes, cambios, dirección y magnitud publicados con los resultados correspondientes. | F77 |
| Vigencia y vida media de un hallazgo | Diseño estadístico e inferencia | Definir señales y plazos de revisión ante cambios de régimen. | D19, D35, D37, F25 |

### Interoperabilidad, visualización, redes y territorio

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Análisis de redes | Método de redes y territorio | Medir relaciones observadas conservando procedencia, dirección, vigencia y peso. | D06, D16, D40, F165 |
| Análisis local de concentración espacial (LISA) | Método de redes y territorio | Buscar concentraciones y contrastes locales con criterios espaciales definidos. | D16, D20, D40 |
| Autocorrelación espacial | Método de redes y territorio | Evaluar dependencia territorial entre observaciones con vecindad explícita. | D06, D16, D40, F165 |
| Brushing and linking | Método de visualización | Resalta o filtra entidades equivalentes en varias vistas a partir de una selección gráfica directa. | D16, D40 |
| Caminatas aleatorias en grafos | Método de redes y territorio | Representar vecindades o difusión mediante recorridos probabilísticos. | F165 |
| Camino mínimo de Dijkstra | Método de redes y territorio | Calcular distancias sobre un grafo con pesos no negativos. | D20 |
| Centralidad | Método de redes y territorio | Comparar posiciones según el significado de enlaces y el criterio elegido. | D06, D16, D40, F165 |
| Comparación de escenarios y sensibilidad visual | Método de visualización | Contrasta trayectorias, bandas y paneles cuando pueden cambiar supuestos o parámetros relevantes. | D16, D40 |
| Contratos de esquema y semántica | Método de interoperabilidad | Fija clave, tipos, nulos, categorías, unidades, fechas, CRS y orden para controlar el intercambio. | D17, D22 |
| Coordenadas paralelas | Método de visualización | Compara perfiles multivariables mediante ejes conectados y selección de casos. | D08, D16 |
| Correspondencia espacial entre capas | Método de redes y territorio | Registrar las reglas que vinculan unidades de distintas delimitaciones. | D06, D16, D40, F165 |
| Densidad espacial suavizada | Método de redes y territorio | Examinar una intensidad territorial controlando ancho de banda. | D40 |
| Descubrimiento visual de conocimiento | Método de visualización | Organiza un ciclo en que una observación gráfica modifica la pregunta y deriva en un control comprobable. | D16 |
| Detección de comunidades | Método de redes y territorio | Buscar conectividad diferencial con una definición de grupo y controles. | D06, D16, D40, F165 |
| Diagrama Sankey | Método de visualización | Muestra flujos cuantificados mediante enlaces cuya anchura representa la magnitud. | D08, D40 |
| Dispersión 2D o 3D enlazada | Método de visualización | Visualiza una proyección multidimensional y permite volver a los atributos originales de cada punto. | D16 |
| Embeddings de grafos | Método de redes y territorio | Representar nodos y relaciones en espacios vectoriales para aprender o recuperar. | F165 |
| Estadística de barrido espacial (Kulldorff) | Método de redes y territorio | Contrastar concentraciones considerando la búsqueda en múltiples regiones. | D40 |
| Estandarización de tasas y ponderación por denominador | Método de redes y territorio | Hacer comparables estadísticas de población y escala diferentes. | D06, D16, D40, F165 |
| Exploración visual de datos | Método de visualización | Usa vistas para encontrar preguntas verificables y regresar a los registros que las motivaron. | D16, D20 |
| Filtros cruzados (cross-filter) | Método de visualización | Comparte predicados entre vistas y verifica la población que participa en cada recálculo. | D04, D16, D40 |
| Gráfico radar multidimensional | Método de visualización | Representa varios atributos de pocos perfiles sobre ejes radiales. | D08 |
| Gráfico ridgeline | Método de visualización | Apila curvas de distribución para comparar períodos o grupos. | D08, D16 |
| Grafo de relaciones | Método de visualización | Muestra nodos y aristas con identidad, tipos, pesos y respaldo de cada vínculo. | D16, D40 |
| Heatmap agrupado con dendrograma | Método de visualización | Ordena una matriz por similitud y muestra la jerarquía utilizada para formar bloques visibles. | D16 |
| Heatmap matricial | Método de visualización | Codifica celdas de una matriz mediante intensidad para examinar concentraciones y perfiles. | D08, D16, D40 |
| Isócronas | Método de redes y territorio | Delimitar territorios alcanzables según tiempos de desplazamiento. | D16, D20, D40 |
| Lectura por bloques | Método de interoperabilidad | Procesa archivos en lotes de memoria controlada y valida el esquema y los invariantes globales. | D22 |
| Línea temporal de revisiones | Método de visualización | Proyecta estados de la evidencia distinguiendo cuándo ocurrió el fenómeno y cuándo cambió su interpretación. | D16 |
| Lineup gráfico | Método de visualización | Examina una figura observada colocándola entre gráficos comparables generados bajo un nulo explícito. | D16, D40 |
| Mapa coroplético | Método de visualización | Colorea unidades geográficas según una tasa o magnitud con denominadores y escala declarados. | D40 |
| Mapa de densidad | Método de visualización | Muestra concentración espacial de puntos o pesos con una escala y radio de suavizado explícitos. | D08, D16, D40 |
| Mapa de isócronas | Método de visualización | Representa áreas alcanzables en una red dentro de tiempos de viaje definidos. | D16 |
| Mapa de puntos geocodificados | Método de visualización | Muestra ubicaciones individuales que pueden cotejarse con sus entidades y precisión espacial. | D40 |
| Matriz de adyacencia | Método de visualización | Representa presencia o peso de enlaces con una celda para cada par de nodos. | D40 |
| Matriz origen–destino | Método de visualización | Permite consultar la magnitud de flujos entre pares y conciliar los totales. | D40 |
| Minería visual de datos | Método de visualización | Combina instrumentos interactivos y derivados analíticos para localizar estructuras y excepciones. | D16 |
| Moran local | Método de redes y territorio | Medir asociación entre observaciones próximas con una matriz de vecindad explícita. | D40 |
| PageRank | Método de redes y territorio | Estimar importancia de nodos mediante transiciones en la red. | F165, F166 |
| Pequeños múltiples | Método de visualización | Repite codificaciones comparables en paneles para observar grupos, distribuciones o escenarios. | D16 |
| Predicción de enlaces | Método de redes y territorio | Estimar relaciones futuras o faltantes con cortes temporales válidos. | F165 |
| Problema de la unidad espacial modificable (MAUP) | Método de redes y territorio | Medir sensibilidad de un resultado a la agregación o redefinición de límites. | D06, D16, D40, F165 |
| Procesos aislados con intercambio por archivos | Método de interoperabilidad | Ejecuta cada lenguaje en su propio ambiente y conserva artefactos, esquema y recibos en la frontera. | D07, D17 |
| Proyección de grafos bipartitos | Método de redes y territorio | Construir una red de un tipo de entidad a partir de vínculos con otro. | D06, D16, D40, F165 |
| Proyección y filtrado en Parquet | Método de interoperabilidad | Reduce las columnas y filas leídas antes de materializar un recorte analítico. | D07, D22 |
| Prueba de ida y vuelta entre lenguajes | Método de interoperabilidad | Lee y reescribe un corpus patrón en ambas direcciones y compara claves, tipos y valores. | D17 |
| Publicación desde artefactos versionados | Método de interoperabilidad | Renderiza documentos a partir de insumos con versión y verifica resultados y dependencias. | D07, D17, D28 |
| Puente en el mismo proceso | Método de interoperabilidad | Invoca rutinas de otro lenguaje en una sesión acoplada y exige equivalencia de tipos y versiones. | D17 |
| Puente entre procesos por TCP | Método de interoperabilidad | Intercambia datos de un intérprete a un proceso Julia conectado por una interfaz serializada. | D17 |
| Razón observados/esperados | Método de redes y territorio | Comparar conteos contra una referencia que incorpora exposición. | D40 |
| Red temporal y cortes de grafo | Método de visualización | Representa aparición, continuidad o desaparición de relaciones a lo largo del tiempo. | D16, D40 |
| Redes neuronales sobre grafos (GNN) | Método de redes y territorio | Aprender con la estructura y atributos de nodos y aristas. | F165 |
| Redes temporales | Método de redes y territorio | Conservar la secuencia de aristas y comprobar caminos con orden temporal. | D06, D16, D40, F165 |
| Replay de una selección visual | Método de visualización | Recupera datos, predicados, versiones y miembros que sostenían una observación dentro de la vista. | D26, D40 |
| Resultados hipotéticos (Hypothetical Outcome Plots) | Método de visualización | Muestra realizaciones de una distribución para comunicar incertidumbre en comparaciones. | D16, D40 |
| Serie temporal con bandas | Método de visualización | Representa una trayectoria junto con intervalos que deben declarar qué incertidumbre o dispersión expresan. | D16, D17, D40 |
| Trayectorias de escenarios | Método de visualización | Dibuja realizaciones de una simulación con supuestos y grupos que permiten compararlas. | D08, D16 |
| Validación de aristas contra registros primarios | Método de redes y territorio | Auditar enlaces, alternativas de unión y efecto de vistas creadas por proyección. | D06, D16, D40, F165 |
| Validación de cardinalidad en cruces | Método de interoperabilidad | Comprueba unicidad, correspondencias, claves nulas y membresías al combinar tablas. | D22 |
| Validación espacial por bloques | Método de redes y territorio | Contrastar en áreas retenidas y preservar estructura de dependencia al permutar. | D06, D16, D40, F165 |
| Vistas coordinadas | Método de visualización | Vincula mapas, series, grafos y tablas mediante universos, filtros o selecciones compartidos. | D16, D40 |
| Visual Analytics | Método de visualización | Integra análisis computacional, interacción visual y razonamiento durante una investigación. | D14, D16 |
| Visualización científica | Método de visualización | Dibuja estructuras físicas, superficies, campos, volúmenes e incertidumbres de un fenómeno. | D16 |
| Visualización de información | Método de visualización | Representa datos abstractos para comparar, localizar, relacionar y explorar. | D16 |

### Metaobservación y evolución

| Nombre | Tipo | Para qué aparece | Fuentes |
| --- | --- | --- | --- |
| Atribución de cambios por niveles | Método de metaobservación | Contrastar realidad, publicación, instrumento, método, conocimiento y propósito. | D03, D28, D30, D39, D49 |
| Benchmark reproducible y regresiones | Método de metaobservación | Comparar candidata y vigente con el mismo universo, métrica, datos y presupuesto. | D03, D28, D30, D39, D49 |
| Divulgación progresiva (progressive disclosure) | Método de metaobservación | Cargar instrucciones y referencias cuando la tarea requiere su detalle. | F02 |
| Evaluación adversaria de hallazgos | Método de metaobservación | Probar explicaciones de cobertura, captura, dependencia y método con capacidad de refutación. | D35 |
| Evaluación con y sin skill | Método de metaobservación | Comparar ejecuciones bajo el mismo pedido, configuración, herramientas y datos. | D03, D28, D30, D39, D49 |
| Evaluación de activación de skills | Método de metaobservación | Medir selección automática en la biblioteca real con pedidos pertinentes y competidores. | D03, D28, D30, D39, D49 |
| Evaluación de impacto por grafo de dependencias | Método de metaobservación | Seguir qué datasets, métodos, hallazgos y publicaciones dependen de una pieza cambiada. | D03, D28, D30, D39, D49 |
| Exploración adaptativa con presupuesto | Método de metaobservación | Elegir análisis a partir de pistas y registrar tanto decisiones como descartes. | D20 |
| Exploración de iniciativa compartida | Método de metaobservación | Dejar que personas y agentes orienten análisis, vistas y preguntas, registrando sus aportes. | D20 |
| Metaobservación | Método de metaobservación | Examinar capacidades, pérdidas y supuestos a lo largo de fuentes, lectores, captura, preservación, transformación, validación, minería, conocimiento y visualización. | D03, D27, D28, D30, D39, D49 |
| Pruebas centinela de fuentes y métodos | Operación, datos y trazabilidad | Reejecución acotada de casos críticos para vigilar deriva de contrato, dependencia o criterio. | D09, D14, D30 |
| Pruebas de deriva de proveedor | Operación, datos y trazabilidad | Comparación de cambios de versión y dependencias en un corpus de control antes de promoverlos. | D09, D14, D30 |
| Registro versionado de dependencias | Orquestación y reproducibilidad | Fijación de bibliotecas, imágenes de sistema y opciones necesarias para repetir una extracción. | D17, D30 |
| Reprocesamiento histórico selectivo | Método de metaobservación | Recalcular el corte afectado preservando evidencia y resultados publicados. | D03, D28, D30, D39, D49 |
| Reproducción con la misma evidencia | Método de metaobservación | Ejecutar versiones sobre capturas idénticas para atribuir diferencias al lector o al método. | D03, D28, D30, D39, D49 |
| Revisión independiente de evidencia | Método de metaobservación | Auditar si otras fuentes comparten los mismos errores antes de atribuir respaldo. | D35, D36 |
| Rollback a la última versión validada | Operación, datos y trazabilidad | Restauración de estado publicable asociado a capturas y reglas verificadas tras una regresión. | D21, D30, D37 |
| Validación cruzada de perspectivas del observatorio | Método de metaobservación | Recalcular bajo unidades, escalas, períodos y correspondencias explícitas y registrar desacuerdos. | D03, D28, D30, D39, D49 |
| Versionado de hipótesis y hallazgos | Método de metaobservación | Registrar evidencia, estado, hipótesis rivales, vigencia, dependencia y motivo de revisión. | D03, D28, D30, D39, D49 |
| Vigilancia tecnológica y científica | Método de metaobservación | Rastrear versiones, incompatibilidades, literatura, cambios de método y nuevas fuentes. | D03, D28, D30, D39, D49 |

---

[Mapa](../../../../MAPA.md) · doc.37dc08c7e758ae
