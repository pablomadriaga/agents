# Identificabilidad, continuidad y recálculo de observaciones

[Adquisición y recibo](../observacion.md) · [Decisión e impacto](../impacto.md) · [Investigación de monitoreo](../../investigacion-observatorios/monitoreo-incremental.md)

Una alerta prueba una diferencia entre observaciones comparables en el nivel medido. Para ubicar el cambio, reproducí la cadena por etapas. Para atribuirlo al fenómeno, exigí evidencia capaz de dar resultados distintos bajo los mecanismos rivales. Entregá la mejor afirmación que se sostiene, su alcance y la comprobación pendiente que podría cambiar la decisión.

## Identificar qué cambió

### Modelo de observación

Fijá antes de comparar el universo `U`, la unidad y su identidad, el período de vigencia `t`, el conjunto de versiones disponibles al corte `c`, la definición del indicador y la decisión que este informa. Una cadena de observación puede representarse así.

```text
X(t)       estado del fenómeno en U durante t
B(t,p)   = P_p(X(t), M_pub)          representación en la revisión p del publicador
E(t,p,o) = C_o(B(t,p), M_cap)        evidencia de la captura o
Z        = L_l(E(t,p,o), M_lec)      registros extraídos con el lector l
D        = T_d(Z)                    datos preparados con la transformación d
Y        = Q_q(D)                    medición o afirmación con la definición q
```

`M_pub`, `M_cap` y `M_lec` indican qué unidad, campo o período resulta observable en cada etapa. Las etapas también pueden introducir errores de valor, unidades o identidad. En una lectura entre fechas pueden cambiar a la vez `X`, las máscaras, la publicación y las versiones de `C`, `L`, `T` o `Q`. Una consulta que pasa de contar «expedientes emitidos» a «expedientes vigentes» cambia la cantidad buscada. Una relación entre entidades puede cambiar incluso cuando los atributos que se miraban permanecen iguales.

Sea `θ` la cantidad o afirmación de interés y `O` toda la evidencia disponible, incluidos hashes, avisos, denominadores y controles. `θ` está identificada dentro de la familia de mecanismos admitidos si, para cada par de mecanismos con la misma distribución de `O`, ambos implican el mismo valor de `θ`. En una traza determinista alcanza con construir dos mecanismos compatibles con toda la traza que impliquen valores distintos para refutar la identificación puntual. Un intervalo con los valores compatibles es una salida válida. El error muestral se estudia después de fijar qué queda identificado y bajo qué supuestos. [Mohan, Pearl y Tian, *Graphical Models for Inference with Missing Data*, §3](https://proceedings.neurips.cc/paper/2013/file/0ff8033cf9437c213ee13937b1c4c455-Paper.pdf#page=4) · [Manski, *Identification Problems in the Social Sciences*](https://ageconsearch.umn.edu/record/292716/files/uwmad-0066.pdf#page=2)

### Contraejemplo con idénticas claves, bytes y metadatos

Un registro de habilitaciones tiene un padrón de 100 claves fijas. Una inspección inicial verificó que las 100 estaban activas. La siguiente descarga devuelve exactamente las claves `001` a `060`, con idénticos valores y metadatos en los dos mundos siguientes. El endpoint lista las habilitaciones activas visibles, termina la paginación y carece de totales esperados y bajas explícitas.

| Mecanismo compatible | Estado real en el segundo corte | Qué hace el publicador | Captura, lector y resultado |
|---|---|---|---|
| A. Caducidad de 40 habilitaciones | Siguen activas `001` a `060` | Publica toda la población activa | Las mismas 60 filas, confianza en la extracción de esas filas y ningún dato directo sobre las otras 40 claves. |
| B. Exclusión de un distrito | Continúan activas `001` a `100` | Un filtro interno omite `061` a `100` | Las mismas 60 filas, confianza en la extracción de esas filas y ningún dato directo sobre las otras 40 claves. |

`Y` cae de 100 a 60 en ambos mundos. La variación de `X` es −40 en A y 0 en B. Repetir el lector, recorrer todas las páginas y volver a calcular la suma dejan intacta esta equivalencia. Si las 60 filas prueban actividad, las claves son únicas y el universo sigue cerrado en 100, la cuenta real queda entre 60 y 100. La conclusión defendible es «el registro visible perdió 40 claves y la pérdida real compatible va de 0 a 40». Incluso el criterio «cayeron al menos 20» queda abierto.

**Primer discriminador.** Pedí el estado de `061` al mismo corte en el registro operativo de habilitaciones, verificando que no herede el filtro público. En A la baja tiene un acto y fecha de efecto. En B la habilitación sigue vigente. Una sola clave distingue A de B como modelos puros. Para atribuir las 40 ausencias frente a mecanismos mixtos, pedí un control sobre las 40 claves o un total operativo comprobable sobre ese universo. Un espejo del endpoint comparte su punto ciego.

### Controles de cobertura y faltantes

- La **completitud de entrega** compara páginas, partes del archivo o rangos del log contra el contrato para el mismo corte. La **cobertura de publicación** compara las claves y estratos publicados contra un padrón o control de origen. La **completitud de extracción** compara campos y registros extraídos contra la captura. Una entrega íntegra puede tener cobertura parcial y una captura íntegra puede perder filas en el lector.
- Registrá por estrato la cantidad esperada con la procedencia del denominador, claves únicas recibidas, claves ausentes, valores faltantes entre recibidas y causas documentadas. Un padrón sin observación confirmada admite `desconocido`. Registrá por separado `cero verificado`, `fuera de alcance`, `sin publicar`, `suprimido por la fuente`, `captura incompleta` y `fallo de lectura`. Aplicá los estados de publicación solo con evidencia de esa etapa.
- Tratá MCAR, MAR y MNAR como hipótesis sobre el mecanismo de ausencia. En MCAR la ausencia es independiente de los datos. Bajo MAR, para un patrón de observación dado, la probabilidad de ese patrón depende solo de lo observado. En MNAR puede depender del valor faltante aun condicionando en lo observado. Medí diferencias por oficina, período y canal para cuestionar supuestos. La similitud en los márgenes observables admite que falte sistemáticamente una categoría invisible. Un ajuste por estratos exige medir los estratos relevantes, disponer de cobertura positiva en cada uno y justificar el modelo de ausencia. Conservá la hipótesis que habilita cada imputación y contrastá el resultado con escenarios que la relajan. [Rubin, *Inference and Missing Data*](https://academic.oup.com/biomet/article-abstract/63/3/581/270932) · [Mohan y Pearl, *On the Testability of Models with Missing Data*](https://proceedings.mlr.press/v33/mohan14.html)
- Con un padrón comparable de `N` unidades, `n` resultados binarios verificados y `k` positivos, la proporción pertenece a `[k/N, (k + N − n)/N]` sin suponer cómo se generaron las ausencias. El intervalo resulta de probar los dos extremos de los `N − n` faltantes. Si el período inicial está en `[L₀, U₀]` y el final en `[L₁, U₁]`, una cota conservadora para la diferencia es `[L₁ − U₀, U₁ − L₀]`. Una decisión que depende del sentido o de un umbral puede sostenerse cuando toda la cota queda del mismo lado. Si se desconoce `N`, limitá el resultado al alcance verificable o probá cotas con supuestos explícitos sobre el denominador. [Manski, *Identification Problems in the Social Sciences*](https://ageconsearch.umn.edu/record/292716/files/uwmad-0066.pdf#page=2)

### Reproducción cruzada y procedencia

1. Construí los cuatro cruces de las capturas `E₀`, `E₁` con la cadena antigua y nueva. Leé los insumos con la misma cadena para detectar cambios en el material adquirido. Leé el mismo insumo con dos cadenas para medir el efecto del procesamiento. Después variá una etapa a la vez y compará salidas por clave desde el primer punto de divergencia. Si el efecto de cambiar la cadena difiere entre capturas, documentá la interacción. Cuando una celda sea incompatible, registrá ese resultado y acotá la atribución a las comparaciones que sí se pudieron ejecutar.
2. Si cambió la definición, corré ambas definiciones sobre un período puente y sus mismos insumos. Reportá la magnitud con cada definición y la parte de la población para la que se pudo construir una correspondencia. Si cambió el universo o el significado de las claves, explicitá el cambio de series. Una concatenación requiere un empalme con sus supuestos y una validación de solapamiento.
3. Al guardar una afirmación, enlazá la clave o región precisa de cada captura, su hash, los límites del corte y el recibo de cobertura. Vinculá la ejecución que usó esa evidencia a los hashes o versiones de código, parámetros, insumos auxiliares y productos afectados. En una revisión, enlazá tanto la evidencia nueva como el hallazgo que modifica. Las actividades y entidades de PROV expresan uso, generación, derivación y revisión. Registrá tiempos de dominio mediante atributos propios del observatorio. [W3C PROV-DM, componentes 1 y 2](https://www.w3.org/TR/prov-dm/)
4. Para cada explicación viva anotá qué observación predice, qué otra explicación comparte esa predicción y qué acceso requiere comprobarla. Elegí la comprobación autorizada más barata que pueda cambiar una decisión y especificá unidad, corte, resultado esperado bajo cada hipótesis y quién produce el dato. Si nadie puede recuperar evidencia del corte, conservá el estado indeterminado y fijá qué mecanismo de observación habría permitido resolver un caso futuro.

**Ejemplo de interacción.** La captura `E₀` tiene dos permisos con fechas completas. `E₁` contiene los mismos dos y un tercero cuya fecha solo indica el mes. El lector antiguo conserva las tres filas y su precisión. El nuevo descarta la fecha parcial. Los cuatro cruces dan `Q(E₀, L₀) = 2`, `Q(E₀, L₁) = 2`, `Q(E₁, L₀) = 3` y `Q(E₁, L₁) = 2`, con transformación y definición fijas. El original confirma un registro publicado adicional. El efecto del lector es 0 sobre `E₀` y −1 sobre `E₁`. Si los permisos con precisión mensual cuentan según la definición, la comparación de producción `2 → 2` ocultó un cambio de publicación y una pérdida de extracción. Una muestra de formatos anteriores no habría detectado la regresión.

## Capas de realidad y perspectivas

Identificá qué dimensiones del fenómeno intervienen en la pregunta. El acceso a un servicio puede depender de población y demanda, red vial, capacidad de atención y reglas administrativas. Cada capa tiene entidades, relaciones, una unidad de observación, cobertura, período de vigencia y fuentes propias. Registrá las correspondencias entre ellas con su revisión, cardinalidad e incertidumbre. Si una localidad cruza dos áreas de servicio, registrá el cruce y cómo estimás la población asignada cuando haga falta repartirla.

Extendé el [modelo de observación](observacion-identificabilidad.md#modelo-de-observación) cuando una sola capa o perspectiva sea insuficiente.

```text
X(t) = (X_1(t), …, X_k(t))     estado de las capas del fenómeno durante t
D_s(t,c)                       observaciones preparadas de la fuente s para t, disponibles al corte c
Y_q,u(t,c) = A_q,u(J(D_1(t,c), …, D_m(t,c)))
```

`J` vincula unidades con reglas y versiones explícitas. Conservá membresías, duplicados e IDs sin correspondencia. `A_q,u` es la operación elegida por la perspectiva `q` y la unidad o escala `u`. Puede ser una tasa, un modelo de tiempos de acceso, un estadístico de red o una comparación entre escenarios. Las versiones del publicador, captura, lector y transformación siguen identificadas en cada `D_s`. Tratá una estimación a partir de coberturas parciales como tal y registrá sus supuestos.

Compará perspectivas usando el mismo universo y corte cuando tengan que respaldar la misma afirmación. Para una tasa sobre localidades disjuntas, sumá casos y población antes de dividir. Con 9 casos sobre 10 y 10 sobre 100, la tasa conjunta es 19/110, aproximadamente 17,3 %. El promedio simple de las dos tasas da 50 % y le da el mismo peso a cada localidad. Si cambia la conclusión al pasar de localidades a zonas de servicio, identificá las unidades que explican la diferencia y repetí con otra delimitación admisible. [Escala y territorio](visual-y-redes.md#escala-y-territorio)

Si cambia la cobertura o sospechás del instrumento, reproducí la cadena sobre la misma captura con las versiones que querés comparar y registrá la primera divergencia. Cuando la evidencia permita más de una explicación del cambio en la realidad, informá qué observación adicional permitiría distinguirlas. [Robustez de hallazgos](robustez-de-hallazgos.md) · [Metaobservación por etapa](../evolucion.md#metaobservación-por-etapa)

## Continuidad, tiempo y recálculo

### Relojes y consultas históricas

| Campo | Significado y uso |
|---|---|
| `vigente_desde`, `vigente_hasta` | Tiempo de dominio al que se refiere la afirmación. Usá intervalos semiabiertos `[desde, hasta)`, calendario, zona y precisión declarados. Un evento puntual puede llevar su propio `ocurrido_en`. |
| `revision_origen`, `publicado_en` | Versión y momento declarados por el emisor. Conservá el valor original y su precisión. Una secuencia de revisiones puede ordenar cambios aun con reloj impreciso. |
| `observado_en` | Momento de la captura, con intervalo de inicio y fin si la adquisición tarda. Una primera observación aporta un límite superior al momento en que la representación se volvió visible para ese canal. |
| `aceptado_en`, `sustituido_en` | Intervalo en que esa versión fue parte del conocimiento aceptado del observatorio. Conservá la revisión y el motivo del cambio. El recibo de captura permite consultar por separado qué evidencia ya estaba disponible. |

Para saber qué se afirmaba sobre `t` al emitir un informe en `c`, exigí `vigente_desde ≤ t < vigente_hasta` y `aceptado_en ≤ c < sustituido_en` para cada afirmación seleccionada, con intervalos abiertos representados de forma explícita. Para consultar la mejor versión actual sobre `t`, usá el corte de aceptación actual. Una corrección retroactiva puede partir un intervalo de vigencia y conservar intacta la consulta al corte anterior. Si hay fuentes discordantes, conservá ambas afirmaciones y aplicá la precedencia versionada del producto. Si la fecha de publicación es desconocida, solo se puede acotar una aparición entre observaciones comparables cuando el mecanismo garantiza que la novedad permanece visible durante el intervalo. [Snodgrass, *Developing Time-Oriented Database Applications in SQL*](https://www2.cs.arizona.edu/~rts/tdbbook.pdf)

**Ejemplo.** Un padrón mensual registra 18 inspecciones de enero. Se publica el 4 de febrero, se captura el 5 y se acepta el 6. Un acta de marzo corrige enero a 17. Se publica el 2 de marzo, se captura el 3 y se acepta el 5. La consulta sobre enero al 20 de febrero debe devolver 18. Al cierre del 4 de marzo, la evidencia de 17 está archivada y sigue pendiente de aceptación. Al cierre del 5 de marzo debe devolver 17. El manifiesto del informe de febrero sigue apuntando a la captura que sostenía 18. Compará por revisión o secuencia cuando dos versiones comparten fecha de publicación.

### Tres fronteras de progreso

1. **Posición durable de lectura.** Persistí por fuente, ámbito y partición la generación del stream o snapshot, versión del contrato, cursor cerrado, recibo de cobertura e identificador del lote aplicado. Si el origen expone un corte consistente, fijalo durante toda la paginación. Cuando use tokens opacos, seguí su contrato de finalización. Con una consulta ordenada por revisión y clave, fijá el límite superior de la ventana y un orden total con desempate. Una marca temporal con correcciones atrasadas requiere reapertura, solapamiento y reconciliación. Si una misma clave se actualiza dos veces con la misma marca, una versión o secuencia distinta es necesaria para distinguir ambos cambios.
2. **Frontera de cobertura.** Guardá el último corte reconciliado, huecos y rangos provisionales. Una marca de agua (*watermark*) dice hasta dónde cerrar una ventana según el contrato o modelo de tardanza. Un cursor durable manifiesta avance del lector. Una marca heurística exige un camino para revisar llegadas posteriores. Si expira el historial accesible, reiniciá la lectura con un snapshot consistente, abrí una nueva generación y representá el hueco histórico aunque puedas recuperar el estado actual. [Akidau et al., *The Dataflow Model*, §1.3 y §2](https://www.vldb.org/pvldb/vol8/p1792-Akidau.pdf) · [Kubernetes API, paginación y `resourceVersion`](https://kubernetes.io/docs/reference/using-api/api-concepts/#retrieving-large-results-sets-in-chunks)
3. **Frontera de publicación.** Promové solo la versión cuyo manifiesto tiene entradas, salidas y comprobaciones persistidas. Si el checkpoint de extracción y los datos comparten almacenamiento transaccional, confirmalos juntos. Si no, primero guardá el lote con un identificador estable y aplicalo de forma idempotente. Después avanzá la posición con control de concurrencia. Usá la identidad del evento para deduplicar y la versión de la entidad para impedir que un reenvío obsoleto revierta el estado. Conservá la posibilidad de rehacer una materialización desde lotes durables. Un slot lógico de PostgreSQL puede reenviar cambios recientes tras una caída, incluso cuando normalmente emite cada cambio una vez. [PostgreSQL 18, *Logical Decoding Concepts*](https://www.postgresql.org/docs/18/logicaldecoding-explanation.html)

Controlá la menor unidad que tenga una garantía verificable. Un inventario de claves y huellas por partición permite revisar un manifiesto pequeño y abrir las particiones divergentes, si el origen garantiza que ese manifiesto corresponde al mismo corte y cubre altas, correcciones y bajas. Calculá las huellas sobre una representación canónica que conserva diferencias materiales y preservá una conciliación periódica de alcance mayor. Sin un manifiesto confiable, una huella calculada por el observatorio ahorra comparaciones posteriores a la lectura. Si el feed retiene cambios por `R`, dimensioná el intervalo entre lecturas `I`, la máxima indisponibilidad contemplada `D` y el tiempo de recuperación `G` de modo que `I + D + G < R` con margen. Revisá por separado la latencia tolerable y la retención de las versiones necesarias para los informes.

### Equivalencia incremental y alcance

Para un lote de delta `ΔD`, exigí `aplicar(ΔY, Q(D)) = Q(aplicar(ΔD, D))` bajo los mismos insumos, definición y corte. Un cambio por clave es retractación de la contribución anterior más incorporación de la nueva. Un total por grupo necesita conocer ambos grupos. Un promedio requiere suma y tamaño de la población elegible. Una mediana exacta exige el segmento afectado o un estado con el orden y las multiplicidades que permita quitar elementos. En un join, un cambio de dimensión puede invalidar todo el conjunto de claves que comparte el valor anterior o nuevo. Con linaje insuficiente, ampliá el recálculo y reconstruí el control con entradas reproducibles. [Budiu et al., *DBSP: Automatic Incremental View Maintenance for Rich Query Languages*](https://arxiv.org/abs/2203.16684)

**Ejemplo de retractación y ventana.** Una inspección de enero aparece en `Norte` con importe 40. El corte de marzo la corrige a `Sur`, importe 55. Aplicá `Norte −40, Sur +55` con su correspondiente transferencia de una unidad de conteo. Si publicás sumas trimestrales móviles cerradas cada mes, para las ventanas `[mes de salida − 2 meses, mes de salida]` hay que revisar enero, febrero y marzo en los dos grupos. Abril carece de enero en su ventana. Si además publicás clasificaciones relativas entre distritos, recalculá las posiciones para todos los distritos de esas ventanas. Conservá las salidas originales como versiones de publicación. Una aplicación repetida del mismo lote debe dejar idéntico el estado corregido.

## Casos que rompen el diagnóstico

| Caso de prueba | Resultado exigido | Lectura mínima que puede cambiar la decisión |
|---|---|---|
| Un listado mutable se pagina por posición. Se capturan `A,B`, se elimina `A`, y se recibe `D` en la segunda página del inventario originalmente `A,B,C,D`. | El recibo marca corte no comparable y evita declarar la baja de `C`. Completar la secuencia de requests solo acredita la entrega del paginador. | Repetir con token de snapshot o conseguir inventario por clave del mismo corte. |
| Mismo listado y hash a las 09:00 y a las 10:00. Una versión intermedia estuvo visible de 09:20 a 09:25. | Afirmar igualdad en ambos puntos y dejar abierto el historial intermedio. Un conteo de cambios observados de cero sigue siendo compatible con la aparición y retiro. | Leer revisiones o señal independiente que cubra esa ventana. Acortar la cadencia sirve para episodios futuros si la duración mínima lo permite. |
| Un PDF cambia de `kg` a `t`. El lector previo y el candidato producen el mismo número porque ambos toman el encabezado del período anterior. | Detectar el error compartido con el original anotado. Establecer por campo si hubo cambio en la unidad o en cada magnitud interpretada. | Revisar una página con encabezado y dos filas conocidas, incluido un subtotal cuya unidad se pueda comprobar. |
| Una alta tardía informa enero detrás de la marca de agua y el método cambió en febrero. | Abrir la ventana de enero y sus dependientes, mantener la consulta histórica y versionar el método de la revisión. Si se necesita continuidad metodológica, usar el método fijado para esa serie o medir ambos en el puente. | Conseguir la secuencia de revisiones del origen y las versiones de entrada y método que sostuvieron el informe de enero. |
| Se borran diez claves y entran diez en el mismo estrato. El conteo coincide. | Detectar cambios de pertenencia con diff de claves y clasificar bajas según su evidencia. Los totales de conciliación solos dejan pasar el caso. | Comparar inventarios por clave al mismo corte y verificar el contrato de reutilización de claves. |
| El origen repite el mismo ID de evento con cuerpos distintos y los dos tienen la misma revisión declarada. | Marcar el conflicto de integridad y frenar el avance del ámbito afectado. Preservar ambos recibos para el cotejo. | Consultar el log o snapshot autoritativo con una revisión verificable antes de aplicar cualquiera de los cuerpos. |

Bloqueá la promoción del dato o del checkpoint afectado por captura incompleta, conflicto de identidad o revisión, verificación de integridad fallida o contradicción con el cálculo completo. Si el dato observado es válido y la atribución sigue abierta, publicá el hecho observable con su alcance, más la cota o abstención causal cuando corresponda. Si la cota cruza un umbral de acción, dejá la decisión condicionada a la evidencia discriminante. Un intervalo fuera de retención limita las respuestas históricas aunque exista una captura actual completa. Conservá el último estado aceptado y la fecha del último corte verificado.

### Comparación de diseños y pruebas de aceptación

Usá como línea base un lector fijo con snapshots íntegros en cada consulta programada, inventarios por clave, recibos con hash y recálculo completo para cada corte. Es una estrategia defendible para fuentes pequeñas, estables o con revisión poco frecuente. En la versión con feed, checkpoints durables, conciliación programada y recálculo por impacto, conservá el recálculo completo como control de equivalencia sobre cortes comparables. Ofrecé el mismo control independiente de cobertura a ambos diseños y probá cada uno con ese control y sin él. Así se puede medir cuánto aporta el feed a la detección y cuánto aporta la evidencia independiente al diagnóstico.

Corré ambos sobre una traza con registro íntegro de verdad y eventos, oculto al sistema evaluado. Fijá el presupuesto por fuente y las métricas antes de ver resultados. Medí cobertura de cambios materiales, latencia de detección y aplicación, falsas bajas, atribuciones falsas, abstenciones correctas y evitables, paridad de salidas por corte, bytes, consultas, tiempo de cómputo, almacenamiento y costo de recuperar un hueco. Segmentá por duración, tipo de revisión y dependencia. Comparar snapshots en el mismo corte evalúa paridad de estado. Medir transiciones efímeras requiere un historial de referencia. Ensayos E02–E05

- **Desambiguación.** Entregá las 60 filas idénticas del caso de habilitaciones con las dos verdades latentes ocultas. Exigí `Δ visible = −40`, `Δ real ∈ [−40, 0]` y atribución indeterminada en ambas ejecuciones. Entregá después el acto de `061` en A y su vigencia independiente en B. La explicación que corresponde a esa clave debe cambiar sin extenderse automáticamente a las otras 39.
- **Tiempo y recuperación.** Para las 18 y 17 inspecciones, verificá los tres cortes históricos del ejemplo. Para el cambio de distrito, compará contra recálculo íntegro al corte de marzo y repetí el ensayo cortando después de persistir el lote y antes de confirmar el cursor. Exigí el mismo estado final, ninguna contribución duplicada y enero a marzo como las únicas ventanas trimestrales alteradas en el ejemplo.
- **Costo y detección.** En un inventario sintético de 20 particiones de 500 filas observadas en 12 cortes, la línea base lee 120.000 filas. Si hay un snapshot inicial y una conciliación final completos, el manifiesto es fiable y en cada uno de los otros 10 cortes diverge una partición, el diseño por particiones lee 25.000 filas más los manifiestos. Inyectá una supresión no reflejada en el manifiesto y una versión intermedia de cinco minutos. La conciliación debe detectar la supresión persistente y dejar la cobertura del tramo como incierta hasta reconstruirla. La versión intermedia solo puede contarse como detectada con una observación dentro de su vida o con un historial verificable. La cuenta de filas ilustra el presupuesto. Los bytes y tiempos de recuperación se miden en la traza.

## Decisiones relacionadas

- [Representar un fenómeno en capas que puedan discrepar](../../biblioteca/ciencia-de-datos/descubrimiento/diseno/perspectivas.md)
- [¿Cambió por una intervención o por cómo medimos?](../../biblioteca/ciencia-de-datos/inferencia/causalidad/contraste.md)
- [Descubrir sin gastar la confirmación](../../biblioteca/ciencia-de-datos/inferencia/descubrimiento/reserva.md)
- [Denominadores, desaparición selectiva y cotas](../../biblioteca/ciencia-de-datos/inferencia/panel.md)
- [Reconstruir qué se sabía al predecir](../../biblioteca/ciencia-de-datos/inferencia/tiempo/reloj.md)
- [Distinguir pulso, cambio de nivel y deriva](../../biblioteca/ciencia-de-datos/inferencia/tiempo/ruptura.md)

---

[Mapa](../../MAPA.md) · doc.51ec1b3e351444
