# Delimitar impacto y reprocesar solo resultados afectados

ID `obs.evolucion.linaje`

## Dependencias
Modelá entradas, operaciones y salidas versionadas. Registrá efectos por campo, clave, intervalo y contrato. Identificá cuándo una dependencia es posible y cuándo confirmó cambio de resultado.

## Recálculo
1. Marcá los IDs o particiones alterados y recorré dependientes alcanzables. Si un agregado combina horizontes, identificá qué ventanas cruzan el cambio.
2. Compará control y candidato solo sobre originales preservados y contratos comparables. Usá recibos con huellas.
3. Recalculá lo necesario y verificá un conjunto representativo contra recálculo completo. Los hashes iguales de agregados no bastan si la identidad de miembros o significado cambió.
4. Versioná los productos alterados, preservá los previos y anclá reversión a versión, entorno y captura. Publicá los resultados que sobreviven y el alcance todavía potencial.

## Salida
Mapa de impacto con evidencia por dependiente, fronteras de lo recalculado y contraste verificado. Incluí casos de late arrival, propagación parcial y producto con total estable.

## Fuentes y rutas relacionadas

[impacto.md](../../../../knowledge-core/impacto.md) · [gobierno-de-evidencia.md](../../../../knowledge-core/reference/gobierno-de-evidencia.md) · Requiere [obs.datos.identidad](../../../ingenieria-de-datos/historia/identidad/enlace/revision-y-deduplicacion-criterio.md) · Complementa [obs.cambio.replay](../../instrumentos/lectura/contraste/comparacion-misma-captura-criterio.md)

## Decisiones relacionadas

- [Hasta dónde reprocesar una corrección](impacto.md)

---

[Mapa](../../../../MAPA.md) · obs.evolucion.linaje


## Contrastes y comprobaciones

- [Separar un defecto de captura de un cambio de lectura](propagar.md)

[Mapa](../../../../MAPA.md)
