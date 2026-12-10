# 5. Materializá Parquet y medí el límite

[pandas para observatorios](../../../../investigacion-observatorios/pandas-para-observatorios.md)


Escribí cortes con esquema explícito y unidades registradas. Elegí particiones por campos que realmente se usan para los recortes, por ejemplo año o mes efectivo, y medí el efecto sobre cantidad y tamaño de archivos. Guardá un manifiesto con cortes, versión de esquema, archivos, hashes y versión del escritor. Para corregir un dato que migra de período, incluí los dos períodos en el alcance y verificá que su clave quede exactamente donde corresponde. [E/S en pandas](https://pandas.pydata.org/docs/user_guide/io.html), [monitoreo incremental](../../../../investigacion-observatorios/monitoreo-incremental.md).

Para leer, proyectá columnas y aplicá filtros en el motor. La documentación de `read_parquet` describe el filtrado por filas con el motor PyArrow y la proyección por columnas. La salida se materializa como DataFrame. Medí tiempo, pico de memoria de todo el proceso, volumen leído y tamaño del resultado con el corte habitual y uno pesado. Un proceso en bloques puede resolver operaciones independientes o estadísticas combinables, como suma y conteo. Para unicidad o joins globales, probá un motor o una etapa que sostenga el estado global dentro del presupuesto. Compará contra la referencia por claves y cantidades antes de promoverla. [read_parquet](https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html), [guía de escala](https://pandas.pydata.org/docs/user_guide/scale.html).

---

[Mapa](../../../../MAPA.md) · doc.806e76a140cf6e
