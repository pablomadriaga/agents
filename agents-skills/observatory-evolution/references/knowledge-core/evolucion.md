# Evaluación y evolución

[Mapa de la biblioteca](../MAPA.md) · [Cambios, impacto y traspaso](impacto.md) · [Descubrimiento y visualización](descubrimiento.md)

**Entradas.** Señal o propuesta con referencia, capacidad vigente y dependientes, versiones, corpus de prueba, restricciones y criterio de aceptación. **Salidas.** Informe comparativo, alcance verificado, decisión reversible y plan de seguimiento.

## Recorrido de Observatory Evolution

Iniciá una revisión en cualquier etapa de Intelligence por vigilancia científica o tecnológica, una señal operativa, una objeción adversarial o la posibilidad de observar algo nuevo. Usá las [reglas del recorrido ramificado](reference/recorrido-de-investigacion.md#cómo-trabaja-una-etapa). En cada etapa activa, con su primer contexto, buscá [prácticas de los últimos 30 días corridos](reference/recorrido-de-investigacion.md#búsqueda-de-prácticas-de-los-últimos-30-días).

1. **Identificar qué se quiere mejorar.** Distinguir cambio en datos de un cambio en lector, herramienta, método, criterio o objetivo. Usar documentación primaria, catálogos de disciplinas, repositorios o la evidencia de los observatorios. Registrar versión, fecha, tipo de señal y relación con la capacidad. Para un enlace caído, registrar el reemplazo candidato y contrastar su comportamiento al cerrar el diagnóstico.
2. **Fijar control, candidatos y objeciones.** Un lector nuevo se evalúa sobre la misma evidencia original. Una metodología nueva se evalúa con las mismas entradas y casos relevantes. Abrir ramas si difieren la causa, la alternativa o el alcance. Hacer que una rama adversarial cuestione el supuesto más decisivo, incluso el objetivo o el marco del observatorio. Fijar métricas y tolerancias antes de comparar y registrar las versiones del corpus. Incluir casos comunes, fallos conocidos, límites, fuentes representativas y una muestra de validación independiente cuando haga falta.
3. **Comprobar al cierre de la revisión.** Contrastar control, candidatos y objeciones. Registrar claves y campos recuperados, precisión, duplicados, falsos retiros, sensibilidad y costos según el problema. La equivalencia queda acotada a lo evaluado. Si una diferencia cambia filas o resultados, recorrer dependencias y comprobar qué salidas realmente cambian. Si cae una premisa compartida, volver a la primera decisión afectada y revisar las ramas dependientes. [Decisión e impacto](impacto.md)
4. **Decidir y planificar recuperación.** Aprobar, conservar, investigar o rechazar con motivo. Registrar qué versiones sobreviven, cómo restaurar la referencia válida y cómo evitar mezclar datos generados con contratos incompatibles. Una modificación de los criterios se versiona y se revisa como decisión distinta de la prueba que podría aprobar al candidato.
5. **Observar después del cambio.** Cuando exista un runtime y resulte pertinente, ejecutar en paralelo sobre un tramo auditado, promover con alcance acotado y observar las mismas métricas durante una ventana definida. Ante una regresión que supere el límite acordado, volver a la versión válida y registrar por separado las salidas candidatas y su procedencia. Reprocesar solo lo que la comparación justifique.

| Señal de evolución | Comprobación antes de aceptar el cambio |
|---|---|
| Nuevo lector o versión de un paquete | Comparar cobertura de casos, claves, valores, compatibilidad, reproducibilidad y dependencias. |
| Nuevo algoritmo o visualización | Probar la misma pregunta, datos y alternativas. Medir costo y errores de interpretación, además del indicador que motivó la mejora. |
| Nueva técnica o cambio de estándar | Verificar alcance en fuente primaria. Relacionarlo con los métodos y contratos que usan el estándar. |
| Hallazgo contradicho o nuevo objetivo | Preservar qué se sabía antes, registrar evidencia y declarar si el corpus original sirve para la pregunta nueva. |

**Informe breve.** Incluir control y candidato, evidencia y versiones, métricas por segmento, diferencias materiales, dependientes evaluados, recomendación, reversión, horizonte de observación y revisión del criterio. Referencias iniciales para evaluaciones y cambios controlados. [Inspect AI](https://inspect.aisi.org.uk/) · [Google SRE, canarying](https://sre.google/workbook/canarying-releases/) · [rOpenSci, revisión de software](https://ropensci.org/software-review/)

## Metaobservación por etapa

Para revisar una cadena multifuente a escala, ubicá la primera divergencia en el [workflow compartido](../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/etapas-y-decisiones.md). Aplicá su [ruta de metaobservación, evaluación y reprocesamiento](../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/metaobservacion-evaluacion-y-reprocesamiento.md) sobre los instrumentos y productos dependientes. Las preguntas de esta tabla orientan la búsqueda temprana. Sus comparaciones corresponden al cierre de la revisión.

Intelligence registra cómo observó cada capa. Evolution usa esos registros para vigilar la capacidad de observación, estudiar cambios en métodos científicos y herramientas, y decidir qué mejora adoptar. Aplicá el mismo ciclo en cada observatorio y conservá el alcance de las pruebas por dominio, fuente y período.

| Etapa | Señal que deja Intelligence | Pregunta y comprobación de Evolution |
|---|---|---|
| Fuentes | Inventario, cobertura esperada y brechas por tema y período. | ¿Aparecieron fuentes que cubran una brecha? Comprobá qué universo nuevo permiten observar y con qué costo y continuidad. |
| Lectores | Versión, casos recuperados, errores por tipo de registro y costo. | ¿Un lector nuevo mejora? Compará extracción, identidades y errores sobre las mismas capturas, incluyendo formatos difíciles. |
| Captura | Fecha, páginas o eventos esperados, recibos de entrega, retrasos y faltantes. | ¿Perdemos revisiones o damos una baja por una captura parcial? Reconciliá con inventario o log independiente y probá recuperación tras una interrupción. |
| Preservación | Huellas, versiones y referencias al original. | ¿Podemos recuperar la evidencia? Restaurá una muestra y repetí una consulta con los artefactos y su contexto. |
| Transformación | Contratos, reglas, procedencia y dependencias por producto. | ¿Cambió el significado o la membresía del dato? Compará el mismo corte y verificá por IDs y valores qué salidas cambian. |
| Validación | Controles, fallos conocidos, falsos positivos y segmentos sin verificación. | ¿Un control nuevo detecta fallos relevantes? Medí errores detectados y alertas injustificadas sobre un corpus con resultados esperados. |
| Minería | Candidatos, supuestos, búsquedas realizadas y evidencia de contraste. | ¿Otro algoritmo aporta descubrimientos confirmados? Fijá presupuesto y regla de contraste, y compará sobre casos reservados. |
| Conocimiento | Hallazgo versionado, evidencia, objeciones y usos. | ¿Sigue vigente? Probá supuestos y fuentes rivales, y rastreá informes o decisiones dependientes de la afirmación. |
| Visualización | Especificación, filtros, agregaciones, selecciones e IDs. | ¿La nueva vista mejora la tarea? Compará acierto, falsas alarmas, tiempo y recuperación de registros sobre el mismo recorte. |

Registrá por etapa la señal o fuente primaria, la fecha, las versiones, el segmento afectado, la métrica y el disparador de revisión. Fijá criterios antes de comparar. Una candidata aceptada vuelve a Intelligence con su alcance, dependientes verificados, versión de reversión y ventana de seguimiento. Conservá los resultados históricos y reprocesá las salidas cuya membresía, valor o interpretación cambie. [Traspaso y recálculo](impacto.md#registro-de-traspaso)

Cuando una mejora sea aplicable a otros observatorios, incorporá al Core su contrato, evidencia, dominios y perfiles cubiertos, límites, regresiones e incompatibilidades. Conservá por separado el historial de cada observatorio y las alternativas descartadas.

## Decisiones relacionadas

[Comparar los 13 recorridos vinculados](../cruces/doc-03f3c7bd90e4cc.md)

---

[Mapa](../MAPA.md) · doc.03f3c7bd90e4cc
