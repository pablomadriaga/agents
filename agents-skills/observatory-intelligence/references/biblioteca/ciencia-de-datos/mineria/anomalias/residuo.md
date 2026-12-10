# Algo se disparó el martes. ¿Respecto de qué normalidad?

Elegí unidad, calendario, horizonte de aviso y costo de omisión. Verificá cobertura y cambios de lector antes de ajustar. Para tasas modelá el denominador expuesto. Un cociente extremo con dos oportunidades tiene otra incertidumbre que con miles. Separá día de semana, feriados, cierres y tendencia usando solo pasado disponible.

Construí una referencia ingenua estacional. Sobre residuos comparables calculá mediana m y MAD = mediana de |r−m|. La escala 1,4826·MAD aproxima desviación bajo normalidad. Si MAD vale cero informá degeneración y usá tolerancia instrumental o distribución discreta justificada. Con asimetría fuerte tratá colas por separado. Conservá el valor original.

Pico aislado, secuencia improbable y cambio de régimen requieren alarmas diferentes. Validá por episodio, demora, falsos avisos por turno y carga de revisión. Agrupá avisos contiguos con una regla fijada antes de evaluar. Probá primero una regla simple bajo el mismo presupuesto.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [OUT](https://scikit-learn.org/stable/modules/outlier_detection.html)

## Decisiones relacionadas

- [Isolation Forest. Cuándo una observación fácil de aislar importa](aislamiento/ensambles/bosque.md)
- [Rareza local entre vecinos de densidad desigual](lof.md)
- [Distinguir pulso, cambio de nivel y deriva](../../inferencia/tiempo/ruptura.md)
- [Denominadores, desaparición selectiva y cotas](../../inferencia/panel.md)

---

[Mapa](../../../../MAPA.md) · o.residuo
