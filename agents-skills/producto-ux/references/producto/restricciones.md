# Herencia de las restricciones

**¿Qué le estamos exigiendo a la persona por cómo lo diseñamos nosotros?**

Partí de una exigencia concreta. Buscá quién la introdujo, qué quería cuidar y si sigue vigente para esta persona y esta tarea. Separá lo que pidió la persona, lo que eligió el equipo y lo que estás suponiendo vos.

## De la consecuencia a la necesidad

En la ida, partí de [lo que pidió la persona](descubrir.md), identificá el límite y [qué posibilidad abre](creacion/inventar.md). Proponé un producto, servicio o rutina y señalá el efecto que esperás observar.

En la vuelta empezá por [quién recibe ese efecto](../experiencia/decisiones/prueba/observar.md). ¿Qué parte del producto lo provoca? ¿Qué oportunidad intentaba aprovechar? ¿Qué límite la hizo valiosa? Si retirás el producto, ¿qué necesidad sigue respaldada por las palabras o la experiencia de la persona?

Por ejemplo, si el único botón exige acertar en un instante, mirá hacia atrás. Ese apuro viene del barrido automático que elegimos para ofrecer varias opciones. La persona sólo dijo que puede pulsar un botón. No pidió elegir contra reloj. Conservá el acceso con un pulsador y volvé a examinar el ritmo.

Una cadena escrita al revés no alcanza. Contrastá el eslabón dudoso con una explicación rival. Corregí sólo lo que no se sostiene. Si el efecto todavía es hipotético, dejá claro qué [comprobación](metodologias/prototipado-de-comportamientos.md) permitiría distinguir las explicaciones.

## Generaciones

La **restricción raíz** es el primer límite que podés documentar en el caso. La **hija** nace de cómo respondemos a la raíz. La **nieta** deriva de la hija y la **bisnieta** de la nieta. Para justificar cada paso, explicá qué decisión hizo necesaria la exigencia siguiente. Si el vínculo es incierto, señalalo. No inventes generaciones para completar la cadena.

### Un botón para conversar

En este ejemplo hipotético, la persona sólo dispone de un pulsador para elegir. Queda por averiguar cuántas veces puede pulsarlo, con qué precisión y cuánto se cansa.

| Generación | De dónde viene la exigencia | Qué tiene que hacer la persona |
|---|---|---|
| Raíz | Sólo puede accionar un botón. | Expresar su elección con ese único control. |
| Hija | Decidimos que el botón elija la opción que se está leyendo. | Escuchar las opciones y esperar la suya. |
| Nieta | Hacemos que las opciones avancen solas a un ritmo fijo. | Pulsar antes de que cambie la opción. |
| Bisnieta | Para corregir una selección tardía, agregamos «Deshacer» al mismo menú cronometrado. | Pulsar a tiempo para deshacer una pulsación a destiempo. |

**Prueba.** Conservá un solo botón. Compará qué pasa si la persona puede corregir la elección a su ritmo. Observá si logra recuperar lo que quería hacer, cuánto esfuerzo le cuesta y si puede salir cuando quiera.

**Dónde parar.** Si lo único que sabemos es que dispone de un botón, sólo tenemos la raíz. El menú, el ritmo y la forma de corregir son decisiones posibles del diseño. Ninguna viene impuesta por la cantidad de botones.

## Gezerah li-gezerah

En la tradición rabínica, *Gezerah li-gezerah* plantea si corresponde dictar una medida preventiva para proteger otra. Podemos imaginarlo como **un cerco sobre otro cerco**. En [Beitzá 3a](https://www.sefaria.org/Beitzah.3a?lang=bi) también aparece otra explicación posible. Las dos medidas podrían haber nacido juntas como parte de una misma disposición. La imagen del cerco se encuentra en [Pirkei Avot 1:1](https://www.chabad.org/library/article_cdo/aid/4035487/jewish/Avot-11-Barrier-and-Gateway.htm).

Aplicalo al diseño. **¿Esta regla cuida a la persona o solamente protege otra regla?** Verificá qué riesgo cubre cada medida y qué se perdería al cambiarla. Dos confirmaciones parecidas pueden proteger decisiones distintas. La herencia y los tipos que siguen son una adaptación para analizar productos.

## Cómo nacen

La generación ubica una restricción en la cadena. El tipo explica cómo surgió. Una bisnieta puede aparecer por arrastre o de rebote. Usá los nombres que ayuden a entender el caso.

- **Por arrastre.** Una exigencia pasa de una decisión a otra sin que nadie vuelva a decidir si hace falta. El trámite pedía dos copias en papel y ahora el portal exige subir dos veces el mismo archivo. Comprobá si todavía hay dos destinos y quién necesita hacer la copia.
- **De rebote.** Dos límites juntos crean uno nuevo. La atención termina al mediodía y el único transporte accesible llega a las 13. Para ir, la persona necesita conseguir otro traslado. Probá qué pasa si cambia cada horario por separado.

### Quince tipos más

| Tipo | Ejemplo |
|---|---|
| 1. Por interpretación | «Cuestioná tu respuesta» se convierte en «tenés que equivocarte». |
| 2. Por suposición | Vivir en Recoleta implica vender exclusivamente en Recoleta. |
| 3. Por generalización | Una persona necesita asistencia, entonces todos deben tener acompañante. |
| 4. Por sobreprotección | Agregamos una confirmación para proteger otra confirmación. |
| 5. Por el medio elegido | Para vender objetos impresos hay que comprar una impresora. |
| 6. Por omisión | Un menú obliga a elegir porque olvidamos ofrecer «ninguna». |
| 7. Por defecto | Una configuración inicial determina cuánto tiempo tiene alguien para responder. |
| 8. Por representación | Un resumen de datos impide descubrir una anomalía intermedia. |
| 9. Por secuencia | Hay que registrarse antes de saber si hay turnos disponibles. |
| 10. Por acoplamiento | Silenciar sugerencias también silencia confirmaciones importantes. |
| 11. Por dependencia circular | Para pedir ayuda para iniciar sesión hay que iniciar sesión. |
| 12. Por acumulación | Treinta acciones sencillas terminan siendo agotadoras. |
| 13. Por traslado | Simplificamos el dispositivo trasladando el trabajo a un familiar. |
| 14. Por irreversibilidad | Un adhesivo permanente condiciona todos los usos futuros del vidrio. |
| 15. Por indicador de éxito | Premiar conversaciones largas convierte una despedida breve y feliz en un fracaso. |

## Qué hacer con lo que descubriste

Al revisar tu respuesta, localizá las palabras exactas de cada decisión que te atribuís. Una posibilidad, una elección y una exigencia son cosas distintas. Si no encontrás el pasaje, explicá el riesgo como hipótesis o retiralo. No cambies una conclusión que sigue bien fundada sólo porque te pidieron cuestionarla.

Reconstruí sólo la cadena que cambia la decisión. Revisá también las obligaciones que vos pudiste haber agregado al interpretar el pedido. Si no conocés su origen, [poné a prueba la suposición](metodologias/assumption-mapping.md).

**Las restricciones habilitan oportunidades.** En la segunda respuesta, dejá a la vista la cadena comprobable y quién introdujo cada exigencia. Para cada eslabón, intentá cumplir lo anterior sin exigir lo siguiente. Si se puede, encontraste una elección o una hipótesis. Identificala así. No inventes restricciones para completar la familia. Dejá que la persona intervenga antes de abrir la búsqueda creativa.

En la tercera respuesta, al llegar a la bisnieta, preguntate qué familia de posibilidades abre. Si la cadena terminó antes, trabajá desde el último límite fundado. Volvé también a la raíz. ¿Qué capacidad ganaría la persona conservando ese límite? ¿Y si invertís una decisión heredada? [Hacé el recorrido creativo y volvé a elegir](creacion/inventar.md#de-la-restricción-a-la-familia-de-oportunidades).

Compará una alternativa que conserve el propósito original. Comprobá quién recupera libertad, si el trabajo pasó a otra persona y qué protección podría perderse. Explicá en palabras cotidianas qué conviene conservar, cambiar o investigar y por qué.

[Necesidades y consecuencias](descubrir.md) · [Probar con personas](../experiencia/decisiones/prueba/observar.md) · [Índice](../INDICE.md)
