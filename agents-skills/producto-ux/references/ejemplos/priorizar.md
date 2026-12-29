# Una tienda con tiempo para una sola mejora

[Metodologías](../producto/metodologias/INDICE.md) · [04 · Qué construir o retirar](../producto/creacion/decidir.md) · [Ejemplos](INDICE.md)

**Caso ficticio.** Una tienda quiere que quien va al local pueda llevarse la prenda esperada. Todos los datos son inventados para ensayar la decisión. Los caminos siguientes sirven para elegir el tramo útil según el pedido.

## ¿Qué está intentando conseguir la persona?

«¿Tenés mi talle?» podría expresar una duda sobre calce, existencias o reserva. Con [Jobs to Be Done](../producto/metodologias/jobs-to-be-done.md) reconstruiríamos el último viaje inútil. Con [Continuous Discovery](../producto/metodologias/continuous-discovery.md) volveríamos a observar casos al cambiar la temporada, incluyendo a quienes resolvieron la consulta sin ir al local.

El [Opportunity Solution Tree](../producto/metodologias/opportunity-solution-tree.md) permite separar dos dificultades que afectan al mismo resultado.

- **A. Elegir el talle antes de viajar.** Comparar una ficha de medidas con verificar a mano la disponibilidad. Registrar qué duda resolvió cada respuesta.
- **B. Encontrar la prenda prometida.** Comparar el registro actual con uno compartido. Recrear dos retiros simultáneos, una cancelación y un vencimiento sin afectar reservas reales.

**C. Descubrir combinaciones inesperadas** persigue otro objetivo. Con [Prototipado de comportamientos](../producto/metodologias/prototipado-de-comportamientos.md) ofreceríamos, a elección, una combinación preparada a mano. Con [Modelo Kano](../producto/metodologias/modelo-kano.md) exploraríamos por separado el agrado ante la sugerencia y su ausencia, tanto al explorar como al retirar una compra con apuro. Dar una oportunidad a C requiere decidir cuánto tiempo de exploración podemos dedicarle.

## ¿Cuál de las dos primeras opciones haríamos primero?

Supongamos por ahora que no hay una pérdida crítica confirmada. Con [RICE](../producto/metodologias/rice.md) comparamos personas distintas durante un mes, impacto por persona sobre el mismo resultado, confianza y semanas-persona de esfuerzo.

| Opción | Alcance | Impacto | Confianza | Esfuerzo | Puntaje |
|---|---:|---:|---:|---:|---:|
| A | 80 | 1 | 80 % | 2 | 32 |
| B | 20 | 3 | 80 % | 2 | 24 |

Al bajar sólo la confianza en A al 60 %, A empata en 24. Al 50 % queda en 20 y B pasa adelante. Si el esfuerzo de B fuera una semana-persona, B llegaría a 48. Estas variaciones indican qué estimaciones revisar.

Con [Assumption Mapping](../producto/metodologias/assumption-mapping.md) queda expuesta una duda importante de A. Si la gente pregunta por existencias, una ficha de calce podría ayudar a muy pocas personas. Con [Cost of Delay](../producto/metodologias/cost-of-delay.md) estimaríamos cuántos viajes se podrían evitar antes de terminar la temporada y qué perjuicio seguiría ocurriendo pese a la solución manual.

**Cambiá un solo hecho.** Se confirmó que dos personas pueden recibir la promesa de retirar la misma unidad. Antes de seguir, protejamos los compromisos existentes y suspendamos nuevas confirmaciones incompatibles por el canal afectado. Esto justifica contener el fallo de B. Todavía falta elegir entre operar con un registro común y construir otra herramienta.

## Qué queda decidido

- **Investigar** de qué trataban las consultas de A. Si el pedido ya trae ese dato, aprovecharlo.
- **Experimentar** con el registro compartido de B y comprobar tanto el retiro correcto como la segunda promesa rechazada. Medir el trabajo extra en caja.
- **Construir** sólo si queda un beneficio comprobable frente al procedimiento manual y alguien puede sostenerlo. Si ambas tareas se resuelven sin desarrollo, conservar esa posibilidad.

Con [Planificación de decisiones](../producto/metodologias/planificacion-de-decisiones.md) fijamos quién revisará el ensayo antes de la próxima apertura y qué canal conservar si faltan datos. Entre los [Criterios de abandono](../producto/metodologias/criterios-de-abandono.md) dejamos acordado detener la variante si acepta dos compromisos incompatibles. Que nadie haya visto la invitación de C sólo deja esa prueba pendiente.
