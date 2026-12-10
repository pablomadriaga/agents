# ¿Cómo volver atrás después de empezar a escribir el esquema nuevo?

Definí funciones viejo→nuevo y nuevo→viejo, dominio admitido y equivalencia exigida. Probá ambas composiciones. Si dos estados nuevos distintos se traducen al mismo viejo, la inversa requiere información auxiliar o restringir temporalmente qué estados se admiten. Un registro de pérdida hace visible el riesgo, aunque por sí solo no reconstruye el dato.

Durante convivencia priorizá una autoridad. Si ambas representaciones comparten transacción, verificá la invariante al escribir. Si se sincronizan en diferido, conservá versión causal y rechazo de cambios atrasados. El relleno histórico solo debe escribir si la revisión leída sigue vigente.

Ensayá reversión con lector antiguo, escritor antiguo y registros creados después de la expansión. Verificá también restauración de copias y consumidores de exportaciones. Señalá el primer paso que exige reparación hacia adelante.

## Para profundizar

[Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [PAR](https://martinfowler.com/bliki/ParallelChange.html)

## Decisiones relacionadas

- [Revertir después de que el código nuevo escribió datos](../../../diseno/transicion/compatibilidad/retorno.md)
- [Mensajes en vuelo y compatibilidad real de consumidores](atrasados.md)
- [Extraer una capacidad gradualmente sin doble autoridad](../../../diseno/transicion/compatibilidad/extraccion.md)

---

[Mapa](../../../../../MAPA.md) · a.doble
