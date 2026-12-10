# Cruzar módulo, proceso, despliegue y propiedad de datos

Dibujá una fila por capacidad y cuatro columnas. Quién puede cambiar el código, qué cae junto, qué se despliega y revierte junto, quién autoriza escrituras. Marcá qué columna necesita cambiar. Un puerto puede aislar una dependencia de código. Un trabajador ofrece otro dominio de fallo del proceso. Un despliegue separado exige compatibilidad de contratos. Cada opción puede conservar la misma contención de base.

Para una importación lenta, medí tiempo en cola, CPU, bloqueo, conexiones y latencia interactiva bajo la misma entrada. Contrastá concurrencia acotada dentro del proceso, trabajador con cupo de recursos y servicio independiente con su contrato de estado. Inyectá caída durante escritura, saturación del recurso común y actualización incompatible.

Si domina un bloqueo, probá granularidad de transacción e índices en las tres alternativas. Si se exige que la aplicación sobreviva a caída del importador, descartá las que compartan ese fallo. Si se requiere versión y reversión autónomas, exigí prueba de convivencia. Elegí la alternativa que cumple los escenarios prioritarios, aunque agregue componentes.

## Para profundizar

[Priorizar escenarios y tensiones](priorizar-criterio.md) · [Contrato del informe arquitectonico](../../../../vigente/references/informe.md) · [Por qué comparar una alternativa fuerte](../../../../evidencia/decision/alternativas/contraste/historia/criterio.md)

## Decisiones relacionadas

- [Dónde aislar saturación y caídas](../../diseno/operacion/fallo/aislamiento.md)
- [Base compartida y autonomía de escritura](../../diseno/datos/autoridad/propiedad_dato.md)
- [Volver comparables las alternativas](escenarios.md)
- [Organizar por flujo de cambio o por capa](../../diseno/modularidad/cortes/vertical.md)
- [Seguir una operación de extremo a extremo](../../reconstruccion/evidencia/recorrido.md)
- [Comparar alternativas arquitectónicas fuertes](matriz-criterio.md)

---

[Mapa](../../../../MAPA.md) · a.matriz
