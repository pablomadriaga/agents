# Mensajes en vuelo y compatibilidad real de consumidores

Inventariá productor, versión de esquema, consumidores activos, trabajos diferidos, retención, archivos reinyectables y colas de fallos. La última fecha de despliegue deja fuera reenvíos históricos. Conservá versión de evento y definición de cada campo en el momento de emisión.

Para cada par productor–consumidor probá ausencia, nulo, valor nuevo de enumeración, cambio de unidad y mensaje repetido. Registrar éxito de deserialización es insuficiente. Compará la decisión y los efectos contra el contrato semántico. Si un traductor inventa valores imposibles de inferir, separá legado o estado indeterminado.

Revertí al consumidor viejo con mensajes nuevos pendientes. Si resulta inseguro, mantené traductor versionado, vaciá y conciliá o cambiá la estrategia de retorno. La retirada exige evidencia de agotamiento de todos los canales relevantes.

## Para profundizar

[Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [PAR](https://martinfowler.com/bliki/ParallelChange.html)

## Decisiones relacionadas

- [¿Cómo volver atrás después de empezar a escribir el esquema nuevo?](doble.md)
- [Persistir y avisar sin perder ni repetir efectos](../../../diseno/datos/mensajeria/bandeja.md)
- [Revertir después de que el código nuevo escribió datos](../../../diseno/transicion/compatibilidad/retorno.md)

---

[Mapa](../../../../../MAPA.md) · a.atrasados
