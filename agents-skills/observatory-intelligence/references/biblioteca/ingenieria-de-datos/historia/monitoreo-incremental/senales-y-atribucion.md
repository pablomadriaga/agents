# Señales y atribución

[Monitoreo e incrementalidad en observatorios](../../../../investigacion-observatorios/monitoreo-incremental.md)


| Señal | Comparación mínima | Qué permite afirmar |
| --- | --- | --- |
| Binaria | Hash de los bytes conservados, con su formato, variante y alcance. | Cambió un artefacto concreto. Una recompresión, una firma o nuevos metadatos pueden explicar el cambio. [BagIt, manifiestos e integridad](https://www.rfc-editor.org/rfc/rfc8493) |
| Estructural | Diff de contrato y validación con ejemplos de claves, tipos, unidades, cardinalidad, obligatoriedad y dominio. En JSON, una representación canónica puede estabilizar el orden de las propiedades. | Cambió la estructura observada o se vulneró una expectativa. La normalización que elimina diferencias debe estar justificada por el contrato, incluido el significado del orden de un arreglo. [JSON Schema 2020-12](https://json-schema.org/draft/2020-12) · [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html) |
| Semántica | Alinear por entidad o sección y comparar valores, definiciones, cobertura, unidades, categorías, período y relaciones. Conservar pasajes o registros antes y después. | Cambió el significado dentro del alcance declarado. Un clasificador o modelo puede priorizar casos. Su interpretación queda respaldada por el fragmento, registro o evidencia que la sustenta. [W3C PROV](https://www.w3.org/TR/prov-overview/) |
| Estadística | Comparar tamaño y composición de población, faltantes, distribución, estacionalidad y magnitud del efecto con una referencia comparable. Fijar métricas y umbrales por variable. | Hay una diferencia medible en la población observada. Una alerta estadística inicia la investigación causal y puede reflejar cobertura parcial, tratamiento de faltantes o cambios metodológicos. [Evidently Data Drift](https://docs.evidentlyai.com/metrics/preset_data_drift) |

La señal y su origen son ejes independientes. Localizá la primera divergencia demostrable entre realidad, publicación, instrumento, método, conocimiento y propósito. Empezá por fijar versiones y cruzar capturas antiguas y nuevas con lectores y transformaciones antiguos y nuevos. Repetir un mismo insumo con un parser distinto aísla el efecto del parser si lo demás queda fijo. Repetir dos insumos con la misma cadena permite ubicar una diferencia publicada. Para atribuirla a la realidad, buscá evidencia independiente de que cambió el fenómeno y de que la cobertura es comparable. Una definición nueva puede alterar una serie sin cambiar los registros de origen. Conservá causas concurrentes, confianza, alcance y estado indeterminado donde la evidencia no alcanza. Atribución de cambios · Hipótesis y propósito

Da prioridad a capturar evidencia revisable, aun cuando la publicación cambie con más frecuencia de la que se puede leer. Registrá al menos la revisión o hash, localizador, hora de observación, cobertura, lector y configuración, y el punto del artefacto que sostiene el hallazgo. Distinguí vigencia en el dominio, publicación y observación cuando se conozcan. Si hay una corrección retroactiva, preservá la afirmación publicada originalmente junto con la revisión y su período de efectividad. Si hay límites de retención, registrá el material disponible y qué análisis depende de la fuente original. Tiempo y preservación · [W3C PROV](https://www.w3.org/TR/prov-overview/)

---

[Mapa](../../../../MAPA.md) · doc.89337c8f2f7ad4
