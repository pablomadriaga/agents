# Confirmar segmentos y rezagos en una reserva disjunta

ID `obs.ciencia.reserva`

## Contrato
Fijá unidad, período, predictores que estaban disponibles, denominador, efecto mínimo, rezagos posibles, explicaciones rivales y unidad de independencia. Un rezago respeta tiempo real dentro de la entidad. Con series solapadas o cohortes repetidas, justificá la unidad de inferencia antes del contraste.

## Procedimiento
1. En exploración, analizá faltantes y soporte. Buscá segmentos acotados y rezagos exactos. Contrastá contra composición, estacionalidad y cobertura en el mismo soporte.
2. Congelá predicados, cantidades de candidatos y ajustes antes de tocar la reserva. Usá un identificador o huella del plan separado de la reserva.
3. Verificá en bloques independientes con soporte definido. La prueba de signos unilateral toma los bloques que superan el efecto mínimo como éxitos. Los empates cuentan a favor de la nula y los ajustes obligatorios se condensan por el peor resultado. Controlá multiplicidad según el plan congelado.
4. Informá magnitud, denominadores, discrepancias y resultados exploratorios o nulos. Exhibí evidencia que cambiaría la confirmación. Para demostrar capacidad del instrumento, corré el script existente con un caso con señal y un negativo.

## Límite
La confirmación corresponde al soporte y diseño. Si la reserva fue usada para elegir umbral o si quedan pocos bloques independientes, el resultado se conserva como exploratorio.

## Fuentes y rutas relacionadas

[descubrimiento-ejecutable.md](../../../../knowledge-core/descubrimiento-ejecutable.md) · [inferencia-y-descubrimiento.md](../../../../knowledge-core/reference/inferencia-y-descubrimiento.md) · [descubrimiento_calculo.py](../../../../knowledge-core/scripts/descubrimiento_calculo.py) · Complementa [obs.ciencia.identificacion](../causalidad/explicaciones-rivales-criterio.md) · Verifica [obs.evolucion.evidencia](../../../evolucion/instrumentos/senal/version-y-vigencia-criterio.md)

## Decisiones relacionadas

- [Descubrir sin gastar la confirmación](reserva.md)
- [Reconstruir qué se sabía al predecir](../tiempo/reloj.md)

---

[Mapa](../../../../MAPA.md) · obs.ciencia.reserva
