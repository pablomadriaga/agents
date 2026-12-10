# DBSCAN para formas irregulares con ruido

Fijá métrica y unidad del radio. En coordenadas geográficas usá distancia geodésica compatible o proyección apropiada. En el tiempo, una ventana rectangular y una bola en espacio escalado admiten pares diferentes. Registrá la convención sobre contar el propio punto en el mínimo de vecinos.

Un núcleo alcanza la masa mínima en su radio. Conectá núcleos vecinos, anexá bordes alcanzables y dejá el resto como ruido. Una cadena de puntos núcleo puede unir dos aglomeraciones. Un borde vecino de dos grupos puede cambiar de asignación según el orden. Conservá ambos candidatos en decisiones sensibles.

Inspeccioná distancias al vecino que completa el mínimo. Barré radios y mínimos alrededor de escalas sustantivas. Reportá ruido por estrato, tamaños, puentes y estabilidad de núcleos. Si el radio que salva un grupo disperso fusiona los densos, pasá a una familia multiescala. Distinguir rareza de baja exposición requiere conocer dónde se observó.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html)

## Decisiones relacionadas

- [OPTICS y cortes del perfil de alcanzabilidad](optics.md)
- [HDBSCAN y persistencia de grupos](hdbscan.md)
- [¿Los grupos sobreviven a otra muestra?](../estabilidad.md)
- [Rareza local entre vecinos de densidad desigual](../../anomalias/lof.md)
- [¿Qué significa que dos casos se parezcan?](../parecido.md)

---

[Mapa](../../../../../MAPA.md) · o.dbscan
