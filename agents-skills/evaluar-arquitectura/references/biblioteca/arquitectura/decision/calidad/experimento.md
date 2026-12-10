# Diseñar la prueba que puede invertir la recomendación

Escribí predicciones rivales sobre una variable observable y el umbral que cambiaría la elección. Si ambas predicen lo mismo, el ensayo es incapaz de discriminarlas. Congelá entrada, recursos, datos iniciales y política de reintentos. Alterná orden, separá calentamiento de estado estable y repetí con datos adversos.

Medí trabajo completado correctamente, distribución de latencia incluida la cola, saturación, pérdida, recuperación y horas operativas. Incluí timeouts en el denominador. Para facilidad de cambio, implementá la misma modificación representativa en copias y registrá contratos, equipos, pruebas y despliegues afectados.

El ADR identifica alcance, evidencia por versión, restricciones, rival fuerte, decisión, sacrificios, transición, reversión, responsable y señal de revisión. Si la prueba está pendiente, explicitá el dato desconocido y recomendación provisional. La comparación histórica de importador solo conserva reporte y condición de reversión.

## Para profundizar

[Priorizar escenarios y tensiones](priorizar-criterio.md) · [Contrato del informe arquitectonico](../../../../vigente/references/informe.md) · [Por qué comparar una alternativa fuerte](../../../../evidencia/decision/alternativas/contraste/historia/criterio.md)

## Decisiones relacionadas

- [Volver comparables las alternativas](escenarios.md)
- [Revertir después de que el código nuevo escribió datos](../../diseno/transicion/compatibilidad/retorno.md)
- [Registrar la decisión como ADR](documentar-criterio.md)
- [Verificar que la arquitectura cumple](../../diseno/operacion/fallo/medir-criterio.md)

---

[Mapa](../../../../MAPA.md) · a.experimento
