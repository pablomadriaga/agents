# Qué contiene el grafo

[GraphDB con los cursos de agua de Neuquén](../../../../../vigente/references/graphdb-neuquen.md)


El [archivo RDF en TriG](../../../../../../examples/graphdb-neuquen/neuquen.trig) usa identificadores locales para Limay, Neuquén y Negro. La AIC documenta que los dos primeros forman el río Negro. Las geometrías, la superficie urbana, el cauce de control y la lectura hidrológica son **sintéticos**. Las distancias del ejercicio corresponden a esas representaciones. [AIC, la cuenca](https://www.aic.gob.ar/Sitio/lacuenca) · [Ejercicio de ontologías de CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html).

| Grafo nombrado | Contenido |
| --- | --- |
| `nqn:esquema` | Clases locales y axiomas RDFS que se probarán. |
| `nqn:hidrografia` | Ríos y relaciones directas, con fuente enlazada en el grafo de procedencia. |
| `nqn:referenciasExternas` | Enlace didáctico a GeoNames, atribuido por separado. |
| `nqn:geometrias` | Superficie de prueba y ejes de cauces, con WKT en CRS84, longitud y latitud. |
| `nqn:control` | Curso de prueba sin geometría, consultable aunque la distancia quede indeterminada. |
| `nqn:observaciones` | Lectura sintética con propiedad observada, instante, valor, unidad y cero de escala. |
| `nqn:procedencia` | Referencia a la AIC y actividad de generación sintética. |

El perfil usa **GeoSPARQL** para geometrías, **SOSA / SSN** mediante los términos SOSA de observación y resultado, **OWL-Time** para el instante y el **NERC Vocabulary Server** para el código de la unidad metro en P06. **HY_Features** es la referencia conceptual hidrográfica. Los axiomas de prueba son locales. Una integración completa con HY_Features requiere comprobar las clases y relaciones del perfil elegido. Para ampliar a calidad, cobertura o NetCDF, seleccioná términos de SeaDataNet, ENVO o CF Standard Names según lo que acredite la fuente. [SOSA / SSN](https://www.w3.org/TR/vocab-ssn/) · [OWL-Time](https://www.w3.org/TR/2017/REC-owl-time-20171019/) · [P06, metro](https://vocab.nerc.ac.uk/collection/P06/current/ULAA/) · [HY_Features](https://docs.ogc.org/is/14-111r6/14-111r6.html).

Extracto del esquema y un hecho, con los prefijos definidos en el TriG:

```trig
nqn:esquema {
    nqn:Rio rdfs:subClassOf nqn:CursoDeAgua .
    nqn:contribuyeAFormar rdfs:subPropertyOf nqn:vinculoHidrograficoDirecto .
}
nqn:hidrografia {
    nqn:limay a nqn:Rio ;
        nqn:contribuyeAFormar nqn:negro .
}
```

---

[Mapa](../../../../../MAPA.md) · doc.4657aa436db83c
