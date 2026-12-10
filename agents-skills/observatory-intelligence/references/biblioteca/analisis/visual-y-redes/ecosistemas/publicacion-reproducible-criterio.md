# Componer pandas, R, Julia y Quarto con contratos

ID `obs.ecosistemas.composicion`

## Elegir fronteras de ejecución
La frontera debe seguir el contrato. Usá preparación tabular en pandas o SQL, inferencia explícita en R, simulación y optimización cuando Julia aporta un solver o integración concreta, y Quarto para reproducir la publicación. Comenzá por la combinación mínima que verifica la pregunta.

## Interoperabilidad
1. Fijá esquema, unidad, timestamps y zona, valores ausentes, categorías, semilla, IDs y orden independiente. Usá artefactos con huella en la frontera si el resultado será recargado.
2. Probá el intercambio con un fixture que incluya Unicode, nulos, fechas con zona y enteros grandes. Verificá ida y vuelta. Ante un puente en proceso como RCall, comprobá versión de R/Julia y semántica de tipos.
3. Separá código, entorno y caché del informe. Generá tablas de entradas y resultados, recibo de versiones de datos, entorno y configuración. Promové un resultado solo si se reproduce a partir de fuentes selladas.
4. Cuando haya modelo de optimización, devolvé restricciones, estado del solver, tolerancia, caso factible de referencia y sensibilidad. Cuando el informe cambie, rastreá qué hallazgo e insumo cambiaron.

## Salida
Manifiesto reproducible por etapa y producto. Probá con un recálculo pequeño conocido antes de usar procesos especializados o acelerar una sección.

## Fuentes y rutas relacionadas

[julia-y-r-interoperabilidad.md](../../../../investigacion-observatorios/julia-y-r-interoperabilidad.md) · [pandas-para-observatorios.md](../../../../investigacion-observatorios/pandas-para-observatorios.md) · [composicion.md](../../../../knowledge-core/composicion.md) · Complementa [obs.ciencia.reserva](../../../ciencia-de-datos/inferencia/descubrimiento/prueba-de-signos-criterio.md) · Verifica [obs.evolucion.evidencia](../../../evolucion/instrumentos/senal/version-y-vigencia-criterio.md)

## Decisiones relacionadas

- [Combinar Python, R, Julia y una vista JavaScript](intercambio.md)
- [Comprobar el mismo bosque entre motores](../../../ciencia-de-datos/mineria/anomalias/aislamiento/ensambles/implementacion/paridad.md)

---

[Mapa](../../../../MAPA.md) · obs.ecosistemas.composicion
