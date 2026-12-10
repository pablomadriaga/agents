# Repetición entre motores y entornos

[Herramientas de análisis geoespacial](../../../../vigente/references/herramientas-analisis.md)


1. Fijá producto de entrada, formato, CRS, ejes, unidades, tolerancia, tratamiento del borde, grilla, máscara y transformación.
2. Ejecutá las mismas entradas de control en los motores que usarás. Compará IDs, cardinalidad, predicados, área, cobertura efectiva y unidades. Las tolerancias de comparación dependen de precisión y finalidad.
3. Si difieren, aislá operación, versión o configuración y revisá el contrato antes de publicar. Guardá un ejemplo mínimo con el caso positivo, borde, no coincidencia y dato sin cobertura cuando correspondan.
4. Conservá la ejecución completa como artefacto regenerable. Un proyecto SIG, cuaderno o tablero tiene que enlazar a sus fuentes, sus parámetros y las pruebas del cálculo que presenta.

---

[Mapa](../../../../MAPA.md) · doc.65b04020f2be99
