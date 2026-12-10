# Calidad de la relación resultante

[Calidad de capas y relaciones derivadas](../../../../vigente/references/calidad-relaciones.md)


| Relación que querés afirmar | Control positivo y caso adverso |
| --- | --- |
| Solapamiento con superficie | Verificá el área de una intersección conocida. Un borde o vértice compartido solo da contacto de área cero. |
| Contención | Especificá si cuenta tocar el borde. Incluí un punto sobre el límite y otro en un hueco. |
| Proximidad | Probá puntos a ambos lados del umbral y registrá unidades, método y anclajes. Revisá candidatos en la banda de incertidumbre posicional. |
| Vínculo por nombre o categoría | Comprobá identificadores, autoridad, vigencia y granularidad. Probá un homónimo o una clasificación que cambió entre versiones. |
| Conectividad | Probá un cruce a distinto nivel, un enlace de red verdadero y una arista interrumpida. Guardá sentido, modo y estado según la pregunta. |
| Cambio o inferencia ambiental | Comprobá que la diferencia persista con una comparación compatible y que su interpretación se apoye en evidencia adicional. Incluí una modificación de máscara, resolución o clasificación que genere un falso cambio. |

Para relaciones sensibles al borde, ejecutá un contraste con una tolerancia, resolución o versión alternativa respaldada por la fuente. Diferenciá resultado estable, dependiente del supuesto, indeterminado y descartado con evidencia. Un fragmento estrecho puede ser un efecto geométrico o un objeto real. Guardá el original, la regla aplicada y qué cambia antes de corregir, disolver o excluir fragmentos. [DE‑9IM en PostGIS](https://postgis.net/docs/ST_Relate.html) · [GeoSPARQL, relaciones espaciales](https://docs.ogc.org/is/22-047r1/22-047r1.html) · [Estudio de propagación de error en superposición](https://onlinelibrary.wiley.com/doi/10.1111/j.1538-4632.2005.00585.x).

### Qué guardar por relación

- IDs y revisiones de ambas entradas, alcance, fecha o intervalo y relación consultada.
- Operación, parámetros, tolerancia, CRS y motor efectivo. Agregá grilla, resolución y tratamiento de NoData si aplica.
- Resultado, unidad, denominador y área de cobertura efectiva cuando existan. Identificá exclusiones y pruebas de borde.
- Estado de interpretación, evidencia y regla o modelo si hay inferencia. En una afirmación pública, agregá fuente y quién puede revisarla.

---

[Mapa](../../../../MAPA.md) · doc.c26bd65e680bed
