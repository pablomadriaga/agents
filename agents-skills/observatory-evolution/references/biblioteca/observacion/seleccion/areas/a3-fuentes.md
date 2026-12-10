# A3 Fuentes

[Áreas de investigación](../../../../investigacion-observatorios/areas.md)


**Pregunta.** ¿Qué rasgos de una fuente predicen el lector adecuado, la pérdida probable y la frecuencia de observación? ¿Vale la pena adaptar la frecuencia cuando hay poco historial?

- **Disciplinas y métodos.** Muestreo temporal, archivística web e ingeniería de ingestión. DCAT describe datasets, distribuciones y servicios. DQV, una nota de trabajo de W3C, aporta vocabulario para dimensiones y métricas de calidad. HTTP define validadores para solicitudes condicionales. Cho y Garcia-Molina estudian políticas de refresco bajo restricciones de recursos. [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) · [DQV](https://www.w3.org/TR/vocab-dqv/) · [RFC 9110, solicitudes condicionales](https://www.rfc-editor.org/rfc/rfc9110.html#name-conditional-requests) · [Políticas de refresco](https://cui.unige.ch/tcs/cours/algoweb/2006/articles/crawler.pdf)
- **Implementaciones y skills.** dlt permite leer incrementalmente usando un cursor cuando la fuente lo admite. Firecrawl aporta skills de búsqueda, captura y rastreo. ChangeDetection.io aporta monitoreo de páginas. Evaluar la cobertura de cada lector por campos, períodos y registros observables. [dlt](https://dlthub.com/docs/general-usage/incremental/cursor) · [Firecrawl Skills](https://github.com/firecrawl/skills) · [ChangeDetection.io](https://github.com/dgtlmoon/changedetection.io)
- **Hipótesis.** Perfilar estructura, estabilidad de identificadores, frecuencia, volatilidad, trazabilidad, efimeridad y costo de lectura. Una política adaptativa gana si captura más cambios relevantes con el mismo presupuesto, o logra cobertura equivalente con menos lecturas. E02

---

[Mapa](../../../../MAPA.md) · doc.0247ae1b07a1f9
