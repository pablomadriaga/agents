# HDBSCAN y persistencia de grupos

Usá distancia de alcanzabilidad mutua entre dos puntos, el máximo entre distancia directa y las dos distancias núcleo. Esta transformación encarece puentes en zonas ralas. Un árbol de expansión mínima permite reconstruir componentes a distintos umbrales. Condensá ramas demasiado pequeñas.

Separá la escala local de densidad del tamaño mínimo de grupo. Verificá en la implementación si se acoplan por defecto y si el conteo incluye al propio punto. Variá uno dejando el otro fijo. Seleccionar por estabilidad acumulada favorece ramas persistentes. Elegir hojas busca grupos más finos y puede fragmentar.

Entregá árbol condensado, proporción excluida, casos fronterizos y persistencia al retirar una fuente completa. La fuerza de pertenencia describe estructura relativa a esa muestra. Para asignar casos nuevos declará si congelás grupos o reajustás el árbol y reconciliás identidades.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [CLUSTER](https://scikit-learn.org/stable/modules/clustering.html) · [HDB](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.HDBSCAN.html)

## Decisiones relacionadas

- [DBSCAN para formas irregulares con ruido](dbscan.md)
- [OPTICS y cortes del perfil de alcanzabilidad](optics.md)
- [¿Los grupos sobreviven a otra muestra?](../estabilidad.md)

---

[Mapa](../../../../../MAPA.md) · o.hdbscan
