# Procesar flujos que exceden la capacidad de transferencia

ID `obs.datos.flujo`

## Contrato de reducción
Enumerá preguntas futuras y el soporte mínimo para responderlas. Elegí entre muestreo probabilístico con probabilidades conocidas, agregación conservando suficientes estadísticos o filtro con pérdidas declaradas. Versioná la función y el esquema.

## Estado y recuperación
Separá tiempo de evento y procesamiento. Fijá ventana, cota de demora, política de eventos tardíos, clave de partición, checkpoint y clasificación de pérdida. Definí si una corrección reemplaza una salida o la retracta y emite una revisión. Transferí el ID de ejecución hasta el destino.

## Prueba
Con una muestra preservada, compará salida en streaming contra cálculo batch. Perturbá el orden, duplicá eventos, atrasá uno más que la cota y reiniciá entre checkpoint y escritura. Reportá errores y qué inferencias ya no se pueden recuperar. Para una política de muestreo verificá sesgo en estratos raros y los denominadores que se publicarán.

## Fuentes y rutas relacionadas

[workflow-fuentes-cambiantes.md](../../operacion/workflow-fuentes-cambiantes/6-procesar-flujos-en-transito-y-mantener-histor.md) · [consumo-masivo-apis.md](../../../../investigacion-observatorios/consumo-masivo-apis.md) · Complementa [obs.datos.identidad](../../../ingenieria-de-datos/historia/identidad/enlace/revision-y-deduplicacion-criterio.md) · Verifica [obs.evolucion.linaje](../../../evolucion/decision/linaje/recalculo-selectivo-criterio.md)

## Decisiones relacionadas

- [Historial incremental local, remoto y CDC](../../../ingenieria-de-datos/historia/diario.md)
- [Programar millones de fuentes intermitentes](presupuesto.md)

---

[Mapa](../../../../MAPA.md) · obs.datos.flujo
