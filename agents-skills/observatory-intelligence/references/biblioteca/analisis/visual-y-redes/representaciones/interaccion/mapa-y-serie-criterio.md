# Vincular mapa y serie por identidad verificable

ID `obs.visual.vistas`

## Contrato interactivo
Fijá unidad de selección, orientaciones temporales, denominador, escala, versión de geografía y tabla de correspondencias. La selección es un conjunto de IDs compartido. Para selección agregada conservá los IDs subyacentes, incluida la semántica de miembros que cambian.

## Procedimiento
1. Derivá ambas vistas de la misma consulta versionada y preservá los filtros iniciales.
2. Propagá selección de mapa a serie y viceversa mediante IDs. Diferenciá filtro, selección realzada y navegación a detalle. Exportá el estado con corte, filtros e IDs.
3. Verificá casos de selección vacía, filtro que oculta la selección, borde temporal, registros duplicados y vuelta desde detalle. Recalculá conteo y conjunto de miembros desde bytes guardados.
4. Medí si el agente o usuario puede encontrar, explicar y volver a una marca bajo tarea constante. Si cambia instrumento visual, compará resultado, tiempo y errores con datos y filtros iguales.

## Instrumento
Generá la vista enlazada y el recibo desde el mismo corte. La comprobación de paridad usa miembros e IDs, incluso si el recuento se mantiene.

## Fuentes y rutas relacionadas

[visual-y-redes.md](../../../../../knowledge-core/reference/visual-y-redes.md) · [vista_eventos.py](../../../../../knowledge-core/scripts/vista_eventos.py) · [observacion-revisable.md](../../../../../knowledge-core/cases/observacion-revisable.md) · Complementa [obs.ciencia.identificacion](../../../../ciencia-de-datos/inferencia/causalidad/explicaciones-rivales-criterio.md) · Verifica [obs.evolucion.linaje](../../../../evolucion/decision/linaje/recalculo-selectivo-criterio.md)

## Decisiones relacionadas

- [Vistas enlazadas sin cambiar a escondidas el denominador](seleccion.md)
- [¿La visualización nueva mejora el descubrimiento?](../../../../evolucion/instrumentos/analisis/vista.md)

---

[Mapa](../../../../../MAPA.md) · obs.visual.vistas
