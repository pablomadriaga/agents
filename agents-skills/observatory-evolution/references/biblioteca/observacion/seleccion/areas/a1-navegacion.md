# A1 Navegación

[Áreas de investigación](../../../../investigacion-observatorios/areas.md)


**Pregunta.** ¿Puede un agente resolver una tarea nueva cargando solo las referencias pertinentes? ¿Qué ocurre frente a una solicitud ambigua, una referencia obsoleta o una tarea que cruza dos áreas?

- **Disciplinas y métodos.** Arquitectura de información, documentación orientada a tareas y recuperación de información. Diátaxis distingue tutorial, procedimiento, referencia y explicación. Agent Skills separa descubrimiento, instrucciones y recursos bajo demanda. [Diátaxis](https://diataxis.fr/) · [Especificación Agent Skills](https://agentskills.io/specification#progressive-disclosure)
- **Implementaciones y skills.** Comparar un índice directo, búsqueda léxica con SQLite FTS5 y búsqueda híbrida con enriquecimiento de contexto. El encadenamiento de perfilado y auditoría de Nimrod ofrece un ejemplo de composición. El resultado de Anthropic pertenece a sus corpus y sirve para formular la comparación. [SQLite FTS5](https://sqlite.org/fts5.html) · [Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval) · [Nimrod Fisher](https://github.com/nimrodfisher/data-analytics-skills)
- **Hipótesis.** Una referencia directa por tarea común y un índice de apoyo alcanzan para la mayoría de los casos. Medir aciertos de selección, pasos obligatorios recuperados, tokens, saltos, citas vigentes, cumplimiento del método y éxito final. [D1](../alternativas/d1-una-dos-o-varias-skills.md) · E01

---

[Mapa](../../../../MAPA.md) · doc.012dd6a6a5e95c
