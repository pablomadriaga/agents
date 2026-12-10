# Qué permite dar por cerrado un intervalo

Distinguí progreso de transporte, escritura duradera y cobertura certificada. Un cursor de reanudación puede avanzar por lotes confirmados mientras la frontera de completitud sigue en el primer hueco. Conservá inicio inclusivo, zona, precisión y desempate estable por identificador y revisión. Ante un fallo entre escritura y confirmación, releé y deduplicá por versión. Guardá también los intentos vacíos.

## Elegí la evidencia según la fuente

- Instantánea fija con manifiesto del productor. Verificá identidad del corte en todas las partes, listado de unidades esperadas, contenido por ID, revisiones, bajas y fin del recorrido. Reconciliá con lo persistido. Una suma compatible puede esconder una omisión y una repetición.
- Registro ordenado con compromiso explícito de continuidad. Validá secuencia sin saltos, límites de retención, particiones y marca definitiva del productor. Los huecos de una secuencia con números reservados requieren el contrato correspondiente.
- Paginación mutable sin garantía. Trabajá con solape y barrido histórico periódico. Dos pasadas idénticas pueden omitir siempre la misma partición. Etiquetá el alcance observado, dejá abierta la cobertura y pedí una exportación independiente o inventario autoritativo. Si aparecen revisiones retroactivas sin horizonte conocido, ninguna ventana finita garantiza cierre definitivo.

Ejemplo. La API repite una página al fallar una réplica y marca fin. Los bytes se guardan sin error. Si conciliás solo cantidad de respuestas y código HTTP el día parece completo. El manifiesto muestra una partición sin identidades persistidas. Mantené la última edición completa visible con su fecha, preservá la parcial por separado y registrá la deuda de recuperación. Si llega otro corte, conservá su identidad y reevaluá comparabilidad antes de combinar.

Para pasar a evaluación entregá huella, cobertura por estrato, claves y revisiones, fragmentos originales y limitaciones. Si la decisión es solo recuperar la captura, cerrá ahí.


## Contrastes y comprobaciones

- [Reconstruir una campaña incompleta](inventario.md)
- [Reconciliar cortes incompletos](cobertura-criterio.md)
- [Cerrar una API paginada con revisiones](../lectores/apis/ventana-solapada-criterio.md)
- [Separar un defecto de captura de un cambio de lectura](../../../evolucion/decision/linaje/propagar.md)

[Mapa](../../../../MAPA.md)
