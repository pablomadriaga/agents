# Programar millones de fuentes intermitentes

Por familia estimá cantidad N, intervalo T, páginas por visita P, duración d y reintentos medios adicionales R. La demanda media es N·P·(1+R)/T solicitudes por unidad temporal. Multiplicar por d aproxima concurrencia media estable si las unidades coinciden. Sumá familias por proveedor y contrastá con cuota, picos, almacenamiento y capacidad de recuperación. Tres millones es un escenario a dimensionar.

Con visitas periódicas ideales y aparición uniforme, un objeto visible w se intercepta con probabilidad min(1,w/T). Si las publicaciones están sincronizadas con horarios, estimá por fase real y cortes. Priorizar solo tasa de cambio castiga señales raras de gran valor. Separá cuotas para exploración, ausentes y recuperación.

Simulá caída de un proveedor y tiempo para vaciar atraso manteniendo tráfico nuevo. Si ingreso sostenido supera servicio, explicitá qué frescura o cobertura se sacrifica. Publicá edad por estrato y proporción jamás observada. Combiná avisos tempranos con reconciliación periódica.

## Para profundizar

[Metodologías científicas para adquirir datos de fuentes difíciles](../../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md) · [Monitoreo e incrementalidad en observatorios](../../../../investigacion-observatorios/monitoreo-incremental.md) · [Componer y revisar el workflow de un observatorio multifuente a escala](../../../../decisiones/operacion-multifuente/workflow-fuentes-cambiantes.md)

## Decisiones relacionadas

- [Reanudar una enumeración que cambia mientras se recorre](../lectores/apis/cursor.md)
- [Reconstruir una campaña incompleta](../cobertura/inventario.md)
- [Historial incremental local, remoto y CDC](../../../ingenieria-de-datos/historia/diario.md)
- [Cambiar la cadencia altera qué podemos observar](../../../evolucion/instrumentos/politica.md)
- [Buscar mejoras por etapa y sostener la práctica vigente](../../../evolucion/instrumentos/senal/vigilancia.md)
- [Procesar flujos que exceden la capacidad de transferencia](reduccion-en-origen-criterio.md)
- [Asignar cadencia y capacidad a fuentes variables](eventos-efimeros-criterio.md)

---

[Mapa](../../../../MAPA.md) · o.presupuesto
