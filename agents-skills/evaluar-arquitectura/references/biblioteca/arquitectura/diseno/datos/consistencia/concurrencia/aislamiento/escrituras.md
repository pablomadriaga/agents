# Una invariante sobre varias filas que falla con dos escrituras válidas

Escribí la condición sobre el conjunto completo. Si deben quedar dos operadores activos, prepará tres y abrí dos transacciones. Ambas leen tres activos, cada una retira a uno distinto y ambas escriben filas diferentes. Si las dos confirman queda uno. Proteger la versión de cada fila editada puede dejar intacto el conflicto sobre la lectura del conjunto.

Compará una decisión serializable con reintento de la transacción completa, una fila guardiana por unidad de invariante y un rediseño que asigne derechos acotados de retiro. Verificá que todas las vías de escritura participen, incluidos lotes. Para el guardián, tomá exclusión antes de decidir y asegurá lectura actual según la semántica efectiva del motor.

Forzá la intercalación con barrera después de ambas lecturas y registrá confirmación, aborto, reintento y respuesta observable. Variá unidad para detectar serialización innecesaria de unidades independientes. Una ejecución sin anomalías bajo carga aleatoria aporta evidencia débil si nunca produjo el orden peligroso.

## Para profundizar

[Contrato del informe arquitectonico](../../../../../../../vigente/references/informe.md) · [Por qué comparar una alternativa fuerte](../../../../../../../evidencia/decision/alternativas/contraste/historia/criterio.md)

## Decisiones relacionadas

- [Diseñar el límite que protege una invariante](../../../../dominio/agregado.md)
- [Distinguir espera de conexión, espera de bloqueo y CPU](bloqueo.md)
- [Qué devolver cuando el cliente reintenta una escritura confirmada](../trazado.md)

---

[Mapa](../../../../../../../MAPA.md) · a.escrituras
