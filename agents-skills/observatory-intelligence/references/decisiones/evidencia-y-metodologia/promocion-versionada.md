# Evaluar un cambio sin mover inadvertidamente el criterio

¿La mejora se sostiene con la misma regla de evaluación y en los casos críticos?

Adoptar, pilotear o retener un método bajo el mismo criterio y casos críticos.

[Abrir el fundamento](../../knowledge-core/reference/gobierno-de-evidencia.md#evolución-con-protocolo-fijado)

## Insumos

- control y candidato versionados
- corpus común y política fijada
- regresiones y centinelas

## Evidencia

- diferencias con soporte comparable
- dictamen, centinelas y reversión

## Criterio y detención

Evaluar control y candidato con el mismo corpus, centinelas y política. Registrar revisiones y efectos posteriores.

Una mejora que elimina un control, cambia la pregunta o falla un centinela queda retenida para revisión.

- La nueva versión altera membresías de productos publicados → [Separar dependientes potenciales de resultados que cambian](../observacion-y-tiempo/impacto-verificado.md)
- Requiere [Separar dependientes potenciales de resultados que cambian](../observacion-y-tiempo/impacto-verificado.md)
- Requiere [Publicar un hallazgo que pueda impugnarse y reconstruirse](afirmacion-y-objecion.md)
- Complementa [Descubrir preguntas y separar exploración de contraste](../inferencia-y-descubrimiento/exploracion-adaptativa.md)

---

[Mapa](../../MAPA.md) · sol.promocion-versionada
