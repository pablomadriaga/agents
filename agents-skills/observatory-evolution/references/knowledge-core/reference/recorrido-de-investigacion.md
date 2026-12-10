# Recorrido ramificado de investigación

> Una investigación no necesita solamente mecanismos para encontrar aquello que busca.
> También necesita mecanismos para encontrar aquello que todavía no sabe que debería buscar.

**Observatory Intelligence** construye y opera la investigación del observatorio. **Observatory Evolution** observa cómo funcionan sus capacidades y puede abrir una revisión sobre cualquiera de ellas. Esta copia conserva localmente los métodos compartidos. Cada observatorio mantiene sus propios datos, ramas y decisiones.

## Cómo trabaja una etapa

1. **Investigá temprano.** En cuanto tengas una pregunta de trabajo y algo de contexto sobre la fuente, los datos o la decisión, aplicá la [búsqueda de prácticas de los últimos 30 días](recorrido-de-investigacion.md#búsqueda-de-prácticas-de-los-últimos-30-días). En la 01, hacelo antes de formular la primera pregunta. Si la rama elegida abre una duda distinta, afiná la consulta dentro de la misma ventana.
2. **Abrí una decisión.** Cuando la elección esté abierta, formulá una sola pregunta con cinco caminos adaptados al proyecto. Cada camino cambia qué se observa, cómo se obtiene, qué se produce o qué explicación podrá distinguirse. Mostrá qué aporta y qué implica cada opción. Si la elección ya está fijada o delegada, registrala y seguí. En la 02 acordá herramientas, accesos, responsables y artefactos esperados. El runtime aplica las políticas acordadas por familia de fuentes.
3. **Producí y cerrá la etapa activa.** Mostrá qué decisión quedó fijada, qué produjo la rama, dónde quedó y qué preguntas o insumos pasan a la siguiente etapa. Si hay una corrección, retomá el punto afectado y sus dependientes. Abrí la siguiente pregunta después de entregar el resultado de la etapa. Una rama pendiente conserva su estado y su condición de reanudación.
4. **Comprobá al cierre.** Las etapas iniciales fijan qué evidencia hará falta y la producción la conserva. La comprobación formal se ejecuta en la 08. Evolution la ejecuta al cerrar la revisión que abrió. Los permisos de acceso, el guardado de originales, los checkpoints y el tratamiento de capturas incompletas se aplican al operar la etapa correspondiente.

## Búsqueda de prácticas de los últimos 30 días

Usá una ventana móvil de **30 días corridos** medida desde el día de cada búsqueda. Aplicala en cada etapa activada de ambas skills, con la pregunta de esa etapa y sus restricciones. Admití publicaciones o actualizaciones sustantivas dentro de la ventana con fecha verificable en la fuente. Para software y estándares, priorizá documentación oficial, registros de cambios y publicaciones del responsable. Para métodos, priorizá artículos, preprints o informes técnicos con método, población y alcance explícitos. Para una fuente concreta, buscá avisos y contratos publicados por su responsable. Consultá en los idiomas pertinentes al problema.

Registrá consulta, fecha de búsqueda, fecha de la publicación o revisión, referencia primaria, cambio observado y decisión que podría afectar. Clasificá la novedad como aplicable, candidata a revisión o ajena al problema. Si falta evidencia pertinente dentro de la ventana, registrá «sin novedad verificable en los últimos 30 días» y continuá con la práctica vigente. El período de los datos observados, las capturas históricas y los fundamentos ya conservados en el Core se rige por el alcance de la investigación.

## Etapas de Intelligence

| Etapa | Decisión y resultado que deja | Metapregunta que informa la búsqueda y la revisión |
| --- | --- | --- |
| **01 · Propósito y fuentes** | Fijá pregunta, acción o producto esperado, universo, cobertura y pérdida admisible. Entregá mapa de fuentes y brechas. Una fuente rara recibe prioridad por su valor y por el tiempo que el dato puede quedar disponible. [Perfil de fuentes](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/1-catalogar-y-perfilar-fuentes.md) | ¿Aparecieron fuentes que cubran una brecha? |
| **02 · Herramientas y lectores** | Acordá software por insumo y salida, acceso, responsable, entorno, costo y formato de intercambio. Elegí lector por familia, con rutas para HTML cambiante, JavaScript, documentos, APIs, archivos, bases propias y flujos. [Selección del lector](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/3-elegir-el-lector-y-fijar-su-contrato.md) | ¿Existe un lector mejor para esta clase de fuente? |
| **03 · Captura y continuidad** | Configurá revisitas, señales, cuotas, progreso y recuperación. Representá caída, cambio de autenticación, respuesta incompleta, retirada y retorno como estados distintos. Para caudales que exceden la transferencia, fijá qué se reduce en tránsito y qué debe seguir siendo reconstruible. [Revisitas](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/2-programar-revisitas-y-recuperaciones.md) · [Procesamiento en tránsito](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/6-procesar-flujos-en-transito-y-mantener-histor.md) | ¿Estamos perdiendo datos o llegando tarde? |
| **04 · Preservación y diferencias** | Conservá originales, observaciones y revisiones. Calculá altas, cambios, duplicados, ausencias y bajas confirmadas por clave. Entregá evidencia y un progreso reanudable que permita reproducir cortes desde lo guardado. [Preservación](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/4-preservar-evidencia-recuperable.md) · [Deltas](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/5-ingerir-deduplicar-y-aplicar-diferencias.md) | ¿Podemos conservar mejor o recuperar más historia? |
| **05 · Transformación y capas** | Prepará datos, cobertura y faltantes. Definí al menos quince capas configurables con unidades, universo, escala, tiempo, denominador, incertidumbre y correspondencias versionadas. Entregá cortes y capas con identidades y evidencia trazable. [Faltantes](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/7-medir-faltantes-y-atribuir-cambios.md) · [Capas](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/8-analizar-las-capas-de-realidad.md) | ¿Cambió la metodología con la que se produce o interpreta una capa? |
| **06 · Minería y descubrimiento** | Abrí una rama para la pregunta inicial y, en una investigación abierta, otra que pueda descubrir una pregunta nueva. Elegí minería, estadística, redes o simulación por propósito y supuestos. Entregá pistas, hipótesis rivales, resultados nulos y la evidencia que las originó. [Descubrimiento](../descubrimiento.md) · [Julia y optimización](../../biblioteca/analisis/implementacion/composicion/simulacion-y-optimizacion-con-julia.md) | ¿Hay mejores algoritmos o una medición que permita distinguir explicaciones? |
| **07 · Representación** | Producí la vista pertinente, con selección y acceso a los registros. Prepará informe, dashboard, sitio o libro reproducible en Quarto cuando corresponda, con SQL, R, Python o Julia según el cálculo. [Gráficos avanzados](visual-y-redes.md#rutas-para-gráficos-avanzados) · [Quarto](../../biblioteca/analisis/implementacion/composicion/publicacion-reproducible-con-quarto.md) | ¿Otra representación o interacción permitiría descubrir más? |
| **08 · Comprobación y entrega** | Ejecutá los contrastes y objeciones acordados. Reconstruí el corte desde lo guardado, compará deltas con recálculo cuando aplique, contrastá entre perspectivas y reproducí la publicación hasta los registros. Entregá el resultado respaldado, las ramas abiertas y lo que podría cambiar la conclusión. [Equivalencia y alcance](observacion-identificabilidad.md#equivalencia-incremental-y-alcance) · [Evidencia y publicación](gobierno-de-evidencia.md#afirmación-alcance-y-objeciones) | ¿Hay mejores controles? ¿Siguen siendo válidos los hallazgos? |

Abrí ampliaciones según la decisión delegada o acordada, como cobertura internacional, fuentes efímeras, operación multifuente a gran escala, análisis territorial, redes, simulación u optimización. Usá los [dos top 40](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/top-40-actualizado.md) y las rutas del Core para escoger combinaciones de herramientas y métodos según el contrato.

## Árbol de decisiones y evidencia

- **Bifurcá por una diferencia que importe.** Dos ramas pueden compartir perspectiva y variar el método. También pueden cambiar la población, la escala, la fuente o la perspectiva. Una ruta nueva declara qué puede cambiar en la pregunta, la interpretación o la acción.
- **Reutilizá y cruzá por referencias exactas.** Vinculá los IDs de captura, corte, fuente y versión que comparte cada rama. Si dos ramas coinciden y comparten el mismo publicador, muestra, extractor o supuesto, dejá esa dependencia explícita. Para cruzar perspectivas exigí correspondencia de unidades y cortes o declaralos incompatibles y conservá ambos resultados.
- **Volvé al punto donde surgió la objeción.** Si el problema está en una transformación, reabrí esa decisión y sus dependientes. Si está en la pregunta, la población o la observabilidad, reabrí desde la 01. Versioná la decisión y conservá las ramas anteriores, su resultado y el motivo de cierre o reapertura.
- **Persistí el estado para poder retomar.** Por rama guardá etapa, decisión de origen, objetivo o hipótesis, perspectiva, insumos y dependencias con versión, presupuesto, resultado y estado. Registrá qué otra rama comparte evidencia, contradice o aporta una observación independiente. Cerrá una rama por resultado, presupuesto, falta de evidencia discriminante o sustitución, con motivo y condición de reapertura.

### Descubrimiento y revisión adversarial

**Buscá lo que todavía falta preguntar.** En trabajos de investigación o exploración reservá parte del presupuesto a una rama de descubrimiento. Elegí una apertura que cambie la observación. Mirá ausencias y cobertura, una escala distinta, relaciones inesperadas, desacuerdos entre capas, cambios temporales o una señal que el método inicial no representa. Registrá la nueva pregunta, qué la originó, qué decisión podría cambiar y qué evidencia permitiría contrastarla. Conservá las pistas descartadas y los resultados nulos. Tratá las pistas como exploratorias hasta completar su contraste.

**Intentá hacer caer las decisiones críticas y los hallazgos que importan.** Abrí una rama adversarial con la objeción más fuerte que permitiría retirar o cambiar la conclusión. Puede cuestionar la pregunta original, la cobertura compartida, la identidad, las capturas, el lector, el análisis, las unidades, el gráfico o varios eslabones a la vez. Formulá qué observarías si la objeción fuera cierta y qué evidencia podría refutarla. Priorizá las objeciones de acuerdo con cuánto podrían cambiar una decisión y qué evidencia puede distinguirlas. Si varias ramas dependen de un supuesto, revisá el punto común y sus dependientes.

En la 08, contrastá con evidencia reservada o independiente cuando el diseño lo permita. Separá qué ramas comparten insumos de cuáles aportan confirmación independiente. Registrá lo que resiste, lo que queda abierto y lo que debe reabrirse, incluso si afecta la conclusión completa. [Contraste e inferencia](inferencia-y-descubrimiento.md) · [Robustez de hallazgos](robustez-de-hallazgos.md)

## Traspaso entre las dos skills

Intelligence puede abrir una revisión de Evolution a partir de una novedad de la búsqueda mensual, pérdida de cobertura, regresión, obsolescencia, objeción adversarial o posibilidad de observar algo nuevo. Entregá etapa y rama, pregunta, señal, capacidad vigente, evidencia, limitaciones, dependientes y resultado que cambiaría la decisión.

Evolution define alcance, busca alternativas recientes, prepara una comparación con criterios fijados y ejecuta la comprobación al cierre de su revisión. Devuelve a Intelligence la acción, versiones, alcance, incertidumbre, revisión posterior y productos que corresponde reabrir o reprocesar. Cuando una mejora sea reutilizable, incorporá al Core su contrato y el alcance comprobado. [Recorrido de Evolution](../evolucion.md#recorrido-de-observatory-evolution) · [Registro de traspaso](../impacto.md#registro-de-traspaso)

## Decisiones relacionadas

- [Cambiar la cadencia altera qué podemos observar](../../biblioteca/evolucion/instrumentos/politica.md)
- [Reemplazar un detector o modelo predictivo](../../biblioteca/evolucion/instrumentos/analisis/modelo.md)
- [¿La visualización nueva mejora el descubrimiento?](../../biblioteca/evolucion/instrumentos/analisis/vista.md)
- [Cruzar captura y versión de lector sin confundir causas](../../biblioteca/evolucion/instrumentos/lectura/contraste/replay.md)
- [El OCR mejora y los importes empeoran](../../biblioteca/evolucion/instrumentos/lectura/literal.md)
- [Deriva silenciosa de un extractor](../../biblioteca/evolucion/instrumentos/lectura/contrato.md)
- [¿Qué decisión se abrió y quién la cierra?](../../biblioteca/evolucion/instrumentos/senal/mandato.md)
- [Buscar mejoras por etapa y sostener la práctica vigente](../../biblioteca/evolucion/instrumentos/senal/vigilancia.md)
- [Cambiar unidades, taxonomías y resolución de entidades](../../biblioteca/evolucion/instrumentos/semantica.md)

---

[Mapa](../../MAPA.md) · doc.eed64ee9720fc3
