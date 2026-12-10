# ¿Los grupos sobreviven a otra muestra?

Congelá cohorte de comparación y repetí ajustando todo el preprocesamiento dentro de cada réplica. Remuestreá unidades independientes, por ejemplo emisores completos. Sobre los IDs comunes registrá para cada par cuántas veces fue conjuntamente observable y cuántas quedó unido. Publicá el cociente y su soporte. Esto evita confundir una permutación de etiquetas con un cambio real.

Compará particiones mediante concordancia corregida por azar. Declará tratamiento del ruido y repetí con y sin excluidos. Una silueta alta entre pocos aceptados puede ocultar abandono masivo. La silueta compara distancia interna media con distancia media al grupo rival más cercano en la métrica declarada. Examiná formas no convexas y grupos unitarios por separado.

Para cortes sucesivos distinguí desaparición, división y fusión mediante una tabla de solapes sobre panel común. Conservá altas y bajas aparte. Una partición estable que solo reconoce proveedor exige revisar adquisición.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html)

## Decisiones relacionadas

- [¿Qué significa que dos casos se parezcan?](parecido.md)
- [DBSCAN para formas irregulares con ruido](densidad/dbscan.md)
- [Mezclas gaussianas y pertenencia incierta](mezcla.md)
- [¿Los islotes de una proyección son grupos reales?](../../../analisis/visual-y-redes/representaciones/proyeccion.md)
- [Elegir enlace y corte en un dendrograma](jerarquia.md)
- [HDBSCAN y persistencia de grupos](densidad/hdbscan.md)
- [K-means y prototipos medios](prototipos/kmeans.md)
- [Medoides cuando el representante debe existir](prototipos/medoides.md)

---

[Mapa](../../../../MAPA.md) · o.estabilidad
