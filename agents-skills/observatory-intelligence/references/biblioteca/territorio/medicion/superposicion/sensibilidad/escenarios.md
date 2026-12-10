# ¿Cambia la conclusión según quién recibe el borde?

Separá dos preguntas. Para contacto físico una unidad puede tocar varias zonas. Para contar una población una sola vez necesitás asignación exclusiva, reparto justificado o una categoría explícita pendiente. Documentá productor, fecha, edición de límites, sistema de coordenadas, precisión, predicado y tratamiento de huecos. Si hay incertidumbre posicional, identificá primero el conjunto de destinos plausibles. Una tolerancia arbitraria puede crear o borrar contactos.

## Contraste que hay que entregar

Fijá las mismas identidades observadas y el peso de cada una. Enumerá reglas defendibles completas, por ejemplo interior estricto, jurisdicción según padrón o una asignación alternativa compatible con la precisión. Si falta autoridad mantené los escenarios etiquetados como hipótesis. Una misma regla debe resolver coherentemente todo un borde compartido. Para cada regla mostrá totales por zona, casos pendientes, variación respecto de la base y si cambia la decisión. Calculá los números cuando haya datos. Con información parcial da una expresión o cotas y nombrá el dato que las estrecharía.

Ejemplo inventado con 15 unidades observadas. Hay 7 interiores en el oeste, 4 en el este, 3 sobre la división y 1 sin ubicar. El criterio estricto deja 4 pendientes. Asignar las 3 al oeste da 10 y 4 con una pendiente. Al este da 7 y 7 con una pendiente. El oeste cruza el umbral de 9 únicamente en un escenario. Sumar ambos máximos daría 17. Los máximos proceden de escenarios incompatibles. No mezcles posibles ausentes de adquisición con esa unidad observada sin ubicar.

## Reproducir con Python estándar

Guardá este JSON y ejecutá desde la raíz del paquete python -B scripts/escenarios.py entrada.json.

~~~json
{"unidades":{"o":{"peso":7,"posibles":["O"]},"e":{"peso":4,"posibles":["E"]},"b":{"peso":3,"posibles":["O","E"]},"x":{"peso":1,"posibles":[]}},"reglas":{"estricta":{"o":"O","e":"E","b":null,"x":null},"oeste":{"o":"O","e":"E","b":"O","x":null},"este":{"o":"O","e":"E","b":"E","x":null}}}
~~~

Cada ID debe representar una unidad o un grupo indivisible bajo todas las reglas ensayadas. Usá peso uno para contar objetos. Null explicita la falta de asignación. El cálculo comprueba claves, soporte declarado y conservación de masa entera. La geometría, compatibilidad entre decisiones, autoridad, cobertura original y exhaustividad de escenarios requieren verificación aparte. Para tasas recalculá ambos términos con la misma regla y marcá los denominadores nulos.


## Contrastes y comprobaciones

- [Qué parte del intervalo proviene del mapa](incertidumbre.md)
- [Reconstruir una campaña incompleta](../../../../observacion/adquisicion/cobertura/inventario.md)

[Mapa](../../../../../MAPA.md)
