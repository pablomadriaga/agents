# Verificar que la arquitectura cumple

Vinculá cada propiedad decisiva con el escenario y ADR correspondientes. Elegí una prueba estática para reglas de dependencias, una prueba de integración para invariantes o contratos, o un ensayo operativo para rendimiento, releases y degradación. Elegí la señal más cercana al resultado buscado.

1. Definí **propiedad | evidencia inicial | método | umbral | frecuencia | responsable | acción al fallar**. Especificá unidades, datos, carga y entorno para que la prueba se pueda repetir.
2. Fijá la línea base con el sistema actual o la primera medición de referencia. Incluí un caso adverso que debería fallar si el mecanismo deja de funcionar. Ejemplos de propiedades comprobables son la ausencia de imports fuera de la API de un módulo, unicidad de un efecto al reintentar y publicación de un proceso sin reiniciar su consumidor.
3. Reservá gates de CI para señales estables y baratas. Para latencia bajo carga, degradación externa o rollback, seleccioná un ensayo que represente las condiciones normales y un caso límite. Si el entorno difiere de operación, registrá qué conclusión permite y qué medición queda pendiente.
4. Guardá resultado, versión y condición de revisión. Un fallo puede exigir corregir la implementación, volver a medir o reabrir el ADR si cambió el requisito o falló el mecanismo.

Salida. Una comprobación por escenario decisivo y un criterio explícito de aceptación. Si todavía faltan datos para fijar un umbral, proponé quién obtiene la línea base, en qué entorno y en qué plazo.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../../vigente/procedimiento-previo.md) · [informe.md](../../../../../vigente/references/informe.md) · Verifica [arq.decision.alternativas](../../../decision/calidad/matriz-criterio.md) · Verifica [arq.registro.adr](../../../decision/calidad/documentar-criterio.md)

## Decisiones relacionadas

- [Diseñar la prueba que puede invertir la recomendación](../../../decision/calidad/experimento.md)
- [Presupuesto de tiempo y reintentos en cadena](plazo.md)

---

[Mapa](../../../../../MAPA.md) · arq.verificacion.fitness
