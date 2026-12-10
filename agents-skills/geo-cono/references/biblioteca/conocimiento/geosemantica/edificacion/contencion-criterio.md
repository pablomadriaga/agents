# Contención de componentes en BIM e IFC

Aplicá esta ficha al listar ocurrencias por edificio y planta en una revisión de un modelo IFC. La regla de pertenencia depende de si el pedido se refiere a contención principal, referencia a otra planta o intersección geométrica.

## Procedimiento

1. Fijá archivo, esquema `FILE_SCHEMA`, disciplina, hash y revisión. Resolvé edificio y planta a sus `GlobalId` dentro del mismo alcance. Si hay varios candidatos para un alias, conservá las opciones con sus relaciones y pedí la información que desambigua.
2. Consultá las ocurrencias de la clase acordada, por ejemplo `IfcWindow`. Verificá si el modelo usa proxys o ensamblajes para parte del inventario. Conservá esos casos con su evidencia y registrá la limitación de cobertura al listar.
3. Seguí `IfcRelContainedInSpatialStructure` al contenedor principal. Si es un espacio, ascendé por `IfcRelAggregates` a planta y edificio. Verificá la cadena, los identificadores y la cardinalidad. Conservá `IfcRelReferencedInSpatialStructure` como una relación adicional. La pertenencia por geometría requiere sólidos utilizables, sistema de referencia y una regla de intersección explícita.
4. Entregá `GlobalId`, nombre, clase, revisión, contenedor, edificio y camino de relaciones. Guardá aparte las ocurrencias de ubicación indeterminada. En RDF mantené el contexto de revisión, las relaciones IFC y los datos de origen. Si derivás pertenencia a planta, preservá la regla y el camino de evidencia.

## Control y resultado

El fixture `chatex1` devuelve V-201 y V-202 por planta para la revisión de arquitectura del ejemplo. Una está contenida directamente y la otra vía espacio. La ventana referenciada desde otra planta y la homónima de otro edificio quedan excluidas por sus relaciones e IDs. Cotejá la salida contra el árbol IFC o un extractor independiente. El fixture carece de sólidos de ventanas, por lo que acredita la consulta de contención.

[BIM, IFC y GeoBIM](../../../../vigente/references/bim-ifc-geobim.md) · [Fixture IFC](../../../../../examples/bim-chatex1/chatex1.ifc) · [Consulta SPARQL](../../../../../examples/bim-chatex1/ventanas-planta-2.rq)

## Fuentes y rutas relacionadas

[bim-ifc-geobim.md](../../../../vigente/references/bim-ifc-geobim.md) · [chatex1.ifc](../../../../../examples/bim-chatex1/chatex1.ifc) · [ventanas-planta-2.rq](../../../../../examples/bim-chatex1/ventanas-planta-2.rq) · Complementa [geo.modelado.ontologias](../vocabularios/preguntas-de-competencia-criterio.md)

## Decisiones relacionadas

- [Un componente atraviesa dos plantas. ¿A cuál pertenece?](geobim.md)

---

[Mapa](../../../../MAPA.md) · geo.geobim.contencion


## Contrastes y comprobaciones

- [Evitar cruces entre revisiones de un edificio](revision.md)

[Mapa](../../../../MAPA.md)
