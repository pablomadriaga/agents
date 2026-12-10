# Dónde aislar saturación y caídas

Identificá recurso limitante bajo carga y propagación. Un proceso separado puede sobrevivir a un fallo de memoria del trabajador pero compartir host, base, credenciales y despliegue. Para cada rival marcá qué fallo contiene, cuál propaga y cuánto tarda en recuperar. Incluí disponibilidad del equipo para operar nuevas fronteras.

Si llega trabajo más rápido de lo que se completa, la cola crece. Con atraso B, servicio μ e ingreso λ estables y μ>λ, tiempo ideal de vaciado B/(μ−λ). Reservá capacidad interactiva, limitá admisión y medí edad del trabajo más viejo. Agregar consumidores ante bloqueos de base puede reducir μ.

Compará una ruta crítica bajo trabajador caído, base lenta y despliegue parcial. Admití servicios independientes cuando la separación probada y el ciclo autónomo justifiquen contratos y operación. Si solo se necesita aislamiento lógico, probá cumplimiento de límites internos.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md)

## Decisiones relacionadas

- [Cruzar módulo, proceso, despliegue y propiedad de datos](../../../decision/calidad/matriz.md)
- [Presupuesto de tiempo y reintentos en cadena](plazo.md)
- [Revertir después de que el código nuevo escribió datos](../../transicion/compatibilidad/retorno.md)
- [Distinguir espera de conexión, espera de bloqueo y CPU](../../datos/consistencia/concurrencia/aislamiento/bloqueo.md)
- [Evaluar unidades de ejecución y despliegue](../../transicion/compatibilidad/despliegue-criterio.md)

---

[Mapa](../../../../../MAPA.md) · a.aislamiento
