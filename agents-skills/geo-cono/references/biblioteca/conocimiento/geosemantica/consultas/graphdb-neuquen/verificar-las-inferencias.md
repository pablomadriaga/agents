# Verificar las inferencias

[GraphDB con los cursos de agua de Neuquén](../../../../../vigente/references/graphdb-neuquen.md)


Ejecutá [03 · Inferencias y controles](../../../../../../examples/graphdb-neuquen/03-inferencias.rq) en `empty` con `infer=true` y en `rdfsplus-optimized` con `infer=true` y `infer=false`. En Workbench usá el control de inclusión de inferencias. Por HTTP enviá `infer` como en el ejemplo de arriba.

| Qué comprueba la consulta | `empty` con inferencias | `rdfsplus-optimized` con inferencias | `rdfsplus-optimized` con `infer=false` |
| --- | --- | --- | --- |
| Limay es un `Rio` afirmado | true | true | true |
| Limay es un `CursoDeAgua` derivado | false | true | false |
| Limay tiene vínculo hidrográfico directo con Negro | false | true | false |
| Inversa, relación entre tributarios y geometría inventada del control | false | false | false |

Para verificar el origen por otro mecanismo, ejecutá estas consultas **por separado** en el repositorio inferido con inferencias habilitadas:

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
ASK FROM <http://www.ontotext.com/implicit>
WHERE { nqn:limay a nqn:CursoDeAgua }
```

Esperá `true`. El seudografo de GraphDB permite consultar los triples implícitos del grafo por defecto. Los dos controles siguientes acreditan que el tipo original está en su contexto y el tipo derivado queda fuera de ese grafo nombrado:

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
ASK WHERE { GRAPH nqn:hidrografia { nqn:limay a nqn:Rio } }
```

```sparql
PREFIX nqn: <urn:geo-cono:neuquen:>
ASK WHERE { GRAPH nqn:hidrografia { nqn:limay a nqn:CursoDeAgua } }
```

Esperá `true` y `false`, respectivamente. Si cambia el resultado, revisá reglas, contextos y triples afirmados. Los controles negativos describen qué quedó sin inferir con estos datos y reglas. `geof:distance` devuelve un valor calculado al consultar. En un perfil real, verificá la conformidad con formas SHACL que seleccionen sus clases y propiedades, con un nodo válido y otro inválido que sepas que las formas alcanzan. [Almacenamiento en GraphDB](https://graphdb.ontotext.com/documentation/10.8/storage.html) · [Consulta de explícitos e implícitos](https://graphdb.ontotext.com/documentation/11.4/query-behavior.html).

---

[Mapa](../../../../../MAPA.md) · doc.71ce6c67398867
