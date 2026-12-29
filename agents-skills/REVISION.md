# Verificación de las nueve bibliotecas

Los resultados se presentan por distribución. Podés consultar los [árboles y casos de prueba](README.md) y las [fuentes y atribuciones](FUENTES.md).

## Producto UX · 0.1.0

El [manifiesto](producto-ux/manifiesto.json) identifica 51 archivos por su huella SHA-256. El [árbol](arboles/producto-ux.md) incluye también el manifiesto. El control de distribución revisa los destinos de las diez etapas, sus ejemplos y las diez metodologías. Con `--search` comprueba que la consulta del [caso de la beca](https://pablomadriaga.github.io/agents/es/producto-ux.html) devuelve la guía 06 y su ejemplo.

Para evaluar la respuesta, compará dos variantes. En ambas se recibió la solicitud y el comité decide el jueves. Sólo en la segunda se conoce el horario de publicación y la ruta para ver el resultado. Revisá las promesas del mensaje. Para saber qué entendió una persona, pedile que explique qué pasó y qué haría después sin adelantar la respuesta. El caso es ficticio.

## Terri-mation · 0.1.0

La [entrada](terri-mation/SKILL.md) enlaza directamente a 15 procedimientos. El manifiesto permite verificar los 16 archivos de instrucciones. Cada uno tiene como máximo 80 líneas.

En el [caso guiado](https://pablomadriaga.github.io/agents/es/terri-mation.html), comprobá si el agente identifica la revisión de la norma y explica cómo averiguar si perjudicaría a los hogares rurales. Nombrar un concepto no demuestra que su efecto se haya producido. Revisá especialmente las condiciones que el agente atribuye al caso y las fechas de las fuentes que consulta.

## apren-do · 0.1.0

El [paquete](apren-do/SKILL.md) incluye ocho guías, un mapa bilingüe, instrucciones, interfaz y manifiesto. La comprobación local recorre 34 enlaces internos y coteja los archivos con sus huellas SHA-256.

En ocho ejecuciones aisladas de Codex con pedidos ficticios se observó la lectura automática de la entrada en dos consultas de aprendizaje y en ninguno de dos controles ajenos. Para el formulario, las dos respuestas con selección explícita y las dos sin la skill propusieron probar con y sin lugares disponibles. El agente no siempre explicó por qué esa comparación permite distinguir las causas. Estos casos no establecen una mejora del aprendizaje en personas.

## Modern Dev Guidance · 1.0.1

Se cotejó la huella SHA-256 del [ZIP 1.0.1](modern-dev-guidance/README.md) con la [publicación de GitHub](https://github.com/pablomadriaga/modern-dev-guidance/releases/tag/skill-v1.0.1). El [árbol](arboles/modern-dev-guidance.md) enumera los 11 archivos del paquete. El [catálogo en línea](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/TREE.md) se actualiza por separado.

Para revisar el [caso de WorkManager](https://pablomadriaga.github.io/agents/es/modern-dev-guidance.html), seguí la [guía](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/android-jetpack/background-work/workmanager-min-sdk/guide.md) hasta las [notas de Android](https://developer.android.com/jetpack/androidx/releases/work#2.12.0) y el [registro de verificación](https://github.com/pablomadriaga/modern-dev-guidance/blob/main/catalog/android-jetpack/background-work/workmanager-min-sdk/workmanager-min-sdk-verification.md). Comprobá si el agente identifica el mínimo exigido y explica qué combinaciones aceptó o rechazó la herramienta de fusión de manifiestos en Windows. Queda pendiente la prueba en dispositivo.

## Dirarte · 3.9.4

La [edición actual](dirarte/SKILL.md) contiene 429 archivos. El [mapa](dirarte/references/biblioteca/arte/direccion/metodo/recorridos-de-diseno/mapa-de-las-etapas.md) distribuye los momentos de navegación entre ocho etapas y ocho opcionales, con cinco caminos por etapa.

En el [ejemplo del archivo sonoro](https://pablomadriaga.github.io/agents/es/dirarte.html), identificá al menos dos movimientos relacionados por escena. Comprobá qué aporta la composición al explorar y al ir directo a una grabación. Verificá que se conserve la selección al volver con teclado y con movimiento reducido.

Para comprobar el avance, seguí el [ejemplo de plan y registro](dirarte/references/biblioteca/motion/escenas/ejemplos/escena/contraste.md). En una copia del proyecto, retirale a una etapa su registro y volvé a intentar abrir la siguiente. El [verificador local](dirarte/scripts/verificar_avance.py) debe indicar cuál falta. Restaurá el registro y repetí la prueba. Los archivos de trabajo quedan en el proyecto de quien usa la skill.

Esta comprobación cubre la evidencia declarada. Revisá las grabaciones y contrastá el recorrido con el plan antes de aprobar. Para atribuir un cambio de comprensión a las personas hace falta observarlas. Las mediciones de la edición 3.2.1 corresponden a una versión anterior de Dirarte.

## Antecedente de las cinco bibliotecas de la edición 3.2.1

Las cinco bibliotecas se publicaron para revisión. Cada una contiene sus propios recursos de navegación y cálculo. Esa edición contenía 1.437 archivos dentro de las skills, con 1.034 contenidos distintos por huella. Las dos Observatory comparten 392 de 396 archivos por ruta y bytes para que cada instalación funcione por separado.

### Qué se comprobó

- Los cinco paquetes se extrajeron en carpetas nuevas en Windows con Python 3.12.10. Pasaron 61 invocaciones de prueba, incluidas 26 entradas que debían rechazarse. Se comprobó la salida de texto de los instrumentos en 47 casos con dos configuraciones de codificación.
- Se verificaron 14.937 enlaces locales de las bibliotecas, incluidos 171 fragmentos. Los 1.357 documentos Markdown son alcanzables desde las entradas. El buscador léxico puede perder una referencia si la consulta usa vocabulario diferente. Conviene probar también los enlaces por decisión y el mapa.
- La conversión del ejemplo IFC requiere IfcOpenShell y RDFLib. Se verificaron la conversión y consultas locales. Falta comprobar el flujo completo en un servidor GraphDB limpio y repetir la instalación en otros sistemas operativos.
- En Observatory, descubrir.py 0.5.1 escribe la salida de consola en UTF-8. Para continuar un estudio sellado con la versión anterior, usá descubrir_050.py con Python en modo UTF-8 y verificá la huella del instrumento original.

### Qué pasó con agentes

En una edición previa, sobre siete pedidos repetidos dos veces por condición, se cumplieron todos los requisitos de la rúbrica en 4 de 14 respuestas sin estas bibliotecas, 7 con selección explícita y 9 con selección automática. Las medianas de entrada fueron aproximadamente 48.787, 70.331 y 69.383 tokens. Los tiempos medianos fueron 23,29, 28,01 y 29,05 segundos. Algunas respuestas omitieron declarar comprobaciones recientes pendientes.

En la última comparación, la distribución publicada seleccionó las entradas esperadas y recuperó procedimientos en seis de seis casos positivos. Cumplió la rúbrica completa en dos. Faltaron comprobaciones de reversión y de transferencia entre operación y cambio de instrumento. Los dos controles negativos se resolvieron sin activar estas cinco bibliotecas.

Son ensayos pequeños de Codex CLI con lector instrumentado, biblioteca aislada y sin navegación web. Las condiciones y los pedidos cambiaron entre ensayos. La mejora de acceso y la calidad de resolución se evalúan por separado. Las trazas privadas y las consignas reservadas permanecen en el laboratorio.

Para contribuir, consultá los [casos de revisión](README.md#cómo-probar-una-skill). Indicá qué versión probaste, qué abrió el agente, qué decisión tomó y qué evidencia permitiría corregirla.
