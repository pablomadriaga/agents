# Verificación antes de publicar

[pandas para observatorios](../../../../investigacion-observatorios/pandas-para-observatorios.md)


Prepará un archivo de prueba con siete registros lógicos. Incluí dos copias exactas de `001`, dos revisiones de `002`, un `003` ausente del catálogo, una clave vacía y una fecha inválida en `004`. Con el contrato del caso, esperá siete leídos, dos en cuarentena, cinco válidos previos a la conciliación, cuatro revisiones únicas y tres filas efectivas. En un cruce izquierdo con un catálogo que contiene `001` y `002`, esperá dos coincidencias y un huérfano visible. Separá las copias de `001` con el límite de un bloque y repetí con otro tamaño. Cambiá el orden de llegada de las revisiones. A igualdad de política, los IDs efectivos y los conteos deben coincidir. Los valores son resultados esperados de un caso de prueba.

Agregá una llave repetida al catálogo y exigí que se detenga la promoción. En pruebas independientes, agregá un literal `NA` válido, una hora local ambigua, una fila mal formada al inicio de un bloque y un cambio de esquema. Interrumpí la escritura antes de publicar, repetí el mismo lote y verificá que el corte anterior y el historial sigan disponibles. Leé el Parquet con el mismo filtro por dos caminos y compará claves, tipos aceptados y métricas. Registrá entorno, mecanismo de lectura, conteos, hashes, límites y resultado esperado versus observado. [Controles de parseo](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html), [controles de cruce](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html), [lectura de Parquet](https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html).

---

[Mapa](../../../../MAPA.md) · doc.6686297e491479
