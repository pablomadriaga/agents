# Leer un detalle sin tapar la escena

[Ejemplos](../INDICE.md) · [Retomar sin perder trabajo](../../../../interfaz/experiencia/recorridos/continuidad/recuperar.md) · [Encuadre y visibilidad](encuadre.md)

**Regla de diseño.** No crees pop-ups en la web. La persona debe poder entender dónde aparece la información, qué relación tiene con lo que estaba mirando y cómo seguir. Mantené accesible el contexto o conducí a una vista propia con regreso reconocible.

Descartá ventanas emergentes, modales, avisos flotantes, fondos que oscurecen o desenfocan la página, fichas superpuestas, cajones que cubren contenido y sus equivalentes a pantalla completa. También ante un clic, en móvil, en mensajes de error, al confirmar y en acciones secundarias. Revisá lo que ve la persona independientemente del nombre del componente. No abras una ventana nueva con código para resolver el mismo problema.

## Elegí dónde continúa el recorrido

- Para una explicación breve, reservá lugar junto al dato o desplegala en el flujo. El resto se reacomoda. El texto se puede recorrer con teclado y leer ampliado.
- Para comparar, repartí el espacio entre la escena y el detalle. Si no caben, apilalos conservando el vínculo entre selección y resultado.
- Para una exploración extensa, una ficha o un pago, usá una sección o una vista con dirección y vuelta. Preservá filtros, posición, foco, elección y progreso. El botón Atrás debe tener un efecto previsible.
- Para guardar, mostrar un error o pedir confirmación, integrá el estado junto a la acción. Mantené una forma de deshacer cuando corresponda. Probá la lectura del estado sin depender del color ni robar el foco.

**Ejemplo.** Al explorar un astro con un filtro, «La misión» conduce a una sección de la misma página. La imagen, el color seleccionado y la acción para volver forman parte del recorrido. La pantalla angosta conserva el contenido sin convertir la sección en una tarjeta flotante. Al volver, el filtro sigue seleccionado y el gesto continúa desde el estado conservado.

**Prueba.** Desde la web completa, activá cada control en escritorio y móvil, incluidos ayuda, navegación, detalles, compra, confirmaciones y errores. Verificá a mitad del recorrido y al volver si se tapa contenido, se bloquea la página, se encierra el foco o se exige descartar una capa. Comprobá también con teclado y zoom. Una búsqueda en el código solo orienta la revisión.

**Cuándo cambiar de idea.** Si el texto desplaza la referencia necesaria, rediseñá la distribución o dale una vista propia. Si la nueva interacción exige cerrar algo que tapa la escena, falla el recorrido aunque la capa sea transparente o entre desde un borde.

[Mapa](../../../../../MAPA.md) · dis.motion.ejemplo.continuidad
