# Separar dependientes potenciales de resultados que cambian

¿Qué salida necesita volver a calcularse y con qué evidencia puedo demostrar el alcance?

Delimitar qué productos y particiones hay que recalcular tras un cambio.

[Abrir el fundamento](../../knowledge-core/reference/observacion-identificabilidad.md#casos-que-rompen-el-diagnóstico)

## Insumos

- membresía anterior y nueva
- dependencias por campos y particiones
- versión publicada

## Evidencia

- diferencias exactas incluso con totales iguales
- lista de salidas afectadas y excluidas

## Criterio y detención

Recorrer dependencias versionadas y probar el efecto de claves, bajas, ventanas y joins en productos que podrían cambiar.

Si falta linaje o se desconoce el alcance, marcar dependientes plausibles y ampliar la comprobación.

- La diferencia deriva de una versión candidata del método → [Evaluar un cambio sin mover inadvertidamente el criterio](../evidencia-y-metodologia/promocion-versionada.md)
- Requiere [Reconstruir qué ocurrió, qué se observó y qué se sabía](tiempo-y-recalculo.md)
- Complementa [Evaluar un cambio sin mover inadvertidamente el criterio](../evidencia-y-metodologia/promocion-versionada.md)

---

[Mapa](../../MAPA.md) · sol.impacto-verificado
