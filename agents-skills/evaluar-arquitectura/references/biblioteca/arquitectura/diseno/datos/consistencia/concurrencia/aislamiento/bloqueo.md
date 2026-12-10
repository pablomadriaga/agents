# Distinguir espera de conexión, espera de bloqueo y CPU

Propagá identidad por solicitud y lote. Marcá ingreso, admisión, obtención de conexión, inicio y fin de transacción, espera reportada por motor y emisión de respuesta. Reconstruí camino crítico. Sumar intervalos de tareas paralelas sobredimensiona latencia visible. Compará reloj monotónico dentro de proceso y correlación entre procesos con error de reloj.

Si domina adquisición de conexión, ensayá cupo por clase y medí saturación del motor antes de agrandar el conjunto. Si hay bloqueo, identificá transacción retenedora y operación lenta dentro de la sección crítica. Si domina CPU, compará límites de concurrencia y aislamiento de recursos con igual trabajo finalizado.

Repetí con la misma clave caliente y con claves disjuntas. Si separar trabajador reduce picos pero aumenta espera total por encima del plazo, el aislamiento resolvió solo una cualidad. Llevá ambas al contraste de escenarios.

## Para profundizar

[Contrato del informe arquitectonico](../../../../../../../vigente/references/informe.md) · [Por qué comparar una alternativa fuerte](../../../../../../../evidencia/decision/alternativas/contraste/historia/criterio.md)

## Decisiones relacionadas

- [Una invariante sobre varias filas que falla con dos escrituras válidas](escrituras.md)
- [Dónde aislar saturación y caídas](../../../../operacion/fallo/aislamiento.md)
- [Presupuesto de tiempo y reintentos en cadena](../../../../operacion/fallo/plazo.md)

---

[Mapa](../../../../../../../MAPA.md) · a.bloqueo
