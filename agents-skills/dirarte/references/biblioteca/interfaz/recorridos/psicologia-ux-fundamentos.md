# Psicología UX en decisiones de interfaz

[Mapa de la biblioteca](../../../MAPA.md) · [Recorridos](../../lecturas/ui-ux.md)

Elegí el principio según el punto del recorrido donde la persona se traba, duda o abandona. Definí qué mejora esperás observar y qué debe poder entender o controlar. Si comparás variantes, mantené la misma tarea y los mismos datos. Con un prototipo podés comprobar estados y recorridos. Para medir el efecto sobre las decisiones, observá a personas haciendo la tarea.

## Valores predeterminados inteligentes

**Cuándo.** Cuando una elección frecuente o una preferencia previa sirve como punto de partida y corregirla tiene un costo bajo.

**Aplicación.** Precargá un valor válido para ese contexto y mostralo como campo editable. Si falta una señal confiable, dejá la elección abierta u ofrecé sugerencias. Dejá que la persona elija de forma explícita los consentimientos y los extras pagos.

**Ejemplo.** En una reserva para clientes que vuelven, usá la sucursal de la última visita si sigue disponible. Mostrá la sucursal en el formulario y permití cambiarla antes de elegir un horario. Si la sede cerró, mostrá las sucursales disponibles para que la persona elija.

**Comprobación.** Probá una reserva con la sucursal habitual, otra que requiera cambiarla y otra con la sucursal anterior fuera de servicio. Medí tiempo, correcciones y reservas hechas para la sucursal equivocada. [Johnson y Goldstein sobre valores por defecto](https://www.science.org/doi/10.1126/science.1091721)

## Gradiente de meta y avance inicial

**Cuándo.** Cuando hay una meta clara y el recorrido tiene varios hitos, como el onboarding o una configuración inicial.

**Aplicación.** Contá los hitos ya completados que contribuyen a la meta. Nombrá qué se hizo, qué falta y cuál es el próximo paso. Si hay pasos condicionales o un resultado pendiente, mostrá la lista o el estado que podés verificar. [Estados y ritmo](../../motion/escenas/estados-fundamentos.md)

**Ejemplo.** Al abrir la configuración de un espacio que ya se creó, mostrá «1 de 3 pasos completos» junto a «Espacio creado». A continuación aparecen «Importar datos» y «Revisar los datos» como pendientes. Durante la importación, mostrala en curso y marcala como completa al confirmarse.

**Comprobación.** Probá el primer ingreso, la reanudación y una importación que falla. Verificá si la persona puede decir qué logró, qué falta y dónde seguir. Si comparás dos diseños, observá también cuántas personas completan la configuración. [Kivetz, Urminsky y Zheng sobre el gradiente de meta](https://doi.org/10.1509/jmkr.43.1.39) · [Nunes y Drèze sobre el avance inicial](https://doi.org/10.1086/500480)

## Reciprocidad y valor antes del registro

**Cuándo.** Cuando una persona necesita comprobar si el producto le sirve y es posible darle un resultado útil sin cuenta.

**Aplicación.** Mostrá un resultado que permita tomar una decisión o dar un paso concreto. Pedí el registro en el momento en que la cuenta aporta una función identificable, como guardar el historial o sincronizarlo. Mantené el resultado a la vista si la persona elige seguir sin cuenta.

**Ejemplo.** Un analizador de sitios recibe una URL pública y muestra dos hallazgos reales con las páginas afectadas y una corrección sugerida. Debajo ofrece «Guardar informe en mi cuenta» para recuperarlo más adelante.

**Comprobación.** Probá si alguien puede identificar y aplicar una corrección sin registrarse. Verificá que rechazar el registro permita seguir consultando el resultado. Si medís altas, registrá también cuántas personas llegaron a utilizar el informe. [Regan sobre reciprocidad y respuesta a una petición](https://eric.ed.gov/?id=EJ046625)

## Efecto IKEA y efecto de dotación

**Cuándo.** Cuando la tarea consiste en crear o adaptar algo y la persona puede reconocer sus aportes en el resultado. El efecto IKEA se asocia al trabajo de construirlo. El de dotación se relaciona con percibirlo como propio.

**Aplicación.** Permití hacer una primera creación antes de pedir una cuenta cuando el flujo lo permita. Mostrá el resultado de cada decisión y ofrecé una plantilla lista para usar a quien quiera empezar rápido. Si después se registra para guardar o publicar, incorporá el mismo borrador a la cuenta. [Compra y configuradores](compra-fundamentos.md) · [Recuperación de borradores](recuperacion/fundamentos.md)

**Ejemplo.** Un creador de tarjetas permite editar el nombre, elegir el color y ver el resultado en vivo como visitante. «Guardar mi tarjeta» abre el registro. Al terminar, vuelve al mismo diseño con los cambios aplicados. Si el registro se interrumpe, la tarjeta sigue editable en la sesión.

**Comprobación.** Probá crear desde cero, empezar con una plantilla y retomar después de una interrupción del registro. Verificá que se conserven los cambios y que la persona sepa cuándo el borrador quedó guardado en su cuenta. [Norton, Mochon y Ariely sobre el efecto IKEA](https://doi.org/10.1016/j.jcps.2011.08.002) · [Kahneman, Knetsch y Thaler sobre el efecto de dotación](https://doi.org/10.1086/261737)

## Aversión a la pérdida y consecuencias de la inacción

**Cuándo.** Cuando existe un riesgo comprobable o un vencimiento que afecta a algo que la persona ya usa, tiene o espera conservar.

**Aplicación.** Explicá qué cambia, a qué objeto afecta y cuándo ocurre, con datos del estado real. Mostrá las opciones que pueden evitar o mitigar la consecuencia y una salida de texto neutral. Si el plazo es desconocido, indicá el estado disponible. Usá un contador solo si representa un vencimiento real.

**Ejemplo.** «El enlace de “Informe de abril” vencerá el 30 de abril a las 18:00. Después, las personas invitadas perderán el acceso. El archivo seguirá en tu cuenta». Ofrecé «Extender acceso», «Descargar una copia» y «Cerrar» cuando esas opciones estén disponibles.

**Comprobación.** Pedí que la persona explique qué pierde, cuándo y qué puede hacer. Probá antes y después del vencimiento, y verificá que el aviso siga siendo correcto al recargar y tras una extensión. [Tversky y Kahneman sobre el encuadre de decisiones](https://pubmed.ncbi.nlm.nih.gov/7455683/) · [FTC sobre plazos engañosos](https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers)

## Contraste y anclaje de precios

**Cuándo.** Cuando se comparan planes, variantes o complementos y una referencia pertinente ayuda a interpretar el importe.

**Aplicación.** Mostrá primero una referencia verificable y comparable, como el plan actual o el precio habitual real. Llevá las opciones a la misma moneda y período. Mostrá junto a la equivalencia el cargo efectivo, su frecuencia, los cargos obligatorios conocidos y las condiciones relevantes. Si calculás ahorro, identificá la base de comparación. [Compra y comparación](compra-fundamentos.md)

**Ejemplo.** Para el mismo servicio, presentá «Mensual · USD 5 por mes · USD 60 si lo usás 12 meses» y «Anual · USD 48 en un solo pago · equivale a USD 4 por mes». El ahorro de USD 12 corresponde a 12 meses con el plan mensual. En el botón de confirmación del plan anual, mostrá «Pagar USD 48».

**Comprobación.** Pedí que la persona compare ambas opciones y diga cuánto pagaría hoy y cuánto en un año. Contrastá su respuesta con el importe de confirmación y revisá que cada costo y condición se lea en móvil. [Tversky y Kahneman sobre anclaje](https://pubmed.ncbi.nlm.nih.gov/17835457/)

---

[Mapa](../../../MAPA.md) · doc.1bdd17a24a29a5
