# Descubrimiento ejecutable

Este instrumento busca diferencias de medias del resultado entre un segmento y su referencia. Sirve para preguntas asociativas con resultado numérico o binario, predictores observables y bloques definidos antes del análisis. Los rezagos usan una fila única por entidad y período entero. Un hueco no se reemplaza por el evento anterior. El resultado no se usa como predictor. Las columnas declaradas deben representar datos disponibles en el momento pertinente.

## Exploración

En la carpeta de la skill empaquetada, prepará un plan JSON:

```json
{
  "id": "registro",
  "resultado": "demora_min",
  "bloques": ["estacion"],
  "segmentos": ["turno", "tipo"],
  "rezagos": {
    "grupo": ["estacion"],
    "tiempo": "periodo",
    "variables": ["carga"],
    "pasos": [1, 2, 3],
    "cuantiles": [0.50, 0.75]
  },
  "rivales": [{"nombre": "mezcla_de_turnos", "estratos": ["turno"]}],
  "efecto_minimo": 3
}
```

Omití `rezagos` en tablas sin series. Declarar una columna como rival e incluirla como segmento permite ver ambos resultados: el contraste de ese segmento no tendrá soporte dentro de niveles idénticos de esa columna. La confirmación de rezagos exige que todos los períodos de reserva empiecen después de la exploración. Los rezagos se calculan dentro de cada captura, por lo que sus primeras filas y los huecos pueden no ser comparables. `separar_por` acepta columnas para exigir además que las unidades de dos capturas sean disjuntas.

```shell
python -B references/knowledge-core/scripts/descubrir.py explorar --datos exploracion.csv --plan plan.json --salida exploracion.json
```

Leé `evaluaciones` para ver contrastes crudos, ajustados, soporte y exclusiones. `finalistas` conserva hasta tres predicados, su dirección y los registros trazables. `busqueda_agotada: false` indica que se alcanzó el presupuesto. Se alternan familias de segmentos y rezagos. Los segmentos usan hasta dos condiciones de igualdad. Los rezagos prueban umbrales de los cuantiles de exploración en valores disponibles. Dos grupos equivalentes o complementarios en exploración ocupan un único lugar de la lista.

## Custodia y confirmación

El explorador recibe la primera captura. El custodio guarda el archivo de exploración y el sello fuera de su alcance. Puede comprometer además el SHA-256 de la reserva preparada por otro proceso. Guardá el sello antes de consultar el resultado reservado y entregá al ejecutor de confirmación los archivos congelados. La separación depende del entorno de trabajo y del control del custodio sobre el sello y la reserva.

```shell
python -B references/knowledge-core/scripts/descubrir.py sellar --exploracion exploracion.json --salida sello.json
python -B references/knowledge-core/scripts/descubrir.py confirmar --exploracion exploracion.json --sello sello.json --reserva reserva.csv --salida confirmacion.json
```

Para fijar también una captura de reserva concreta, pasá `--reserva-sha256` al comando de sellado. El instrumento verifica el recibo, su propia revisión, IDs disjuntos y la separación temporal o de unidades declarada. Clasifica cada candidato como `confirmado`, `no_confirmado` o `sin_soporte`. Si la reserva induce otro umbral, grupo o método, iniciá una exploración nueva que use otra evidencia para confirmar.

## Qué contrasta

Cada variante usa solo estratos de soporte común, pondera los estratos por filas retenidas dentro de cada bloque y después da igual peso a los bloques. Las variantes rivales se declaran en el plan. Cuando intervienen varias, la dirección y el tamaño deben sostenerse en todas. La cobertura se calcula sobre filas con desenlace conocido y reporta qué parte sigue siendo comparable. Los campos vacíos y `NA` significan datos faltantes.

La confirmación exige un efecto medio de bloque en la dirección fijada que alcance el mínimo, además de una prueba de signos unilateral de que el efecto típico de los bloques excede ese mínimo. Los empates cuentan a favor de la hipótesis nula. Se usa el mayor valor p de los ajustes obligatorios y se aplica Bonferroni a la cantidad de finalistas congelados. Esta inferencia exige bloques independientes y que el plan fije una comparación científicamente pertinente. Una misma semana, equipo o cohorte repetida entre bloques puede invalidar esa independencia. El rango de generalización lo fijan el diseño y el soporte, aunque el contraste resulte confirmado.

| Campo | Valor inicial |
| --- | --- |
| `minimo_por_grupo` | 20 filas de segmento y de referencia en soporte común. |
| `minimo_por_estrato` | 2 filas por lado en cada combinación de bloque y control. |
| `minimo_bloques` | 8 bloques con comparación posible. La multiplicidad puede exigir más. |
| `minimo_cobertura` | 0,60 de las filas con resultado conocido. |
| `max_evaluaciones`, `finalistas` | 200 contrastes exploratorios y 3 hipótesis únicas. |
| `profundidad`, `alfa`, `sentido` | 2 condiciones, 0,05 y ambos sentidos en exploración. |

Volvé a [Descubrimiento y visualización](descubrimiento.md) para preguntas que requieren una metodología distinta, y a [Evolución](evolucion.md) para evaluar el instrumento frente a un control.

## Decisiones relacionadas

- [Descubrir sin gastar la confirmación](../biblioteca/ciencia-de-datos/inferencia/descubrimiento/reserva.md)

---

[Mapa](../MAPA.md) · doc.6f9b4fe8a1c281
