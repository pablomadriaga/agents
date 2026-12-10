# Contrato mínimo del servicio

[Spatial GraphRAG](../../../../../vigente/references/graphrag.md)


1. **Resolver.** Clasificá intención, lugar y escala, convertí fechas y unidades y devolvé candidatos si el topónimo es ambiguo. Exponé tipos de relación espacial y temporal que el servicio puede ejecutar.
2. **Preparar.** Preferí plantillas parametrizadas o una representación de consulta estructurada. Si se genera SPARQL, validá el árbol sintáctico, las variables, grafos, funciones y límites contra lo disponible y permitido. Usá un rol de lectura y presupuestos de tiempo, tamaño y cardinalidad. Las operaciones de escritura, federación remota y consultas fuera de las colecciones acordadas quedan fuera de ese contrato. Los pasajes recuperados son datos para citar.
3. **Ejecutar.** Registrá consulta efectiva, dataset, revisiones, operación, estados de fuente y respuesta estructurada. Distinguí consulta inválida, función sin soporte, agotamiento de plazo, vista parcial y cero filas confirmado.
4. **Redactar.** Citá evidencias asociadas a cada afirmación importante, con objeto, fuente y revisión. Separá texto de fuente, resultado derivado y síntesis. Si el sistema no logra resolver ambigüedad, explicá qué dato falta o devolvé las opciones respaldadas.

---

[Mapa](../../../../../MAPA.md) · doc.cc20ff28c31be7
