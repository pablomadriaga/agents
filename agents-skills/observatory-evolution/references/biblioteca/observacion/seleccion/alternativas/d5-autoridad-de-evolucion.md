# D5 Autoridad de evolución

[Alternativas arquitectónicas](../../../../investigacion-observatorios/alternativas.md)


**Evidencia documental.** En canarying se comparan un candidato y un control y se limita el alcance del cambio. Para evaluar el propio evaluador, la autoridad de aprobación y la versión de los criterios son decisiones de este proyecto. [Google SRE Workbook](https://sre.google/workbook/canarying-releases/)

| Opción | Beneficio | Costo o riesgo | Cuándo elegirla |
|---|---|---|---|
| Revisión manual de cada propuesta | Hace visibles los cambios de significado y los casos raros. | Puede frenar actualizaciones rutinarias y acumular pendientes de mantenimiento. | Si hay pocos cambios o decisiones materiales difíciles de codificar. |
| Automatizar detección y ensayos con autoridad definida según el tipo de cambio | Reduce trabajo repetido y conserva una decisión trazable sobre cambios de método y criterios. | Exige reglas claras para clasificar cambios y revisar casos ambiguos. | Si las pruebas distinguen cambios editoriales, operativos y metodológicos. |
| Promoción y reversión automáticas con criterios predefinidos | Permite reaccionar más rápido a regresiones operativas. | Los criterios pueden omitir pérdidas de cobertura, sesgos o cambios de interpretación. | Para cambios acotados cuya calidad y reversibilidad se puedan medir en uso. |

**Hipótesis de partida.** El mismo componente puede sugerir una mejora de su evaluación. Registrar quién puede aplicarla y someterla a un conjunto de pruebas identificado de antemano. El ensayo debe intentar aprobar un candidato modificando el umbral que lo juzga. E08

---

[Mapa](../../../../MAPA.md) · doc.53c511218f81b4
