# Reconciliar cortes incompletos

ID `obs.captura.cobertura`

## Insumos
Identidad estable por registro, universo esperado, estratos o páginas, último corte aceptado y recibo de la lectura actual. El contrato declara qué acredita completitud y qué cambios por lote son definitivos.

## Procedimiento
1. Separá tiempo del hecho, de captura y de aceptación. Guardá el original y asentá el intento como completo, parcial, incompatible o indisponible.
2. Formá el soporte comparable por estrato. Calculá elegibles, observados y válidos, y verificá el conjunto de IDs por estrato. La pérdida de una página es pérdida de observabilidad.
3. Sobre el soporte completo reconciliá altas, cambios y miembros indeterminados. Registrá bajas solo con retiro explícito o inventarios completos y compatibles. Conservá el estado previo aceptado fuera del soporte.
4. Reanudá desde cursor vigente o reconstruí un corte fijo. Compará el resultado incremental con un recálculo sobre los mismos bytes e IDs. Repetir la entrega debe dejar el estado invariante.

## Qué se puede publicar
Publicá las diferencias demostradas, la cobertura y el alcance de la indeterminación. Si observar 200 de 300 deja 100 sin cobertura, el número de retiros de esos 100 está entre 0 y 100 hasta reconciliarlos. Un total igual no certifica membresía igual. Si el lector cambió durante el corte, contrastalo sobre el original preservado.

## Fuentes y rutas relacionadas

[observacion.md](../../../../knowledge-core/observacion.md) · [observacion-identificabilidad.md](../../../../knowledge-core/reference/observacion-identificabilidad.md) · [laboratorio.md](../../../../knowledge-core/laboratorio.md) · Complementa [obs.captura.cursor](../lectores/apis/ventana-solapada-criterio.md) · Verifica [obs.cambio.replay](../../../evolucion/instrumentos/lectura/contraste/comparacion-misma-captura-criterio.md)

## Decisiones relacionadas

- [Denominadores, desaparición selectiva y cotas](../../../ciencia-de-datos/inferencia/panel.md)
- [Reconstruir una campaña incompleta](inventario.md)

---

[Mapa](../../../../MAPA.md) · obs.captura.cobertura


## Contrastes y comprobaciones

- [Qué permite dar por cerrado un intervalo](cierre.md)

[Mapa](../../../../MAPA.md)
