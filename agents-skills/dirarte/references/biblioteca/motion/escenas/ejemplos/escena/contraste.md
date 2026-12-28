# Revisión adversarial en cada paso

[Ejemplos](../INDICE.md) · [Escenografía](escenografia.md) · [Adaptación de la web completa](adaptacion.md)

Antes de tomar una decisión importante avisá qué supuesto vas a cuestionar y qué podría estar quedando afuera. Dentro de cada paso, después de producir su resultado y antes de usarlo para avanzar, cambiá de perspectiva. Buscá primero qué quedó fuera de la pregunta. Luego intentá refutar la decisión tomada. No hace falta interrumpir a la persona por cada comprobación interna.

1. Nombrá una afirmación que el resultado necesita sostener. Elegí el requisito de mayor riesgo de este paso.
2. Reconstruí la objeción más fuerte y una explicación alternativa aunque la propuesta te guste. Anticipá qué observación distinguiría ambas. Si las dos predicen lo mismo, cambiá el control.
3. Probá sobre el resultado real una situación desfavorable, con una variable por vez cuando sea posible. En las primeras etapas puede ser una contradicción en el encargo o una comparación de referentes. Cuando hay una web, usá el montaje real. Verificá también que la prueba falla al introducir el defecto que pretende descubrir. Retirá el defecto de ensayo.
4. Anotá brevemente qué se puso a prueba, el caso, lo observado, dónde se puede revisar y la decisión. Separá lo medido de lo que juzgaste al verlo. No inventes resultados, revisores independientes ni aprobaciones. Si la misma persona propuso y revisó, explicá esa limitación.
5. Si falla algo decisivo, corregí el origen y repetí el caso fallido y un vecino. Reabrí cualquier paso posterior afectado. Si falta evidencia decisiva, mantené pendiente esa parte. Una suma de aciertos en otras áreas no cancela el fallo.

## Pasaron todos los controles y la página se ve mal

**Prueba.** Se quiere afirmar que la web se adapta. En la captura caben los botones. El control alternativo mantiene todos los botones dentro y reduce solo el fondo de la ilustración. Si el control lo aprueba, agregá la comprobación de bordes, una vista intermedia y el recorrido desde el detalle. Guardá la diferencia antes y después de corregir.

**Cuándo cambiar de idea.** Un margen editorial deliberado puede preservar la lectura y una pausa puede dirigir la atención. Decidí por la intención, el efecto observado y la posibilidad de completar la tarea. Si las señales se contradicen, resolvé la contradicción o dejá abierta la decisión. Volvé a mirar la obra completa después de los controles parciales.

## Qué intentamos refutar

**Por decisión.** Avisá qué supuesto vas a discutir y qué podría faltar. Antes de mirar el resultado, formulá la mejor objeción, una alternativa que también lo explicaría y el dato que las distingue. Prepará un caso que deba fallar y otro que deba cumplir. Cambiá la menor cantidad de cosas posible. Si el mismo criterio aprueba ambos o rechaza ambos, revisá el criterio y repetí la prueba. Conservá el intento fallido.

**Por escena.** Ubicá dónde ocurre, qué cambia y cuándo. Incluí los dos movimientos como mínimo, cómo se relacionan y qué aporta la escenografía. Identificá el instante, tamaño, estado y entrada que más puedan desmentir la lectura. Repetí en la escena vecina si puede afectarla. Para cada intención pertinente, elegí la comprobación que podría hacerte cambiar de idea.

| Intención | Cómo desafiarla | Qué observar |
| --- | --- | --- |
| Atención | Desviá el acento hacia otra acción y después quitá el desvío. | Qué queda visible y qué se puede accionar mientras el acento cambia. Para afirmar hacia dónde miró alguien, hace falta observarlo. |
| Expectativa | Adelantá el desenlace o hacé que la guía anuncie un destino distinto. | Qué anticipa el encuadre quieto y si la trayectoria llega al destino anunciado. Si importa la predicción humana, pedila antes del desenlace. |
| Curiosidad | Retirá el indicio o volvé obligatoria la exploración en una copia. | Qué se descubre al elegir y qué puede resolver quien la omite. Un clic forzado carece de valor para inferir interés. |
| Comprensión | Cambiá un dato conservando el aspecto. Probá una explicación rival. | Si la interfaz explica la relación. Para atribuir comprensión a alguien, pedile resolver un caso nuevo sin sugerir la respuesta. |
| Pertinencia | Entrá a mitad, adelantá o demorá el gesto y probá en silencio. | Cuándo aporta, a qué tarea le quita espacio y en qué instante debe ceder. Mantené la intensidad si la evidencia la justifica. |

Revisá siempre la pertinencia. Las otras cuatro son posibilidades. Justificá cada ausencia según la intención. El silencio elegido también se contrasta. Sin participantes, limitá las conclusiones a propiedades observables de la interfaz y mantené como hipótesis el efecto humano. Si comprobar ese efecto es requisito de entrega, queda pendiente.

**Por etapa.** Hacé la prueba específica R01–R16 de la ficha activa además de las anteriores. Contrastá el inventario con el recorrido completo, los estados intermedios y las entradas alternativas. En 08 y 16 revisá todas las escenas y los fallos previos. Un defecto crítico en una sola impide cerrar. Conservá la muestra original cuando sea evidencia. Corregí en una copia, reabrí desde el origen y repetí las comprobaciones afectadas. Evitá compensar un fallo con un promedio.

## Cómo comprobar el avance

Usá [el verificador local](../../../../../../scripts/verificar_avance.py) desde la carpeta de Dirarte con Python 3.10 o posterior. Guardá los datos en la carpeta privada del proyecto. El agente escribe y revisa los registros. No se los delegues a la persona. Solo `verificar` con código 0 y `REGISTRO VÁLIDO` para la etapa actual permite considerar su cierre. Exigí además la revisión del resultado, las decisiones reservadas y las demás condiciones de la ficha. Con cualquier error, evidencia insuficiente o herramienta ausente, informá qué falta y mantené la etapa abierta, sin preguntar por la próxima.

1. Después de la elección y antes de probar, registrá la etapa actual en `REVISION/01/plan.json`. Usá nombres cortos con letras minúsculas sin acentos, dígitos, guion o guion bajo. Mantené proyecto y edición durante el mismo recorrido. Identificá cada decisión relevante y cada escena alcanzada. En 01–02 usá el encargo y la prueba de medios. En 08 y 16 incluí todas las escenas anteriores. Si se fusionan, conservá sus identificadores y comprobá ambas acciones.
2. Ejecutá `python -B scripts/verificar_avance.py iniciar REVISION 1`. Completá en `criterios.json`, por cada clave, `supuesto`, `objecion`, `criterio`, `esperado` y `al_fallar`. Fijá resultados observables distintos para la entrega y el defecto, por ejemplo `fuente` y `arbol`. Si falla por una razón diferente, investigá antes de avanzar. Para una magnitud continua, definí el umbral y cómo clasificar la medida antes de verla. Usá una categoría observable y conservá la medida original.
3. Ejecutá `python -B scripts/verificar_avance.py preparar REVISION 1`. Probá y completá `registro.json`. El generador deja campos vacíos deliberadamente. Los dos borradores mantienen la etapa abierta. Cambiá REVISION por la ruta real y 1 por la etapa en curso. Cada paso comprueba la cadena anterior y protege los registros existentes.
4. Para cada control, anotá la prueba con `defecto` deliberado y la `entrega` que debe satisfacer el mismo criterio. Conservá `marca`. Identificá un archivo de observación UTF-8 dentro de esa etapa, su SHA-256 en minúsculas, una cita literal única que contenga el valor, el valor como texto y qué observaste. Usá rutas relativas con barras. Diferenciá los dos soportes y localizá cada comprobación. Podés agrupar muchas observaciones en una traza por variante. Guardá la fuente original de las mediciones. Para obtener la huella de un archivo, usá `python -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" REVISION/01/entrega.txt`.
5. Desde la 03, donde el borrador pide `video`, `video_sha256` y `tramo_ms`, adjuntá la grabación WebM o MP4 de la vista completa y el intervalo en milisegundos, por ejemplo `[120, 860]`. Reproducí ese intervalo. Comprobá el relevo de control en 06, la vuelta en 07 y las variantes por escena en 08 y 16. Una captura aislada deja la prueba abierta. Incluí estados con movimiento reducido y pausas pertinentes.
6. Anotá en `pendientes` los fallos, decisiones, aprobaciones o insumos imprescindibles abiertos. Escribí `[]` solo después de despejarlos. Ejecutá `python -B scripts/verificar_avance.py verificar REVISION 1` y guardá el resultado con la muestra. Al retomar, repetí la verificación. Si cambia una evidencia, conservá el intento anterior, regenerá desde ese paso en una copia con el prefijo válido y repetí sus dependencias.

### Ejemplo de plan para una escena

```json
{
  "proyecto": "parque",
  "edicion": "ensayo-a",
  "etapa": 1,
  "camino": "B",
  "decisiones": {"guia": "Usar el sendero para anunciar el punto de encuentro."},
  "escenas": {
    "llegar": {
      "accion": "Encontrar la fuente al seguir el sendero o consultar el plano.",
      "movimientos": ["avance por el sendero", "apertura de ondas al llegar"],
      "entradas": ["directa", "explorar"],
      "omitir": {"curiosidad": "En esta prueba solo se juzga la orientación al llegar."}
    }
  }
}
```

En `escena/llegar/expectativa`, el supuesto es que el sendero anticipa la fuente. La objeción es que la curva puede apuntar al árbol. El criterio es el primer destino que toca el eje del sendero. Si el ensayo alterado registra `Destino del sendero = arbol` y el trazado elegido `Destino del sendero = fuente`, el dato esperado `fuente` permite distinguirlos. Con ambos destinos iguales hay que revisar la prueba. Ese contraste aún deja abierta la pregunta sobre lo que anticiparía una persona.

**Límite de la comprobación.** El programa controla la cobertura del plan declarado, la correspondencia entre registros, el contenido citado, las huellas y la diferencia de resultados. Inspecciona el contenedor y el intervalo declarado, sin decodificar el video. Mirá la grabación y cotejá las fuentes. Podrían faltar escenas en el plan, ser incorrecta una observación o estar equivocado un criterio. El registro por sí solo no acredita la calidad artística, la verdad de las mediciones ni la experiencia humana.

[Mapa](../../../../../MAPA.md) · dis.motion.ejemplo.contraste
