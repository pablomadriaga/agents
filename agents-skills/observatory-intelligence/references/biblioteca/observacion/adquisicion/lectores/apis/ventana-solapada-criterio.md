# Cerrar una API paginada con revisiones

ID `obs.captura.cursor`

## Selección
Usá un ID de snapshot o una versión de colección si el servidor los ofrece. Si solo hay orden por tiempo, necesitás desempate por clave estable y una cota superior fija. Cuando el proveedor no sostiene ninguno, tratá el inventario como no atómico y documentá esa limitación.

## Recorrido
1. Fijá filtro, alcance, cota superior y contrato de paginación. Registrá cursor, token, hora y cuerpo de cada página.
2. Mantené el orden por (marca, clave). Solapá la siguiente ventana lo suficiente para cubrir el retraso observado. Reconciliá por identidad y revisión, preservando dos originales cuando una clave cambia sin nueva marca.
3. Escribí destino con operación idempotente y cerrá el checkpoint tras persistencia. Ante 429 respetá la indicación del proveedor y registrá el hueco como pendiente.
4. Probá parada después de recibir una página, antes de escribirla y después de escribir antes del checkpoint. El resultado debe converger, sin huecos ni duplicados.
5. Reconciliá periódicamente contra inventario de corte conocido para medir pérdidas fuera del solapamiento.

## Entrega
Contrato, límites, recibo por página, última posición confirmada y diferencia contra recálculo. Indicá si el procedimiento acredita cobertura completa o solo la reconciliación de la ventana observada.

## Fuentes y rutas relacionadas

[consumo-masivo-apis.md](../../../../../investigacion-observatorios/consumo-masivo-apis.md) · [workflow-fuentes-cambiantes.md](../../../operacion/workflow-fuentes-cambiantes/3-elegir-el-lector-y-fijar-su-contrato.md) · Requiere [obs.captura.cobertura](../../cobertura/cobertura-criterio.md) · Complementa [obs.datos.identidad](../../../../ingenieria-de-datos/historia/identidad/enlace/revision-y-deduplicacion-criterio.md)

## Decisiones relacionadas

- [Reanudar una enumeración que cambia mientras se recorre](cursor.md)

---

[Mapa](../../../../../MAPA.md) · obs.captura.cursor


## Contrastes y comprobaciones

- [Qué permite dar por cerrado un intervalo](../../cobertura/cierre.md)

[Mapa](../../../../../MAPA.md)
