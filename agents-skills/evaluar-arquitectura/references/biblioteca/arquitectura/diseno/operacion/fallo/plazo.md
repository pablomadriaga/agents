# Presupuesto de tiempo y reintentos en cadena

Partí del plazo visible y propagá presupuesto restante incluyendo cola, conexión y devolución. Si cada capa hace r intentos totales y hay d capas, un pedido puede inducir hasta r elevado a d intentos terminales. Elegí dueño del reintento, tope, espera variable y condiciones transitorias. Exigí idempotencia o consulta para efectos inciertos.

Separá saturación local, indisponibilidad remota y respuesta inválida. Limitar concurrencia protege recursos. Abrir circuito protege frente a una dependencia persistentemente fallida y requiere sondeos de recuperación. Una copia en caché exige edad máxima visible y segregación por permisos.

Medí éxito dentro de plazo por intención de usuario, amplificación, trabajo que continúa tras cancelación y recuperación. Ensayá ráfaga sincronizada tras retorno de la dependencia. Un promedio rápido entre éxitos puede esconder la mayoría perdida.

## Para profundizar

[Evaluar arquitectura](../../../../../vigente/procedimiento-previo.md) · [Contrato del informe arquitectonico](../../../../../vigente/references/informe.md) · [AWS](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

## Decisiones relacionadas

- [Dónde aislar saturación y caídas](aislamiento.md)
- [Persistir y avisar sin perder ni repetir efectos](../../datos/mensajeria/bandeja.md)
- [Distinguir espera de conexión, espera de bloqueo y CPU](../../datos/consistencia/concurrencia/aislamiento/bloqueo.md)
- [Verificar que la arquitectura cumple](medir-criterio.md)

---

[Mapa](../../../../../MAPA.md) · a.plazo
