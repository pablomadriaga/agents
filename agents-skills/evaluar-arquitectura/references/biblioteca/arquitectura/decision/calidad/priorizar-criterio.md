# Priorizar escenarios y tensiones

Partí de la reconstrucción confirmada. Antes de comparar mecanismos, formulá preguntas sobre el horizonte donde podría cambiar la arquitectura. Usá requisitos declarados y evidencia de operación, incidentes, historial de cambios y plazos.

1. Distinguí restricciones obligatorias, preferencias y objetivos de calidad. Anotá para cada uno quién lo exige, su horizonte y si está observado, confirmado, inferido o desconocido. Una preferencia puede quedar relegada. Una restricción incumplida descarta la opción.
2. Redactá cada escenario como **estímulo | entorno | unidad afectada | respuesta esperada | medida | evidencia**. Ejemplo hipotético. Cuando una importación externa agota su tiempo durante el horario operativo, la API de consultas sigue cumpliendo el objetivo de latencia, la fila pendiente queda identificable y la recuperación evita aplicar dos veces el mismo efecto. Confirmá el umbral y la ventana antes de tratarlos como requisitos.
3. Priorizá escenarios por impacto en actores, frecuencia, gravedad de fallo y momento del cambio. Identificá cuál diferencia alternativas. En modo decisión usá el subconjunto decisivo y conservá las restricciones transversales.
4. En una revisión completa cubrí cambio, acoplamiento, cohesión, dominio, datos, fallos, escala y operación. Para cada tensión registrá evidencia y ubicación, impacto actual, costo de mantenerla, dimensión y confianza. Una fortaleza merece el mismo vínculo con evidencia.

| Dimensión | Pregunta que exige evidencia |
| --- | --- |
| Cambio | ¿Qué se modifica junto cuando cambia una regla y con qué costo? |
| Acoplamiento | ¿Qué depende de una implementación, de estado compartido o del orden temporal? |
| Cohesión | ¿Qué responsabilidades comparten propósito y motivos de cambio? |
| Dominio | ¿Dónde viven las decisiones e invariantes y qué recorrido las hace cumplir? |
| Datos | ¿Quién escribe e interpreta el estado y qué consistencia necesita? |
| Fallos | ¿Qué se degrada y cómo se recupera cuando una dependencia falla? |
| Escala | ¿Qué carga crece y qué capacidad se satura primero? |
| Operación | ¿Quién despliega, observa, restaura y resuelve incidentes? |

Salida mínima. Escenarios ordenados, restricciones con fuente, señales disponibles y desconocidos cuya resolución cambiaría la decisión. Cuando falte una línea base, conservá el desconocido y proponé la medición concreta.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../vigente/procedimiento-previo.md) · [informe.md](../../../../vigente/references/informe.md) · Requiere [arq.reconstruccion.evidencia](../../reconstruccion/evidencia/estado-actual-criterio.md) · Complementa [arq.decision.alternativas](matriz-criterio.md)

## Decisiones relacionadas

- [Volver comparables las alternativas](escenarios.md)
- [Diseñar la prueba que puede invertir la recomendación](experimento.md)
- [Cruzar módulo, proceso, despliegue y propiedad de datos](matriz.md)

---

[Mapa](../../../../MAPA.md) · arq.diagnostico.escenarios
