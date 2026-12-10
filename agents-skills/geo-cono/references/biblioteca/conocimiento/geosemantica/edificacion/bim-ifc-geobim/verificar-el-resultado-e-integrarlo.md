# Verificar el resultado e integrarlo

[BIM, IFC y conocimiento geoespacial](../../../../../vigente/references/bim-ifc-geobim.md)


- **En el IFC.** Abrí el archivo, verificá `FILE_SCHEMA`, huella y unicidad de `GlobalId` y cotejá `IfcRelAggregates` e `IfcRelContainedInSpatialStructure`. Compará el inventario con un extractor independiente o con un visor en el que puedas seleccionar por `GlobalId`. Usá IDS para las obligaciones de información de la entrega. Si el modelo carece de sólidos, comprobá la jerarquía y los elementos en el árbol del IFC.
- **En el grafo.** Compará los dos `GlobalId` de salida con el IFC y verificá sus contenedores y relaciones. Probá los negativos de la tabla. En un perfil operativo, SHACL puede verificar la forma de los identificadores, la procedencia y la cardinalidad de la contención principal cuando está declarada. La ruta de propiedades SPARQL del ejemplo funciona con razonamiento apagado. Si materializás pertenencia a planta como arista derivada, guardá la regla, la revisión y el camino IFC que la justifica. [SHACL](https://www.w3.org/TR/shacl/) · [PROV-O](https://www.w3.org/TR/prov-o/).
- **Desde el chat o una API.** El modelo de lenguaje identifica la intención y ofrece parámetros. El servicio resuelve alias, fija la revisión, valida acceso y ejecuta una consulta parametrizada de lectura. Devuelve resultados del grafo con fuente y, si existe un visor, un enlace que selecciona la revisión y el `GlobalId`. En ausencia de un IFC real, presentá los resultados como ejemplo sintético. [Spatial GraphRAG](../../../../../vigente/references/graphrag.md).
- **Al publicar contexto territorial.** Conservá vínculos distintos para parcela, dirección, activo y modelo urbano. Verificá georreferenciación y los puntos de control antes de superponer. Para navegación, sensores y visualización, mantené mapeos explícitos entre los identificadores de cada sistema y registrá revisión y tiempo.

---

[Mapa](../../../../../MAPA.md) · doc.a2bde88d837751
