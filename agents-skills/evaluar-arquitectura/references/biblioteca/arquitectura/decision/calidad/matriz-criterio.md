# Comparar alternativas arquitectónicas fuertes

Empezá con una decisión explícita, la reconstrucción confirmada, el estado actual si existe y los escenarios priorizados. Formulá la mejor versión plausible de la opción inicial y de una alternativa que cambie un mecanismo importante. Puede cambiar quién concentra una invariante, quién posee el dato, cuál es el borde de un fallo o qué se publica en conjunto.

| Escenario o costo | Estado actual | Opción inicial | Alternativa fuerte |
| --- | --- | --- | --- |
| Restricción obligatoria con umbral | Cumple, falla o falta evidencia | Mismo criterio | Mismo criterio |
| Respuesta en el escenario prioritario | Medición y fuente | Resultado esperado y supuesto | Resultado esperado y supuesto |
| Escenario adverso y recuperación | Impacto y salida | Impacto y salida | Impacto y salida |
| Adopción, operación y evolución | Costo actual y rezago | Cambio inicial y costo recurrente | Cambio inicial y costo recurrente |
| Reversión | Debe poder preservarse o restablecerse | Camino, momento y responsable | Camino, momento y responsable |

Compará opciones con granularidad similar. Si a una le atribuís un contrato o mitigación viable, considerá la mejor mitigación viable de la otra. Ante evidencia desigual, explicitá cómo se obtuvo cada valor y qué medición reduciría la incertidumbre. Aplicá las restricciones primero. Entre las opciones elegibles, elegí la que responda mejor al orden acordado de escenarios. Si el costo de reversión es alto y falta evidencia decisiva, proponé un experimento, criterio y fecha para decidir.

Salida. Decisión concreta, capacidad ganada, consecuencia aceptada y condición verificable que podría cambiarla. Agregar componentes, interfaces o procesos puede ser la elección correcta cuando habilita requisitos que las demás opciones incumplen.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../vigente/procedimiento-previo.md) · [informe.md](../../../../vigente/references/informe.md) · Requiere [arq.diagnostico.escenarios](priorizar-criterio.md) · Complementa [arq.registro.adr](documentar-criterio.md)

## Decisiones relacionadas

- [Volver comparables las alternativas](escenarios.md)
- [Cruzar módulo, proceso, despliegue y propiedad de datos](matriz.md)

---

[Mapa](../../../../MAPA.md) · arq.decision.alternativas
