# Descubrimiento territorial

[Volver a geo-cono](../SKILL.md) · [Calidad de capas y relaciones](calidad-relaciones.md) · [Ciclo de análisis](ciclo-analisis.md)

Usá esta ficha para explicar una discrepancia, detectar qué esconde un agregado o averiguar si otra representación del territorio cambia una decisión. Empezá con la respuesta principal y guardá su cálculo reproducible antes de explorar ramificaciones.

## Encontrá qué cambia la decisión

1. **Fijá el punto de comparación.** Anotá qué se decidiría con el resultado de base, el universo, el denominador, la fecha y el método. Si comparás fuentes, calculá sobre soporte común cuando la pregunta lo permita. Conservá por separado regiones fuera de cobertura, observaciones sin medición y resultados negativos comprobados.
2. **Bajá del total a los casos.** Construí una tabla por entidad, zona, período o tramo con identificador, denominador, magnitud y diferencia. En una discrepancia de cobertura, conservá las dos direcciones y los solapamientos. Reconciliá el subtotal, el área de la unión y el total antes de atribuir contribuciones. Si hay doble conteo o categorías que se superponen, declaralo y ajustá la atribución.
3. **Priorizá por efecto.** Ordená los candidatos por aporte al total, impacto relativo con denominador explícito y capacidad de cambiar una prioridad, clasificación o decisión de publicación. Considerá tanto los casos grandes como los cambios de decisión locales que el total diluye. Usá un mapa de residuos, una tabla ordenada o una vista del grafo según cuál te deje volver al registro. Verificá hasta dos candidatos materiales con sus geometrías, aristas, filas o documentos de origen.
4. **Contrastá una explicación rival.** Para cada candidato que quieras publicar, elegí el cambio razonable que mejor separe el fenómeno de un artefacto. Ejecutá la comparación y registrá si la conclusión se mantiene, se debilita o queda indeterminada. Si buscás generalizar, fijá primero la afirmación, el método y la medida. Después comprobala en otra zona, período o fuente independiente que represente el uso previsto.
5. **Cerrá con evidencia.** Entregá la respuesta principal y hasta dos hallazgos adicionales. Para cada hallazgo dejá magnitud, unidad, denominador, alcance temporal y espacial, identificadores, fuente y revisión, localizador del cálculo, qué decisión cambia y qué ocurrió con la prueba rival. Si ninguno sobrevive, informá el resultado de la exploración y la evidencia faltante si es material.

## Elegí la comprobación que discrimina

| Si encontraste | Comprobá |
| --- | --- |
| Una diferencia concentrada en pocos objetos o bordes | Volvé a sus IDs y descomponé la diferencia por sentido. Compará una tolerancia, una revisión o un recorte respaldado por el productor. |
| Una prioridad que cambia al reagrupar | Recalculá la misma medida sobre dos geografías defendibles con cobertura y denominadores comparables. Mostrá qué entidad cambió de prioridad y la magnitud. |
| Una distancia corta que promete buen acceso | Compará la representación geométrica con la red de desplazamiento. Probá el tramo, restricción o enlace que más afecta la decisión y registrá qué parte de la red está observada. |
| Un patrón localizado en tiempo o espacio | Revisá cobertura, calidad, tamaño del grupo y alternativas de período, zona o escala. Si buscaste muchos cortes, registrá la búsqueda y reservá un contraste antes de promover el patrón. |
| Totales sin información del cruce | Verificá el universo compartido. Si A y B pertenecen a ese mismo universo, el mínimo de A fuera de B es `max(0, cantidad(A) − cantidad(B))`. Reportalo como cota y dejá el total exacto pendiente del cruce. |

## Cuándo ampliar la búsqueda

Si la pregunta se resuelve con una operación conocida sobre fuentes y versiones identificadas, respaldá el resultado con los metadatos del productor y una comprobación reproducible del artefacto. Buscá una fuente adicional cuando falte justificar una decisión, cambie el resultado bajo un supuesto defendible o haga falta un contraste independiente. Si queda abierta una duda material sobre significado, método, soporte del motor o validez de una inferencia, aplicá el [protocolo de investigación](investigacion.md). Un espejo del mismo dataset comparte origen con el original.

## Ejemplo de una discrepancia de cobertura

Una capa A tiene 20 ha fuera de B y B tiene 6 ha fuera de A. El agregado de A fuera de B contiene 14 ha de un polígono A-17 y 6 ha del resto, medidas en una unión sin doble conteo. A-17 explica el 70 % de ese sentido de la discrepancia. Antes de modificar una ficha territorial, recuperá A-17, revisá si la diferencia persiste con otra delimitación defendible y registrá cuánto cambia. Si el excedente cae dentro de la incertidumbre de borde, conservá el caso como indeterminado para esa decisión.

## Verificá el procedimiento

Compará en sesiones equivalentes una condición sin skill, la versión vigente y la candidata. Medí por separado si el dato quedó en un artefacto, si el agente dirigió una comprobación al caso y si informó un hallazgo útil y verificable. Repetí con casos reservados, casos sin hallazgo material y falsas pistas por cambios de cobertura o límites. Registrá conclusiones falsas, corrección de la respuesta principal, tiempo, búsquedas y tokens.
