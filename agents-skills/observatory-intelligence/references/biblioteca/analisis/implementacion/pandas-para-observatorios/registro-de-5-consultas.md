# Registro de 5 consultas

[pandas para observatorios](../../../../investigacion-observatorios/pandas-para-observatorios.md)


La columna de evidencia enlaza la documentación oficial consultada para construir las decisiones, incluidos manuales recuperados por apertura directa.

| ID | Consulta exacta | Pregunta verificada | Evidencia primaria |
|---|---|---|---|
| PD01 | pandas official user guide read_csv chunksize dtype on_bad_lines usecols schema chunked ingestion scaling | Lectura por lotes, tipos y líneas inválidas | [read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html), [guía de E/S](https://pandas.pydata.org/docs/user_guide/io.html), [cambio del parser C en 3.1.0](https://pandas.pydata.org/docs/whatsnew/v3.1.0.html) |
| PD02 | pandas official merge documentation validate indicator null keys many to many | Cardinalidad y filas de cada lado del cruce | [DataFrame.merge](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html), [guía de combinaciones](https://pandas.pydata.org/docs/user_guide/merging.html) |
| PD03 | pandas official user guide duplicate data duplicated drop_duplicates duplicate labels provenance source file | Detección por columnas y etiquetas duplicadas | [DataFrame.duplicated](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html), [etiquetas duplicadas](https://pandas.pydata.org/docs/user_guide/duplicates.html) |
| PD04 | pandas official nullable integer missing data to_datetime utc mixed timezones categorical nullable dtypes | Tipos anulables, estados faltantes y normalización temporal | [Enteros anulables](https://pandas.pydata.org/docs/user_guide/integer_na.html), [datos faltantes](https://pandas.pydata.org/docs/user_guide/missing_data.html), [to_datetime](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [zonas horarias](https://pandas.pydata.org/docs/user_guide/timeseries.html) |
| PD05 | pandas official read_parquet filters columns engine pyarrow scaling larger than memory Parquet pushdown | Proyección, filtros y límite de materialización | [read_parquet](https://pandas.pydata.org/docs/reference/api/pandas.read_parquet.html), [guía de escala](https://pandas.pydata.org/docs/user_guide/scale.html) |

---

[Mapa](../../../../MAPA.md) · doc.b5182194af121b
