# OPTICS y cortes del perfil de alcanzabilidad

Fijá mínimo de vecinos y cota de exploración. Para expandir desde un núcleo p hacia q usá el mayor entre distancia núcleo de p y distancia p–q. Actualizá el mejor costo pendiente y expandí el menor. Registrá reinicios y predecesor. La posición en ese recorrido depende de la expansión.

Leé valles contiguos como agrupaciones candidatas. Una extracción por radio permite contrastar con DBSCAN dentro del alcance calculado. Una extracción por cambios relativos de pendiente busca bordes a distintas escalas. Documentá sensibilidad al parámetro de pendiente, al tamaño mínimo y a empates.

Volvé desde los valles a IDs y coordenadas originales. Si coinciden con lotes de carga o esfuerzo de muestreo, repetí dentro de exposición comparable. No interpretes el eje horizontal como tiempo.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html)

## Decisiones relacionadas

- [DBSCAN para formas irregulares con ruido](dbscan.md)
- [HDBSCAN y persistencia de grupos](hdbscan.md)

---

[Mapa](../../../../../MAPA.md) · o.optics
