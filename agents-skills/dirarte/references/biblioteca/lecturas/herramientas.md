# Herramientas y entregas

[Inicio](../../../INDICE.md) · [Catálogo de 50 herramientas](../produccion/herramientas/CATALOGO.md)

## Elegir según el proyecto

En la etapa 02, traducí el encargo a trabajos concretos. Priorizá las herramientas especializadas que permitan controlar la decisión, inspeccionar el resultado y traerlo al siguiente entorno. Consultá solo las familias pertinentes del catálogo. Recomendá la combinación más corta que cubra el trabajo. Cuando haya una decisión material entre opciones, explicá qué salida distinta entrega cada una.

| El proyecto necesita | Punto de partida | Entrega a comprobar |
| --- | --- | --- |
| Marca, composición y variantes para revisar | Figma Design. Agregá Figma MCP si la conexión puede acceder al archivo y facilita el traspaso. | Archivo editable con los encuadres, estilos y controles pertinentes. |
| Una UI de uso recurrente | Mobbin para flujos y casos reales. Componentes del proyecto o Ant Design, AlignUI, Coss UI, HeroUI o daisyUI si resuelven un hueco específico. | Decisión de navegación y estados funcionales en una ruta de prueba. |
| Producto, comida o lugar como imagen protagonista | GPT Image, Nano Banana o Seedream para preparar el activo. Figma para recortarlo junto al texto real. | Foto o capas exportables y prueba de lectura en escritorio y móvil. |
| Una toma que cambia con el scroll | Seedance, Kling o, si la cuenta habilita el modelo, Google Flow con Veo o Gemini Omni. FFmpeg para preparar la entrega y GSAP si la página necesita una línea de tiempo coordinada. | Clip máster, póster, hitos y prueba de pausa y reversa en el navegador. |
| Personaje o gráfico que responde al estado | Rive para una máquina de estados. GSAP, Motion o Web Animations API para cambios de interfaz. Lottie para un loop autónomo. | Fuente editable o línea de tiempo, estados verificables y prueba de interrupción. |
| Un objeto que se gira o se configura | Blender y un activo propio, de Poly Haven o de Sketchfab. Cycles para el render y Three.js o React Three Fiber para el objeto en la web. | Fuente 3D, GLB o render, y escena que puedas inspeccionar en el navegador. |
| Una demostración audiovisual exportable | HyperFrames, Remotion o Diffusion Studio según el stack y el tipo de control. | Fuente revisable, clip máster y comprobación de fotogramas y audio cuando corresponda. |
| Acabado y recorrido real | Chrome y DevTools o Playwright para interacción. Lighthouse o PageSpeed Insights para una pregunta de rendimiento. | URL o ruta, capturas después de actuar y resultado medido. |

Comprobá el acceso al archivo o entorno que realmente se necesita. Si la persona opera una cuenta propia, confirmá que puede hacer ese trabajo y prepará el traspaso con insumo, instrucciones, límites de gasto ya acordados y formato de devolución. Usá el mecanismo de autenticación del servicio cuando corresponda. El registro guarda estados de acceso y responsables.

## Registro de herramientas y resultados

En la 02 guardá una fila por trabajo en el registro del proyecto o en la entrega de la etapa. Cuando se reanude un proyecto, retomá esas filas a partir de los acuerdos y los artefactos disponibles.

| Etapa de uso | Trabajo | Herramienta acordada y motivo | Quién opera y acceso | Insumo | Archivo o vista esperada | Prueba de aceptación |
| --- | --- | --- | --- | --- | --- | --- |
| 05 | Producir una toma fija de cámara con un cambio visible en el sujeto | Google Flow para producir variantes de video con el modelo disponible en la cuenta | Persona usuaria. Cuenta declarada, archivo pendiente | Fotograma inicial y brief del cambio | Clip máster y póster | Inspeccionar encuadre, estado inicial, transformación y reposo |

Usá el registro en cada etapa.

1. **Al abrir.** Nombrá las herramientas acordadas para el trabajo de esa etapa. Decí qué entra a cada entorno y qué salida esperás. En la 01 recuperá las herramientas que la persona ya mencionó y dejá la recomendación para la 02.
2. **Al ejecutar.** Hacé el trabajo en el entorno acordado si tenés acceso. Un conector puede operarlo desde este chat y dejar el resultado en la aplicación, el repo o el navegador. Cuando la persona opera su cuenta, entregale los insumos y las instrucciones listos, e indicá cuál es el archivo o enlace que tiene que devolver. Marcá un traspaso pendiente como tal. Si cambia la herramienta, actualizá el acuerdo antes de atribuirle un resultado.
3. **Al cerrar.** Por cada herramienta que intervino, mostrá quién la operó, qué produjo, dónde quedó y qué comprobaste. Enlazá el archivo editable, la URL, la exportación o el registro de prueba. Identificá los resultados parciales y las herramientas previstas para otro momento si afectan la continuidad. Si la etapa solo fija una decisión, mostrá esa decisión y su evidencia disponible.

Un mockup local puede orientar la producción. Si la entrega acordada es un clip generado en Flow con la cuenta de la persona, el clip inspeccionado es la evidencia para cerrar. Mientras falte ese insumo indispensable, la etapa queda abierta.

### Comprobación por tipo de resultado

- **Archivo de diseño.** Abrí el enlace y verificá que se pueda revisar la versión acordada. Recorré al menos el estado que motivó el cambio.
- **Imagen, toma o 3D.** Abrí el recurso devuelto. Revisá el hito de escena, el recorte y la adecuación de la exportación. Conservá la fuente editable o el máster cuando exista.
- **Web o prueba.** Ejecutá la ruta real y guardá el estado observado. Si la herramienta solo capturó una imagen, describí esa evidencia como captura.
- **Investigación.** Guardá la referencia, el fragmento observado y la decisión que permitió tomar.

[Revisar en navegador](../produccion/verificacion/navegador/GUIA.md) · [Revisar un render exportado](../produccion/verificacion/render/GUIA.md) · [Preparar video ligado al scroll](../motion/escenas/scroll/GUIA.md)
