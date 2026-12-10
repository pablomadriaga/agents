# Asignar cadencia y capacidad a fuentes variables

ID `obs.fuentes.cadencia`

## Decisión de cadencia
Clasificá por propietario, contrato, tasa de cambios, vida visible de un evento, demora admisible, costo e historial de cobertura. Separá notificación, rastreo del inventario y control de disponibilidad. Un aviso del productor activa una visita y un inventario periódico prueba que el aviso cubre lo esperado.

## Presupuesto y control
1. Calculá demanda en solicitudes por segundo como suma de inversos de los intervalos por clase. Concurrencia aproximada en régimen estable = tasa por duración media. Reservá capacidad por origen y por prioridad y limitá ráfagas.
2. Priorizá según pérdida tolerable, tiempo desde un corte válido, rareza, impacto y señales verificadas. Registrá el criterio y su reversión.
3. Al caer o cambiar el acceso, conservá el último estado aceptado y abrí un hueco temporal. Ajustá el backoff según el contrato. Al retorno, comprobá qué historia conserva el productor y reconciliá.
4. Para exposición breve y sin notificación, estimá probabilidad de detectar con la cadencia y sus supuestos. Probá inyectando eventos de duración conocida, caídas y restauraciones.

## Salida
Una política por perfil, estimación de carga, cobertura por estrato y percentiles de detección. Los intervalos nunca observados deben quedar visibles como tales.

## Fuentes y rutas relacionadas

[monitoreo-incremental.md](../../../../investigacion-observatorios/monitoreo-incremental.md) · [workflow-fuentes-cambiantes.md](../../operacion/workflow-fuentes-cambiantes/2-programar-revisitas-y-recuperaciones.md) · Complementa [obs.captura.cursor](../lectores/apis/ventana-solapada-criterio.md) · Verifica [obs.evolucion.canario](../../../evolucion/decision/despliegue/canarios-por-estrato-criterio.md)

## Decisiones relacionadas

- [Cambiar la cadencia altera qué podemos observar](../../../evolucion/instrumentos/politica.md)
- [Programar millones de fuentes intermitentes](presupuesto.md)

---

[Mapa](../../../../MAPA.md) · obs.fuentes.cadencia
