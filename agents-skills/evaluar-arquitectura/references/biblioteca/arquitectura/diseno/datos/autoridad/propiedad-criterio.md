# Propiedad, consistencia y cruces de datos

Abrí esta ficha cuando varias piezas escriben el mismo estado, un esquema impide evolucionar, aparecen registros divergentes o se propone separar módulos, bases o procesos que hoy comparten transacciones.

1. Para cada dato que cambia la decisión registrá **fuente autorizada | escritores | lectores | clave y grano | restricciones | ciclo de vida**. Trazá altas, actualizaciones y borrados hasta los efectos externos. Contrastá migraciones, consultas, código y estado observado.
2. Dibujá el borde de consistencia actual. Nombrá las invariantes que requieren una transacción común, la latencia de lectura aceptable, qué operación tolera datos anteriores y cómo se recupera de una escritura parcial o un reintento. Identificá fugas por consultas directas, esquemas implícitos compartidos o replicación.
3. Elegí alternativas comparables. Un motor compartido puede preservar transacciones con un dueño de escritura claro por módulo. Una API, vista o proyección puede sostener lecturas y contratos independientes. Si separás físicamente el estado, precisá qué invariante cambia, cuánto retraso se tolera, cómo reconciliar y quién opera recuperación. Conservá el estado actual si existe como opción.
4. Trazá la transición con orden de migración, comprobación de equivalencia y condición de reversión. Si hay escrituras paralelas durante la transición, identificá fuente de verdad, período de coexistencia, detección de divergencia y procedimiento de corte.

Salida. Tabla de propiedad y transacciones, alternativas, riesgo por operación y chequeos sobre unicidad, integridad, duplicados, orden o latencia. Verificá la propiedad con una prueba de quién puede escribir y preservá los requisitos de consistencia y restauración al elegir tecnología.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../../vigente/procedimiento-previo.md) · [informe.md](../../../../../vigente/references/informe.md) · Complementa [arq.decision.modulos](../../modularidad/cortes/dependencias-criterio.md) · Complementa [arq.decision.despliegue](../../transicion/compatibilidad/despliegue-criterio.md)

## Decisiones relacionadas

- [Base compartida y autonomía de escritura](propiedad_dato.md)
- [Diseñar el límite que protege una invariante](../../dominio/agregado.md)

---

[Mapa](../../../../../MAPA.md) · arq.decision.datos
