# Evaluar unidades de ejecución y despliegue

Usá esta ficha cuando la decisión implique reinicios, publicación independiente, ventanas operativas, aislamiento de fallos, escalado separado, cumplimiento o equipos con cadencias distintas. Exige la reconstrucción confirmada. El mapa lógico de módulos aporta contexto para decidir qué fronteras físicas se justifican.

1. Para cada componente relevante registrá **artefacto | proceso o instancia | quién lo publica | qué comparte | quién lo opera | cómo vuelve atrás**. Contrastá pipeline, manifiestos, arranque y evidencia operativa. Una ubicación distinta en el repositorio dice poco sobre la independencia de publicación o recuperación.
2. Tomá el recorrido que más importa. Marcá dónde comparte memoria, CPU, estado, colas, recursos externos y fallo. Precisá qué sucede durante un reinicio o rollback con trabajo en curso, con consumidores anteriores y con una migración de esquema. Para una integración trazá tiempo límite, presión de carga, acumulación, reintentos y recuperación.
3. Formulá al menos la opción actual y la alternativa viable más fuerte. Hay mecanismos intermedios como mantener un despliegue único con mejor aislamiento de recursos, ejecutar un trabajador separado con el mismo artefacto o publicar servicios de forma independiente. Indicá qué parte cambia de cadencia, recursos, contrato y propiedad. Justificá la opción por el vínculo con escenarios confirmados.
4. Probá si se puede publicar o revertir una unidad manteniendo la otra operativa. Buscá dependencias invisibles en migraciones, formatos de mensajes, versiones de cliente, secretos, descubrimiento y monitoreo. Estimá costo recurrente de soporte, guardia, trazas, contratos y gestión de dependencias.

Compará con los mismos casos de carga, despliegue y fallo en cada alternativa. Documentá estrategia de migración y quién verifica objetivos. Acordá criterios como tiempo de indisponibilidad, atraso máximo, presupuesto de error, pérdida tolerable de trabajo o reducción de despliegues coordinados. Si un objetivo operativo justifica más complejidad y hay capacidad de sostenerla, agregala. Si es una hipótesis, usá un ensayo acotado para medirla antes de repartir estado o desplegar otro servicio.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../../vigente/procedimiento-previo.md) · [informe.md](../../../../../vigente/references/informe.md) · Requiere [arq.diagnostico.escenarios](../../../decision/calidad/priorizar-criterio.md) · Complementa [arq.decision.datos](../../datos/autoridad/propiedad-criterio.md) · Complementa [arq.decision.alternativas](../../../decision/calidad/matriz-criterio.md)

## Decisiones relacionadas

- [Dónde aislar saturación y caídas](../../operacion/fallo/aislamiento.md)
- [Revertir después de que el código nuevo escribió datos](retorno.md)

---

[Mapa](../../../../../MAPA.md) · arq.decision.despliegue
