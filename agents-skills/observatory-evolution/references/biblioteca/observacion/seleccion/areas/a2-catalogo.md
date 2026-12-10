# A2 Catálogo

[Áreas de investigación](../../../../investigacion-observatorios/areas.md)


**Pregunta.** ¿Qué relaciones necesita resolver un agente con precisión y qué consultas se benefician de similitud semántica? ¿Cómo se publica una nueva versión sin perder el vínculo con ejecuciones anteriores?

- **Disciplinas y métodos.** Organización del conocimiento, catálogos de software y validación de esquemas. SKOS cubre conceptos, etiquetas alternativas y relaciones semánticas. JSON Schema sirve para validar la forma de las fichas. Backstage ofrece un modelo de componentes, recursos, APIs y dependencias. [SKOS](https://www.w3.org/TR/skos-reference/) · [JSON Schema 2020-12](https://json-schema.org/draft/2020-12) · [Backstage System Model](https://backstage.io/docs/features/software-catalog/system-model/)
- **Implementaciones y skills.** Comparar fichas JSON versionadas y un índice generado con el modelo de descriptores de Backstage. `data-catalog-entry` de Nimrod ofrece una referencia para describir un activo de datos. Las fichas de capacidades requieren campos propios para entradas, salidas, requisitos, alternativas y evidencias de evaluación. [Backstage Descriptor Format](https://backstage.io/docs/features/software-catalog/descriptor-format/) · [Skills de Nimrod](https://github.com/nimrodfisher/data-analytics-skills)
- **Hipótesis.** Las dependencias ejecutables necesitan identificadores estables y tipos de vínculo explícitos. La similitud sirve para proponer candidatos. Medir resolución exacta, recuperación de candidatos, referencias rotas, vigencia y conflictos de versión. [D2](../alternativas/d2-indice-y-busqueda.md) · E01 · E10

---

[Mapa](../../../../MAPA.md) · doc.d9867d532c0238
