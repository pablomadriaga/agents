# Medoides cuando el representante debe existir

Seleccioná k observaciones que minimicen la suma de disimilitudes al representante más próximo. Conservá la matriz o una función versionada, su simetría, empates y soporte comparable. El representante queda inspeccionable incluso con distancias sobre texto, redes o perfiles mixtos.

En PAM evaluá reemplazar un medoide por un candidato. Guardá para cada caso el primer y segundo costo para recalcular la pérdida si sale su representante. Repetí intercambios que reduzcan la suma hasta estabilizar. Contrastá reinicios. Si la matriz cuadrática es inviable, extraé varias submuestras, ajustá candidatos allí y puntuá sobre toda la población por bloques.

Una clase pequeña puede faltar en todas las submuestras. Medí cobertura de estratos y la cola de distancia además de pérdida media. Si exigís al menos un representante por clase, declaralo como restricción. Estudiá empates y sensibilidad a duplicados antes de llamar típico a un registro.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html) · [PAM](https://scikit-learn-extra.readthedocs.io/en/stable/modules/cluster.html)

## Decisiones relacionadas

- [K-means y prototipos medios](kmeans.md)
- [¿Qué significa que dos casos se parezcan?](../parecido.md)
- [¿Los grupos sobreviven a otra muestra?](../estabilidad.md)

---

[Mapa](../../../../../MAPA.md) · o.medoides
