# Elegir enlace y corte en un dendrograma

Empezá por observaciones separadas, fusioná la pareja de grupos con menor costo y guardá hijos, tamaño y altura. Enlace simple preserva cadenas y admite puentes. Completo penaliza el par más lejano y responde a extremos. Promedio combina todas las distancias entre grupos y depende de su composición.

Ward minimiza incremento de dispersión cuadrática euclídea. Para dos grupos el incremento es el cuadrado de la distancia entre medias por el producto de tamaños dividido por su suma. Verificá si la biblioteca espera observaciones, distancias o cuadrados y cómo escala alturas. Probar con tres puntos conocidos descubre errores de doble cuadrado.

Elegí nivel por resolución de la decisión y estabilidad de coasignación. Rotar ramas deja intacta la filiación. La proximidad horizontal de hojas dibujadas carece de interpretación métrica autónoma.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html)

## Decisiones relacionadas

- [¿Qué significa que dos casos se parezcan?](parecido.md)
- [¿Los grupos sobreviven a otra muestra?](estabilidad.md)

---

[Mapa](../../../../MAPA.md) · o.jerarquia
