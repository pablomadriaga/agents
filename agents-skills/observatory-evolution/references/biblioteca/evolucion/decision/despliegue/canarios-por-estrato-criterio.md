# Promover y vigilar una mejora por estratos

ID `obs.evolucion.canario`

## Diseñar promoción
Fijá una señal por etapa: cobertura, demora, pérdida de procedencia o inestabilidad de resultados. Diseñá casos por familia y casos centinela, con método, versión, época y una métrica con intervalo interpretable.

## Comprobación
1. Compará control y candidato en corpus congelado. Si falla un centinela crítico retené la candidata aunque el promedio suba.
2. Elegí estrato de despliegue reversible. Mantén control concurrente si la fuente cambia con el tiempo. Confirma que el piloto cubre los contratos a los que se propone extender.
3. Registrá qué empeora, reintentos, tiempos y falsos negativos por estrato. Ante cambio de criterio, versioná la regla en una decisión separada.
4. Documentá promoción, observabilidad, fecha de revisión, responsable, salvaguarda de reversión y alcance de reproceso.

## Salida
Dictamen reproducible con condición de reversión comprobada. Conservá la evidencia de cambios de observabilidad separada de las métricas finales del hallazgo.

## Fuentes y rutas relacionadas

[evolucion.md](../../../../knowledge-core/evolucion.md) · [workflow-fuentes-cambiantes.md](../../../observacion/operacion/workflow-fuentes-cambiantes/metaobservacion-evaluacion-y-reprocesamiento.md) · Complementa [obs.evolucion.evidencia](../../instrumentos/senal/version-y-vigencia-criterio.md) · Verifica [obs.cambio.replay](../../instrumentos/lectura/contraste/comparacion-misma-captura-criterio.md)

## Decisiones relacionadas

- [Sombra, canario y reversión después de escribir](retorno.md)
- [Fijar qué mejora compensa qué riesgo](../evaluacion/margenes.md)

---

[Mapa](../../../../MAPA.md) · obs.evolucion.canario


## Contrastes y comprobaciones

- [¿Qué omisiones permite ver el ensayo?](../evaluacion/omisiones/soporte.md)
- [Ensayar una sustitución en ambos sentidos](simulacro.md)

[Mapa](../../../../MAPA.md)
