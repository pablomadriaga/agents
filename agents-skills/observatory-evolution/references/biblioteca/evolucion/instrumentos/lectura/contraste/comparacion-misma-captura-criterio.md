# Comparar lectores sobre el mismo original

ID `obs.cambio.replay`

## Preparación
Versioná ambos lectores y fijá captura, universo, filtros, criterio de validez y casos centinela. Ejecutá ambos sobre los mismos originales y preservá configuraciones, versión de dependencia y errores.

## Control reproducible
1. Comprobá entradas y hashes. Compará conjunto de IDs, valores materiales, cobertura y errores. Emití altas, bajas, reemplazos y cambios de campos con localizadores al original.
2. Validá cada diferencia material contra contrato y originales. Un ID nuevo que falla el contrato retiene el candidato, aun si mejora el conteo agregado.
3. Recalculá resultados con ambos métodos sobre el mismo soporte. Contrastá impacto por consumidor y partición, controles límite y tolerancias. La diferencia entre capturas con lector fijo es otro contraste.
4. Probá un replay y un recálculo completo. Preservá estado previo y recibo. Expresá qué se promueve, en qué alcance, qué queda en cuarentena y la condición de reversión.

## Fuentes y rutas relacionadas

[evolucion.md](../../../../../knowledge-core/evolucion.md) · [observacion-revisable.md](../../../../../knowledge-core/cases/observacion-revisable.md) · [event_study.py](../../../../../knowledge-core/scripts/event_study.py) · Complementa [obs.evolucion.linaje](../../../decision/linaje/recalculo-selectivo-criterio.md) · Verifica [obs.evolucion.canario](../../../decision/despliegue/canarios-por-estrato-criterio.md)

## Decisiones relacionadas

- [Cruzar captura y versión de lector sin confundir causas](replay.md)
- [El OCR mejora y los importes empeoran](../literal.md)

---

[Mapa](../../../../../MAPA.md) · obs.cambio.replay


## Contrastes y comprobaciones

- [Separar un defecto de captura de un cambio de lectura](../../../decision/linaje/propagar.md)

[Mapa](../../../../../MAPA.md)
