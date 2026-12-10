# Qué versión se observó y qué cambió

[Metodologías científicas para adquirir datos de fuentes difíciles](../../../../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md)


1. **Preservá la representación.** Registrá URL o localizador, origen, hora y zona de captura, código de respuesta, negociación de contenido o idioma, huella, solicitud normalizada y revisión del contrato. Vinculá recursos secundarios cuando la evidencia dependa de ellos. Una página compuesta puede requerir capturas asociadas de las respuestas que aportaron sus datos. [Modelo de coherencia temporal](https://arxiv.org/abs/1402.0928) · [Guía de captura web](../../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)
2. **Probá cambios de extracción con comparación cruzada.** Sobre los mismos bytes, ejecutá lector anterior y candidato, y compará identidades, cobertura de campos, unidades y ejemplos anotados. Con el mismo lector, compará capturas anteriores y actuales de un ámbito conocido. Si la diferencia aparece al variar ambos, conservá las combinaciones y documentá qué origen sigue indeterminado. [USC, mantenimiento de envoltorios](https://www.isi.edu/results/publications/15995/wrapper-maintenance-a-machine-learning-approach/)
3. **Rastreá el dato hasta su elemento de origen.** Para un documento preservá página, región, orden, idioma, modelo y transformaciones. Para un campo crítico verificá contra la fuente y mantené la forma original junto con la normalizada. Los cambios de puntuación, códigos o escala requieren evaluación por campo. [ENO, segmentación y reconocimiento](https://hislab.quarto.pub/dokumentation.html)
4. **Versioná decisiones y salidas derivadas.** Un mismo original puede tener diferentes lecturas. Un hecho puede tener varias evidencias y mediciones. Guardá claves de entidad, relación o afirmación, sus versiones y los productos afectados. La decisión de recalcular se apoya en las relaciones registradas entre evidencia, observación, transformación y resultado. [Identidad y revisión](../../../../../../investigacion-observatorios/identidad-deduplicacion-y-revision.md) · [Monitoreo incremental](../../../../../../investigacion-observatorios/monitoreo-incremental.md)

---

[Mapa](../../../../../../MAPA.md) · doc.ef6b903330aeaa
