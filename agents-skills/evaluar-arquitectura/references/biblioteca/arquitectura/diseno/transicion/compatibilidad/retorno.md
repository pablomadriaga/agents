# Revertir después de que el código nuevo escribió datos

Enumerá versiones simultáneas de escritor, lector, mensaje, esquema y trabajos diferidos. Probá viejo con viejo, viejo leyendo nuevo, nuevo leyendo viejo y ambos nuevos. Registrá incompatibilidad de escritura además de lectura. Incluir restauración y reenvío extiende el horizonte más allá del último proceso viejo.

Expandí con representación compatible. Migrá por lotes reanudables con marca de versión para evitar pisar escritura concurrente. Verificá claves, valores, nulos, unidades y diferencias por corte. Cambiá lectura gradualmente conservando reconciliación. Retirá representación antigua cuando ya no tenga consumidores ni sea necesaria para retorno.

Ensayá retorno después de una escritura que use semántica exclusiva nueva. Si el lector viejo pierde información, retroceder el binario es insuficiente. Definí conversión reversible, sombra persistida o reparación hacia adelante y el punto desde el que cada alternativa deja de ser segura.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [PAR](https://martinfowler.com/bliki/ParallelChange.html)

## Decisiones relacionadas

- [Extraer una capacidad gradualmente sin doble autoridad](extraccion.md)
- [Base compartida y autonomía de escritura](../../datos/autoridad/propiedad_dato.md)
- [Diseñar la prueba que puede invertir la recomendación](../../../decision/calidad/experimento.md)
- [Persistir y avisar sin perder ni repetir efectos](../../datos/mensajeria/bandeja.md)
- [Dónde aislar saturación y caídas](../../operacion/fallo/aislamiento.md)
- [¿Cómo volver atrás después de empezar a escribir el esquema nuevo?](../../../transicion/compatibilidad/esquemas/doble.md)
- [Mensajes en vuelo y compatibilidad real de consumidores](../../../transicion/compatibilidad/esquemas/atrasados.md)
- [Evaluar unidades de ejecución y despliegue](despliegue-criterio.md)

---

[Mapa](../../../../../MAPA.md) · a.retorno
