# Separar consultas, comandos e historia

Separar modelos de lectura y decisión puede hacerse en el mismo almacén. Para lecturas costosas probá primero índice o proyección materializada y medí frescura. Si se tolera atraso, devolvé posición aplicada y permití esperar la propia escritura o leer del origen autoritativo.

Conservar eventos como fuente de verdad exige poder reconstruir decisiones con versiones de reglas, orden, datos externos congelados y transformaciones históricas. Una bitácora parcial sirve a otras preguntas. Identificá requisitos de rectificación, minimización y retención antes de fijar inmutabilidad.

Reconstruí desde cero y desde instantánea sobre la misma posición. Compará estado, decisiones y huellas por entidad. Suprimí efectos externos durante replay. Si la auditoría solo necesita cambios puntuales, compará costo de una historia versionada más simple.

## Para profundizar

[Evaluar arquitectura](../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../vigente/references/informe.md) · [CQRS](https://martinfowler.com/bliki/CQRS.html)

## Decisiones relacionadas

- [Persistir y avisar sin perder ni repetir efectos](mensajeria/bandeja.md)
- [Base compartida y autonomía de escritura](autoridad/propiedad_dato.md)

---

[Mapa](../../../../MAPA.md) · a.proyeccion
