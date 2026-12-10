# Componer y revisar el workflow de un observatorio multifuente a escala

¿Cómo mantengo millones de fuentes cambiantes y proceso solo las diferencias hasta publicar y revisar hallazgos?

Asignar tecnología y método por etapa y fijar cómo se reanuda, verifica y revisa cada ruta.

[Abrir el fundamento](../../biblioteca/observacion/operacion/workflow-fuentes-cambiantes/etapas-y-decisiones.md)

## Insumos

- pregunta y producto
- perfiles, acceso y cobertura por fuente
- presupuesto de adquisición, latencia y retención

## Evidencia

- política de lectores, cadencia y recuperación
- contratos de captura, identidad y progreso
- capas y productos rastreables a revisiones
- señales y alcance de reprocesamiento

## Criterio y detención

Elegir por perfil la combinación de lector, cadencia y recuperación. Fijar contratos de evidencia, deltas, capas, cobertura y evolución por etapa.

Cuando falte continuidad de cursor, cobertura suficiente o un canal autorizado, declarar el último corte aceptado y la comprobación necesaria para reanudar.

- Una diferencia visible puede venir de cobertura, publicación o instrumento → [Localizar la divergencia y comprobar si se puede atribuir](../observacion-y-tiempo/origen-del-cambio.md)
- Una versión candidata requiere evaluación y decisión de adopción → [Evaluar un cambio sin mover inadvertidamente el criterio](../evidencia-y-metodologia/promocion-versionada.md)
- Un cambio confirmado puede afectar productos históricos → [Separar dependientes potenciales de resultados que cambian](../observacion-y-tiempo/impacto-verificado.md)
- Complementa [Localizar la divergencia y comprobar si se puede atribuir](../observacion-y-tiempo/origen-del-cambio.md)
- Complementa [Reconstruir qué ocurrió, qué se observó y qué se sabía](../observacion-y-tiempo/tiempo-y-recalculo.md)
- Complementa [Separar dependientes potenciales de resultados que cambian](../observacion-y-tiempo/impacto-verificado.md)
- Complementa [Evaluar un cambio sin mover inadvertidamente el criterio](../evidencia-y-metodologia/promocion-versionada.md)

## Decisiones relacionadas

- [Buscar mejoras por etapa y sostener la práctica vigente](../../biblioteca/evolucion/instrumentos/senal/vigilancia.md)
- [Reconstruir una campaña incompleta](../../biblioteca/observacion/adquisicion/cobertura/inventario.md)
- [Encontrar objetos ausentes por sus huellas](../../biblioteca/observacion/adquisicion/cobertura/rastros.md)
- [Reanudar una enumeración que cambia mientras se recorre](../../biblioteca/observacion/adquisicion/lectores/apis/cursor.md)
- [Del documento a campos verificables](../../biblioteca/observacion/adquisicion/lectores/regiones.md)
- [Una URL estable devuelve cosas distintas](../../biblioteca/observacion/adquisicion/lectores/web/representacion.md)
- [Programar millones de fuentes intermitentes](../../biblioteca/observacion/adquisicion/planificacion/presupuesto.md)

---

[Mapa](../../MAPA.md) · sol.workflow-fuentes-cambiantes
