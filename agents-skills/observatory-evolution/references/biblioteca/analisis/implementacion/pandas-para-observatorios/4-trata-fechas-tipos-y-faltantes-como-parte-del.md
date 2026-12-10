# 4. Tratá fechas, tipos y faltantes como parte del método

[pandas para observatorios](../../../../investigacion-observatorios/pandas-para-observatorios.md)


- **Elegí tipos por significado.** Identificadores con estructura léxica quedan en texto. Para cantidades enteras que admiten ausencia, elegí un tipo entero anulable como `Int64` y verificá que sobreviva la escritura y relectura. Revisá categorías nuevas, precisión de decimales y rango de los valores disponibles. [Enteros anulables](https://pandas.pydata.org/docs/user_guide/integer_na.html), [faltantes en pandas](https://pandas.pydata.org/docs/user_guide/missing_data.html).
- **Separá fecha civil de instante.** Usá una fecha para la unidad que observa el calendario y UTC para cruzar instantes de orígenes distintos. Cuando el texto trae offset, `to_datetime` con `utc=True` normaliza los instantes. Esa opción localiza en UTC valores sin zona. Para horas locales sin offset, resolvé primero la zona de origen y la política para horas ambiguas e inexistentes. Conservá el texto original, el motivo de rechazo y la zona del calendario con que se agrupa. [to_datetime](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html), [zonas horarias y cambios de hora](https://pandas.pydata.org/docs/user_guide/timeseries.html).
- **Clasificá la ausencia antes de agregar.** Identificá cero observado, ausencia real, censura por umbral, dato inaplicable y falla de captura. Si convertís valores inválidos a un marcador temporalmente, registrá cuántos eran inválidos y adjuntá sus localizadores. Para cada tasa guardá numerador, denominador elegible, excluidos por causa y cobertura. Recalculá con una política alternativa justificada si cambia una conclusión. [Faltantes en pandas](https://pandas.pydata.org/docs/user_guide/missing_data.html), [descubrimiento y contraste](../../../../investigacion-observatorios/metodologias-de-descubrimiento.md).

---

[Mapa](../../../../MAPA.md) · doc.54db037b0d2d87
