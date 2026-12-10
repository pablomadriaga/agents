# Evidencia, objeciones y evolución verificable

[Mapa de la biblioteca](../../MAPA.md) · [Reconstrucción histórica](observacion-identificabilidad.md#continuidad-tiempo-y-recálculo) · [Descubrimiento adaptativo](inferencia-y-descubrimiento.md#descubrimiento-adaptativo)

## Afirmación, alcance y objeciones

**Pregunta.** ¿Qué respalda este resultado y qué evidencia debería poder invalidarlo? **Entradas.** Resultados, procedencia, supuestos, versiones y controversias. **Salida.** Una afirmación delimitada, su soporte, las objeciones vivas y una acción de verificación o revisión.

Inspirarse en nanopublicaciones para distinguir afirmación, procedencia y publicación. Usar la idea de *defeaters* de los casos de aseguramiento para buscar evidencia que impugne la conclusión, la conexión entre datos y conclusión o la calidad de la propia evidencia. Un mismo resultado puede ser reproducible y estar sesgado por cobertura. Acumular evidencia derivada de una misma captura no equivale a sumar fuentes independientes. [Nanopublications Guidelines](https://nanopub.net/docs/guidelines/) · [Bloomfield y Rushby, Assurance 2.0](https://arxiv.org/abs/2205.04522)

| Pieza | Contenido mínimo | Comprobación exigible |
|---|---|---|
| **Afirmación y alcance** | Unidad, población, período, magnitud si existe, afirmación exacta y clase de respaldo descriptivo, predictivo o causal. | Otro agente debe poder decidir si un dato nuevo pertenece al alcance y si podría contradecirla. |
| **Procedencia** | Identidad, versión y fragmento de captura, transformaciones, método, entorno y fecha de publicación. | Recuperar la entrada exacta y explicar cada derivación. Una restricción de consistencia del grafo no mide la fidelidad del insumo. [W3C PROV Constraints](https://www.w3.org/TR/prov-constraints/) |
| **Razón de soporte** | Qué propiedad, contraste o prueba sostiene la afirmación y bajo qué condiciones. | Un crítico debe poder comprobar el paso desde los datos a la conclusión y describir qué cambio lo rompe. |
| **Objeciones** | Evidencia contradictoria, confusión, omisiones, fuentes relacionadas, sensibilidad a umbrales o falta de replicación. Clasificar las objeciones como abiertas, resueltas con evidencia, acotadas o fuera de alcance. | Registrar el ensayo que resuelve una objeción y conservar lo que todavía queda indeterminado. |
| **Revisión** | ID estable y revisión de la afirmación, dependencia, fecha de evaluación, decisión y productos que la consumen. | Una objeción nueva abre una revisión fechada. Los informes históricos conservan su versión y el sistema puede localizarla para corregir usos actuales. |

**Ejemplo.** «Cayeron 40 registros visibles entre dos capturas con el mismo lector» puede sostenerse por comparación exacta. «Cerraron 40 comercios en ese período» requiere evidencia sobre el fenómeno y la cobertura. Si aparece evidencia de una categoría excluida, afecta a la segunda afirmación y a los productos que la interpretan como cierres. El primer recuento puede seguir siendo correcto en su propio alcance. Abrí revisiones separadas y conectá ambas versiones con la captura que las apoya. [Caso numérico de identificabilidad](observacion-identificabilidad.md#identificar-qué-cambió)

**Intercambio.** Separar identificadores de nombres y formar paquetes exportables con el resultado, los fragmentos permitidos y metadatos de procedencia. RO-Crate y Workflow Run RO-Crate ofrecen estructuras para empaquetar objetos y ejecuciones. Usarlos cuando el receptor necesita consumirlos, y probar ida y vuelta del alcance, las fechas y las objeciones. Las transiciones locales de esta referencia no demuestran por sí mismas conformidad con esos perfiles. [RO-Crate 1.2](https://www.researchobject.org/ro-crate/specification/1.2/) · [Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/)

## Evolución con protocolo fijado

**Pregunta.** ¿La revisión mejora la capacidad o cambió el criterio con el que se la juzga? **Entradas.** Propuesta y versión, control, corpus versionado con casos difíciles, política y registros de evaluación. **Salida.** Dictamen trazable, alcance de una posible promoción y plan de seguimiento o reversión.

1. **Descubrir y priorizar.** Registrar una señal concreta como documentación retirada, cambio de formato, regresión observada, método candidato o patrón nuevo. Buscar en el índice fichas, afirmaciones, pruebas y productos que dependen de la versión afectada. Una conexión de interés sugiere inspección. Una dependencia operativa permite construir una lista explícita de afectados.
2. **Separar métricas de objetivos y fijar el protocolo.** Anotar qué error importa, corpus, versión, métrica y criterios de abstención. Proteger centinelas que representan decisiones incorrectas graves. Incluir casos sin respuesta identificable, errores de captura, contrastes reutilizados y cohortes donde empeora un resultado globalmente favorable. Diseñar casos mínimos, invariancias y efectos direccionales cuando corresponda. [Ribeiro et al., CheckList](https://aclanthology.org/2020.acl-main.442/)
3. **Comparar control y candidato.** Repetir la misma adquisición archivada, dividir por segmentos y documentar incertidumbre. Conservar controles negativos y desacuerdos. Separar ganancia en el promedio de regresiones graves. Si alguien propone cambiar la política, evaluar esa decisión de forma independiente y repetir ambos candidatos bajo el nuevo protocolo conservando el resultado original. [Dwork et al., reutilización del conjunto reservado](https://arxiv.org/abs/1506.02629)
4. **Revisar antes de publicar.** Una evaluación favorable abre la revisión, donde se verifica el origen de los resultados, la relevancia del corpus, qué dependientes necesitan reconstruirse y cómo revertir el cambio. La decisión la toma quien tiene autoridad según el observatorio. El evaluador local entrega un dictamen, y la ejecución de una promoción usa el runtime correspondiente. [Google SRE, despliegues canario](https://sre.google/workbook/canarying-releases/)
5. **Observar consecuencias y conservar reversión.** Definir ventana, denominadores, métricas reales, límites de atraso y qué estado previo conservar. Recalcular solo resultados alcanzados y conservar referencias históricas. Incorporar un caso nuevo cuando revele una debilidad, con separación suficiente para poder reevaluar el siguiente candidato.

### Contrato ejecutable de una comparación acotada

`referencia.py evaluar` comprueba resultados ya producidos para **casos categóricos**. La política declara `sentinelas` y `mejoras_minimas`. El corpus fija `casos`, con IDs y los campos `entrada` y `esperado`. El custodio del protocolo conserva por separado un **ancla** con `protocolo`, `politica_sha256` y `corpus_sha256`. Cada ejecución declara `revision`, ambos hashes y `resultados`, un mapa de todos los casos y sus decisiones. El comando devuelve los hashes, aciertos de cada versión, mejoras, regresiones, centinelas fallidos y el dictamen `elegible_para_revision` o `retenido`.

El prototipo exige que el candidato gane casos sin perder ninguno que ya ganaba y que resuelva los centinelas. Una política de otro tipo puede permitir un intercambio, pero necesita su propia justificación y un evaluador adecuado. El hash detecta diferencias entre artefactos referidos. La comprobación presupone un ancla autenticada por el custodio fuera del control del candidato. El programa compara registros, y la ejecución de modelos, el juicio de sus respuestas y la independencia del conjunto requieren controles adicionales. Este dictamen tampoco decide la equivalencia de un método continuo a partir de uno discreto. [Mapa de la biblioteca](../../MAPA.md)

**Caso adversario.** El lector candidato recupera más documentos y empieza a marcar como baja definitiva una ausencia que puede explicarse por fallos de acceso. Aumenta su acierto promedio. El caso centinela de ausencia indeterminada lo retiene. Si alguien elimina el caso o cambia el protocolo después de evaluar, los hashes de las ejecuciones anteriores dejan de coincidir y obligan a repetir la comparación. Para decidir una promoción real, repetir sobre evidencia común, medir falsos retiros y verificar las salidas que cambian por el mayor volumen.

## Decisiones relacionadas

- [Sombra, canario y reversión después de escribir](../../biblioteca/evolucion/decision/despliegue/retorno.md)
- [Fijar qué mejora compensa qué riesgo](../../biblioteca/evolucion/decision/evaluacion/margenes.md)
- [Ganancias netas que esconden regresiones](../../biblioteca/evolucion/decision/evaluacion/pareado.md)
- [Hasta dónde reprocesar una corrección](../../biblioteca/evolucion/decision/linaje/impacto.md)
- [Historial incremental local, remoto y CDC](../../biblioteca/ingenieria-de-datos/historia/diario.md)

---

[Mapa](../../MAPA.md) · doc.9f391a1537d8db
