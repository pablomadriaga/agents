# ¿Los islotes de una proyección son grupos reales?

Usá PCA como referencia lineal con escala elegida por significado. Inspeccioná cargas, varianza retenida y residuos de reconstrucción. Un atributo de baja variación puede ser decisivo aunque falte de los dos primeros ejes. Para relaciones locales compará proyecciones por vecindad sobre la misma matriz.

Con t-SNE variá perplejidad y semilla. Con UMAP variá vecindad y separación permitida. Medí para varios k la fracción de vecinos originales que conserva cada punto y localizá intrusos. Revisá los objetos que parecen separados en pantalla pero son próximos en el espacio original. Distancias entre islas, área aparente y orientación pueden depender del ajuste.

Seleccioná por IDs y trasladá el conjunto a distribuciones originales y cobertura por fuente. Confirmá cualquier agrupamiento allí y en otra muestra. Para comparar cortes distinguí reentrenar coordenadas de proyectar sobre una referencia fija.

## Para profundizar

[Visual Intelligence](../../../../investigacion-observatorios/inteligencia-visual.md) · [Análisis visual territorial y de redes](../../../../knowledge-core/reference/visual-y-redes.md) · [CQRS](https://martinfowler.com/bliki/CQRS.html)

## Decisiones relacionadas

- [¿Qué significa que dos casos se parezcan?](../../../ciencia-de-datos/mineria/agrupamiento/parecido.md)
- [¿Los grupos sobreviven a otra muestra?](../../../ciencia-de-datos/mineria/agrupamiento/estabilidad.md)
- [Qué mirar cuando todavía falta la pregunta](../galeria.md)

---

[Mapa](../../../../MAPA.md) · o.proyeccion
