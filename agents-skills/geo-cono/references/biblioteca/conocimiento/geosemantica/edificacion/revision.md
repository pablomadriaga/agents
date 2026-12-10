# Evitar cruces entre revisiones de un edificio

Definí qué identifica una revisión del modelo y qué relación responde la pregunta. Contención primaria, referencia adicional, hueco que vacía un elemento, relleno del hueco y contacto físico requieren predicados diferentes. Una puerta puede rellenar un hueco sin ser la entidad que representa el vacío. Registrá GlobalId, modelo, versión, clase, relación de origen y transformación. Si un exportador regenera IDs, conservá el emparejamiento con evidencia y ambigüedad.

## Consulta comprobable

Ejemplo local SPARQL 1.1 sobre una **proyección definida aquí**. Cada grafo nombrado contiene una sola revisión, con su modelo y etiqueta dentro del propio grafo. El extractor materializa la planta de contención primaria tras recorrer espacios y relaciones jerárquicas válidas. Exigí que la planta y el componente pertenezcan a esa revisión. Para buscar huecos que atraviesan físicamente una planta necesitás además geometría y una prueba de intersección.

~~~sparql
PREFIX p: <urn:prueba:>
SELECT DISTINCT ?g ?pieza ?id ?planta WHERE {
  VALUES (?modelo ?rev ?planta) { (p:M "r5" p:Norte) }
  GRAPH ?g {
    ?g p:modelo ?modelo ; p:revision ?rev .
    ?pieza a p:IfcOpeningElement ; p:globalId ?id ; p:plantaPrimaria ?planta .
    ?planta a p:IfcBuildingStorey .
  }
}
~~~

Si pedís ventanas, cambiá la clase y la relación de acuerdo con el contrato de extracción. Para subtipos materializá o consultá la jerarquía elegida. En un grafo plano vinculá cada extremo **y la relación** a la revisión mediante la entidad de afirmación. Comparar una constante con otra copia de sí misma admite versiones mezcladas. Una etiqueta de versión sin modelo también puede colisionar.

Prueba mínima. Incluí un hueco vigente, otro solo en la revisión vieja, otro modelo con la misma etiqueta, una puerta vigente, un hueco con solo referencia secundaria y otro sin planta resuelta. La consulta debe devolver únicamente el primero. Contabilizá los descartados por causa y verificá unicidad de modelo y edición por grafo antes de aceptar. DISTINCT puede ocultar caminos duplicados. Auditá aparte ambigüedad de contención y completitud del mapeo.

[Semántica de consulta sobre grafos nombrados](https://www.w3.org/TR/sparql11-query/#queryDataset).


## Contrastes y comprobaciones

- [Un componente atraviesa dos plantas. ¿A cuál pertenece?](geobim.md)
- [Contrastar hechos, inferencias y cálculo espacial](../consultas/consultas.md)
- [Contención de componentes en BIM e IFC](contencion-criterio.md)

[Mapa](../../../../MAPA.md)
