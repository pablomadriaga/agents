# Parte de la animación queda fuera de pantalla

[Ejemplos](../INDICE.md) · [Momentos del recorrido](../../momentos-del-recorrido.md) · [Pertinencia](../../pertinencia.md) · [Elección del encuadre](../../../../arte/escena/cine/espacio/encuadre.md)

El encuadre de una animación cambia durante la acción y según la ventana disponible. Una página puede ajustar sus textos al ancho y perder el movimiento que explica el resultado.

**Responsive inteligente.** Preguntá cuánto espacio útil queda después de ubicar texto y controles. Recalculá la composición si cambia el tamaño real del contenido. Elegí entre recomponer, acercar, cambiar de plano o reubicar los controles. Reducir toda la imagen puede dejar el gesto ilegible. La visibilidad de la pestaña por sí sola no informa si el gesto llega a verse.

[Revisá primero toda la web y los componentes en su contexto](adaptacion.md). La prueba de trayectorias de este ejemplo solo acredita lo que queda visible dentro del encuadre.

## Seguí el recorrido entero

Definí qué necesita ver la persona en la preparación, durante el trayecto, en el encuentro y al regresar. Identificá la zona que ocupan realmente las partes importantes en cada instante. Incluí su tamaño, sus extremos al rotar, estelas indispensables, sombras que marcan el contacto y la reacción del entorno. Una coordenada central dentro de la pantalla puede dejar medio gesto afuera.

Compará esa zona con la intersección visible de la ventana, la escena y los contenedores que recortan. Descontá barras, encabezados, controles, teclado y capas que la tapan. Ante un recorte intencional, nombrá qué anticipa o revela, qué debe seguir visible y cuándo reaparece. Si no aporta al relato o se pierde la consecuencia, corregilo.

**Ejemplo.** Dos personas llegan a un punto de encuentro por caminos distintos. En una pantalla baja se ve el cartel del lugar pero ambos accesos quedan debajo del pliegue. Reubicá los accesos y el lugar dentro del espacio disponible, o dedicá otro encuadre al recorrido. En una pantalla angosta calculá de nuevo los dos caminos y alineá sus controles con el dibujo. Conservá el tamaño de lectura y las zonas táctiles.

## Verificá el cambio de tamaño durante el gesto

Grabá la ventana completa en escritorio, formato panorámico bajo, móvil vertical y apaisado. Probá a ambos lados de los cambios de composición. Detené a mitad del avance, cambiá alto, orientación o zoom y volvé. Comprobá que la trayectoria y el área interactiva conserven el mismo destino, sin saltar de sección ni perder la elección. Repetí con desplazamiento parcial y movimiento reducido. Un ancho sin desborde horizontal no demuestra que la coreografía entre en pantalla.

## Suspendé el trabajo que nadie puede ver

Diferenciá pestaña activa, escena visible y parte activa de la escena. Una pestaña abierta puede contener un movimiento fuera de la vista. Una mínima franja visible de un contenedor grande tampoco demuestra que su animación se vea. Al ocultarse, frená los bucles, actualizaciones físicas, emisiones, vídeos y repintados prescindibles de esa parte. Considerá también paneles que la cubren por completo. Evitá consultar medidas continuamente para decidir si hay que seguir dibujando.

Si una tarea necesita continuar, explicá qué se rompería al suspenderla, separá su estado de lo que se dibuja y mantené solo el cálculo imprescindible. Un reloj real puede reconstruirse desde la hora de regreso. Una coreografía puede conservar su fase y su objetivo. Al volver, respetá la pausa de la persona y su preferencia de movimiento, sin reproducir de golpe trabajo atrasado ni duplicar el ciclo.

**Prueba.** Compará la secuencia visible, parcialmente visible, fuera de vista, tapada, en pestaña oculta y de regreso. Registrá cuadros, escrituras de escena o actividad del renderizador en intervalos equivalentes. En reposo fuera de la vista, exigí cero actualizaciones visuales recurrentes evitables. El contador de la prueba tiene que distinguirse del trabajo medido. Repetí la ocultación y la vuelta.

**Cuándo cambiar de idea.** Si un momento importante se pierde o el trabajo invisible continúa sin necesidad, dejá abierta la revisión. Si la persona necesita seguir un hecho que ocurre en tiempo real, actualizá el dato al volver y conservá una indicación legible de lo que pasó.

[Mapa](../../../../../MAPA.md) · dis.motion.ejemplo.encuadre
