# A7 Evolución

[Áreas de investigación](../../../../investigacion-observatorios/areas.md)


**Pregunta.** ¿Qué evidencia permite decir que una nueva versión mejora una capacidad? ¿Cómo se detectan regresiones tardías y cambios en los criterios de aprobación?

**Fuentes de evolución.** [Seguimiento de disciplinas, métodos y algoritmos](../../../ciencia-de-datos/descubrimiento/metodologias-de-descubrimiento/evolucion-del-conocimiento-cientifico.md) y [evaluación de capacidades a partir de galerías](../../../analisis/visual-y-redes/representaciones/inteligencia-visual/galerias-como-fuentes-vivas.md).

- **Disciplinas y métodos.** Evaluación continua, ingeniería de confiabilidad y gestión de cambios. Canarying compara un candidato con un control en una exposición acotada. OpenTelemetry define señales operativas. Inspect AI aporta un marco para tareas, evaluaciones y resultados de agentes. [Google SRE Workbook](https://sre.google/workbook/canarying-releases/) · [OpenTelemetry Signals](https://opentelemetry.io/docs/concepts/signals/) · [Inspect AI](https://inspect.aisi.org.uk/)
- **Implementaciones y skills.** Inspect AI y su repositorio son candidatos para repetir evaluaciones de navegación. Las skills de Dagster y los controles de calidad de Nimrod ofrecen piezas para instrumentar procesos y detectar deterioro de salidas. Comparar también una revisión manual con ejecuciones registradas antes de adoptar un marco. [Repositorio Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) · [Dagster Skills](https://github.com/dagster-io/skills) · [Nimrod Fisher](https://github.com/nimrodfisher/data-analytics-skills)
- **Hipótesis.** Registrar el ciclo de descubrir, evaluar madurez, comparar, validar, versionar y observar en uso. La comparación debe fijar qué criterio y qué conjunto de pruebas se aplican. Una modificación del criterio genera su propia decisión y deja disponible la evaluación original. [D5](../alternativas/d5-autoridad-de-evolucion.md) · E08 · E09

---

[Mapa](../../../../MAPA.md) · doc.8517937cf51bf4
