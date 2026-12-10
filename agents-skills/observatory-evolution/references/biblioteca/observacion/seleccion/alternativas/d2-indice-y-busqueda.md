# D2 Índice y búsqueda

[Alternativas arquitectónicas](../../../../investigacion-observatorios/alternativas.md)


**Evidencia documental.** SKOS describe relaciones y vocabulario controlado. FTS5 provee búsqueda léxica. Contextual Retrieval reporta resultados de recuperación en corpus propios. Ninguno mide cómo resuelven tareas de observatorios distintos agentes. [SKOS](https://www.w3.org/TR/skos-reference/) · [SQLite FTS5](https://sqlite.org/fts5.html) · [Anthropic](https://www.anthropic.com/engineering/contextual-retrieval)

| Opción | Beneficio | Costo o riesgo | Cuándo elegirla |
|---|---|---|---|
| Índice manual por intención e ID | Resuelve rutas y versiones exactas con costo operativo bajo. | Requiere mantener alias y puede fallar ante peticiones inesperadas. | Si cubre el conjunto ciego de tareas y sus dependencias críticas. |
| Índice exacto y búsqueda léxica | Admite consultas abiertas y conserva un mecanismo para resolución exacta. | Sinonimia y solicitudes bilingües pueden debilitar el ranking. | Si mejora recuperación y éxito final con costo moderado. |
| Índice exacto y recuperación híbrida | Puede recuperar métodos descritos con vocabularios diferentes. | Introduce indexación, costos y riesgo de recuperar referencias obsoletas o parecidas pero incorrectas. | Si la mejora persiste en tareas ciegas y el sistema registra versión, recuperación y decisión del agente. |

**Hipótesis de partida.** Usar resolución exacta para dependencias declaradas. Considerar la similitud como apoyo para descubrir candidatos. El indicador de decisión es éxito de tarea con referencias vigentes, junto con costo y errores de selección. E01

---

[Mapa](../../../../MAPA.md) · doc.c5e688459e84d9
