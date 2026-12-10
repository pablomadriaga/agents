# Cero errores observados y riesgo residual

Elegí la población que importa. Para riesgo de omisión son positivos confirmados elegidos con independencia de las salidas. Para riesgo por entrega son entregas. Declarar la unidad después de ver el resultado cambia la pregunta.

## Diseño con tamaño fijo

Si cada unidad es un ensayo Bernoulli independiente con probabilidad común p y hubo cero errores en n>0, la probabilidad de ese resultado es (1−p)^n. Igualándola a alfa obtenés el límite superior unilateral exacto U = 1−alfa^(1/n). Para exigir U ≤ δ, con 0<δ<1, planificá techo(log(alfa)/log(1−δ)) unidades. Con alfa=0,05 y δ=0,02 se necesitan 149. Con 12 sin fallos el límite aún ronda 22,1 %. Son ejemplos de diseño. El responsable del riesgo debe acordar δ. Para cálculo estable en Python usá -expm1(log(alfa)/n) y log1p(-delta) en el denominador del tamaño.

Si hay fallos, invertí la cola binomial acumulada hasta el número observado. Si hay varios estratos críticos con una garantía conjunta, distribuí el error familiar antes del ensayo, por ejemplo alfa/K por Bonferroni. Un seguimiento que se detiene apenas cruza el umbral requiere otro diseño. Para un censo finito informá el resultado del corte completo, sin extrapolarlo a ediciones futuras.

## Cuándo abstenerse

Con dependencia por proveedor, la cuenta por registro sobreestima precisión. Separá conglomerados o estimá incertidumbre bajo el diseño real. Una garantía de tasa y un veto por una sola pérdida son contratos distintos. Aunque la tasa pase, una pérdida prohibida frena el cambio. Si el estrato está vacío, pedí positivos independientes o mantenelo fuera del despliegue.

Derivación local. [NIST, intervalos para proporciones](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).


## Contrastes y comprobaciones

- [¿Qué omisiones permite ver el ensayo?](soporte.md)
- [Ganancias netas que esconden regresiones](../pareado.md)

[Mapa](../../../../../MAPA.md)
