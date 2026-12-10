# Ensayar una sustitución en ambos sentidos

Prepará una tabla de aceptación por versión, consumidor y categoría protegida. Registrá soporte independiente, faltantes de cada lector, falsos positivos, cambios de significado, costo bajo la misma carga y presupuesto de interrupción. Fijá antes los vetos y la acción al excederlos. Resolvé cada uno por separado. Una categoría ausente de la muestra queda pendiente.

1. Copiá en aislamiento el último estado publicado, puntero, esquema, cola, marcas de agua, versiones de datos y binarios. Guardá sus huellas y un corte posterior reproducible. Confirmá quién puede detener escrituras y quién autoriza el retorno.
2. Corré en sombra y compará en paralelo contra originales adjudicados. Verificá las salidas por identidad y por consumidor. Incluí retrasados, duplicados y al menos una operación que cambie el estado. Separá efectos externos para impedir envíos reales.
3. En el ensayo, provocá el motivo de retirada acordado. Detené la candidata, aislá derivados, restituí binario, configuración, esquema compatible y puntero anterior. Reaplicá escrituras posteriores desde el diario, con claves de idempotencia. Si hay conversión irreversible ensayá restaurar instantánea y reconstruir hacia adelante. Un correo ya emitido exige compensación.
4. Leé por la interfaz consumidora. Compará IDs, valores, totales, pendientes, duplicados, retraso y último corte contra el control actualizado. Probá repetir el retorno. Guardá diferencias, tiempo medido, pérdida efectiva y responsable. Un respaldo sin esta prueba deja el retorno pendiente.
5. Si falla un veto, retené la vigente y aislá la candidata. Si el único alcance acreditado es separable, habilitá solo ese segmento bajo vigilancia cuando el contrato lo permita. Si pasan todas las condiciones, adoptá en etapas con umbrales de retirada, vencimiento del seguimiento y comprobante por etapa. Si también falla la vigente, marcá los productos afectados e interrumpí su uso cuando corresponda.

El acta debe permitir a otra persona ejecutar la vuelta. Incluí versiones exactas, alcance recalculado, decisión, motivo, ubicación de pruebas y criterio de reapertura. Una baja de latencia con pérdida de claves históricas puede justificar conservar únicamente la optimización del transporte y volver a medir.


## Contrastes y comprobaciones

- [Separar un defecto de captura de un cambio de lectura](../linaje/propagar.md)
- [¿Qué omisiones permite ver el ensayo?](../evaluacion/omisiones/soporte.md)
- [Sombra, canario y reversión después de escribir](retorno.md)
- [Promover y vigilar una mejora por estratos](canarios-por-estrato-criterio.md)

[Mapa](../../../../MAPA.md)
