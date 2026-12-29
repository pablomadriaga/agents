# Registro de avance por etapa

[Controles](INDICE.md) · [Verificador](../../scripts/verificar_avance.py) · [Mapa de etapas](../../scripts/etapas.json)

Usá Python 3.10 o posterior desde la carpeta de la skill. Los comandos escriben su resultado en consola. Guardá el registro de trabajo en el expediente privado del proyecto, fuera de la skill. No almacenes identidades, grabaciones ni información sensible en el paquete.

## Fijar el alcance antes de observar

Escribí por adelantado la tarea, la revisión evaluada, la consecuencia inadmisible y la decisión que se quiere tomar. Elegí el identificador de caso, el alcance y el plan antes de ver resultados. Mantené una copia del plan inicial. La verificación coteja lo declarado con los argumentos del comando. No reduzcas la lista tras un fallo.

```text
python -B scripts/verificar_avance.py iniciar --caso turno-abril --alcance diseno --etapas 05,06
python -B scripts/verificar_avance.py huella expediente/notas.txt
python -B scripts/verificar_avance.py verificar expediente/avance.json --caso turno-abril --alcance diseno --etapas 05,06 --hasta 05
python -B scripts/verificar_avance.py verificar expediente/avance.json --caso turno-abril --alcance diseno --etapas 05,06
```

Sustituí las rutas de ejemplo por las del proyecto. El primer comando imprime una plantilla JSON. Guardala como texto UTF-8. Sin `--etapas` se exigen las diez. Una lista explícita usa códigos de dos dígitos en orden ascendente y sin espacios. `--hasta` comprueba el tramo acumulado del plan completo e informa si el resultado es parcial. Un cierre parcial no comprende las etapas restantes.

| Alcance | Qué se comprueba en la etapa principal |
|---|---|
| `diseno` | Coherencia del registro de diseño, incluida una hipótesis o simulación rotulada. No acredita uso. |
| `uso` | 05, ejecución técnica u observación de la operación y su vuelta. |
| `comprension` | 08, observación con personas ante dos casos contrastables. |
| `agrado` | 09, devoluciones voluntarias en contexto. Una sola opinión no prueba preferencia general. |
| `mejora` | 08, observación de personas y comparación de aciertos sin ayuda. |
| `impacto` | 10, seguimiento posterior. Verificá manualmente el intervalo y los costos desplazados. |

Si hay varias afirmaciones, revisá cada una con el alcance que le corresponde. El valor de `diseno` no certifica ninguno de los demás.

## Completar sin inventar evidencia

- **Por etapa.** Conservá `id` y `prueba`. Registrá `supuesto`, qué queda `fuera`, explicación `rival`, `hallazgo`, `decision` y `limite`. Documentá en las notas el aviso, la [búsqueda internacional y las aclaraciones](inicio.md), el origen de los datos y la condición de retirada. Cotejá las notas con las consultas y los turnos reales. Si omitiste una búsqueda obligatoria o queda sin resolver un dato decisivo, indicá el motivo en `faltantes`. El programa detecta los faltantes declarados. La revisión de las consultas y la conversación es manual.
- **Por caso.** En `base` y `contraste` fijá un desenlace verificable en `esperado` antes de ejecutar. Usá un resultado distinto en el caso que debe descubrir el defecto. El resultado esperado de un control negativo puede ser detectar el fallo. No corrijas la predicción después de ver el resultado. Si el hallazgo fue inesperado, preservalo, revisá la hipótesis y repetí en un registro nuevo.
- **Evidencia.** Guardá un acta local UTF-8 con una línea de resultado por caso y contexto suficiente alrededor. Usá `archivo` relativo al registro, `linea` desde 1 y `sha256` del archivo completo obtenido con `huella`. Adjuntá en el acta la localización del original. Se aceptan .txt, .md, .csv, .tsv, .json y .jsonl de hasta 2 MB. `observado` debe reproducir la línea completa y concordar con el desenlace previsto. Es una etiqueta factual del ensayo, nunca una frase que se exige que pronuncie la persona. Conservá sus propias palabras por separado sólo si hay permiso.
- **Origen.** Usá `documento`, `inspeccion`, `simulacion`, `ejecucion`, `observacion`, `devolucion` o `seguimiento`. Los tres últimos requieren personas reales, consentimiento y rastro adecuado. No reclasifiques un ejemplo para que pase.
- **Resultado.** Usá `pendiente` o `revisar` hasta resolver controles y dependencias. Reservá `sostenido` para la decisión efectivamente respaldada. Mantené `criticos` y `faltantes` como listas de incidencias abiertas. Conservá en el historial las fallas anteriores y sus correcciones.

## Vincular el registro con la fuente

Usá un acta distinta por origen y caso. Antes de calcular su huella, iniciá el acta con dos líneas exactas. No edites el original para adaptarlo. Referencialo desde el acta. En una observación humana documentá el método, el permiso y los límites de la muestra sin recopilar identidades. El rótulo se declara en la fuente y se contrasta con el registro. La comprobación no autentica su veracidad.

Ejemplo ficticio de un acta para una inspección de lenguaje. En el JSON de esta etapa las líneas de resultado son 3 y 4, con tipo `inspeccion`. El identificador debe coincidir con `--caso`.

```text
origen=inspeccion
caso=turno-abril
Recepción · se informa que falta una decisión
Autorización · se indica que puede retirar
Contexto ficticio. Dos textos contrastados con la tabla de estados de la misma versión.
```

### Interpretar el ejemplo

Para 06, dos líneas posibles de un acta ficticia serían «Recepción · se informa que falta una decisión» y «Autorización · se indica que puede retirar». Comprobá que cada frase está respaldada por la fuente del estado. Si se observa «Recepción · se permite retirar», registrá el desacuerdo. Si ambas frases coinciden, el control no diferencia el compromiso. Ninguno de esos casos permite afirmar que alguien haya entendido el texto.

### Anexo exclusivo para mejora de aciertos sin ayuda

`comparacion` debe apuntar mediante `archivo` y `sha256` a otro JSON del expediente con esta forma. Los números son inventados para ilustrar el formato.

```json
{
  "caso": "turno-abril",
  "tarea": "Identificar si el turno sigue vigente",
  "metodo": "Casos equivalentes con orden contrabalanceado",
  "referencia": {"intentos": 10, "correctos_sin_ayuda": 5, "asistidos": 2, "abandonos": 1, "errores": 2, "criticos": 0},
  "alternativa": {"intentos": 10, "correctos_sin_ayuda": 7, "asistidos": 1, "abandonos": 1, "errores": 1, "criticos": 0}
}
```

Las cuatro categorías de desenlace son excluyentes y cubren todos los intentos. `criticos` cuenta aparte los intentos con un fallo de alto costo. Una proporción mayor con un crítico en la alternativa queda bloqueada. Compará también contra el umbral acordado, condiciones iniciales, personas únicas, grupos perjudicados, incertidumbre y reintentos. Para otro desenlace, como disfrute o tiempo de recuperación, documentá la comparación pertinente y su revisión manual sin convertirlo artificialmente a aciertos.

## Qué garantiza la salida

Sólo `verificar` con código 0 indica un registro compatible con el tramo y el alcance solicitados. Una salida distinta de cero exige revisar y repetir. Una huella revela cambios respecto de una referencia guardada, pero cualquiera que controle el registro podría sustituir las dos cosas. El programa no puede autenticar personas, fechas, consentimiento, pertinencia, representatividad o causalidad. No aprueba una publicación ni reemplaza la revisión del material.
