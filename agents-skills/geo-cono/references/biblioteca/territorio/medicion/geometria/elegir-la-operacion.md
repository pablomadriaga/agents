# Elegir la operación

[Cálculo geoespacial](../../../../vigente/references/geometria.md)


| Pregunta | Operación | Caso que la refuta |
| --- | --- | --- |
| ¿Está dentro de la zona? | Definí si el borde cuenta. Usá el predicado topológico que coincida con esa definición y el par de tipos | Punto sobre borde, sobre vértice y dentro de hueco |
| ¿Qué objetos están a una distancia máxima? | Distancia geodésica o en CRS proyectado apropiado y unidades convertidas. Preferí una operación indexable cuando exista | Punto justo dentro y justo fuera del umbral y distancia medida desde el borde o desde el centroide |
| ¿Cuánto se intersectan dos polígonos? | Filtro de candidatos seguido de intersección exacta. Registrá área/unidad o razón y denominador | Contacto de borde con área cero, geometría inválida y multiparte |
| ¿Qué activo toca el tramo? | Intersección 2D sobre las revisiones acordadas y verificación de contexto si importa causación o tránsito | Puente y cauce coincidentes en planta, sin conexión material implícita |
| ¿Se puede llegar en bicicleta? | Red con sentido, costo, restricciones, anclajes y estado del tramo por fecha | Camino interrumpido, entrada privada o ruta en sentido contrario |

Leé la semántica de `geometry` y `geography` de cada función. En PostGIS, `ST_DWithin` opera en unidades del CRS para `geometry` y en metros para `geography`. Verificá el modelo esferoidal y la indexación según tipo y versión. Ensayá una medida conocida, bordes, nulos y geometrías vacías. [ST_DWithin](https://postgis.net/docs/ST_DWithin.html) · [ST_Relate](https://postgis.net/docs/ST_Relate.html) · [ST_IsValid](https://postgis.net/docs/ST_IsValid.html).

---

[Mapa](../../../../MAPA.md) · doc.e85edde998df44
