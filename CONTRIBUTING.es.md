# Cómo colaborar en Agents

[English](CONTRIBUTING.md) · [Primeras tareas](https://github.com/pablomadriaga/agents/contribute) · [Ejemplos](https://pablomadriaga.github.io/agents/es/)

Podés participar en español o inglés. Si una búsqueda falla en otro idioma, conservá la frase original y explicá qué esperabas. Para cambios o problemas del paquete **Modern Dev Guidance**, usá su [repositorio original](https://github.com/pablomadriaga/modern-dev-guidance/issues). Las correcciones a este catálogo van acá.

## Cómo empezar

- **Probá una skill.** Elegí un [caso](agents-skills/README.md), abrí un chat nuevo y [contanos qué pasó](https://github.com/pablomadriaga/agents/issues/new/choose). Indicá versión, agente, modelo si lo conocés, idioma, pedido, resultado esperado y decisión observada. Separá si nombraste la skill, qué archivo abrió y cómo verificaste la respuesta. Marcá lo que no pudiste observar.
- **Revisá un método.** Enlazá el pasaje, aportá un contraejemplo o una fuente autorizada con versión y explicá qué decisión cambia. Señalá excepciones. Si falló la búsqueda, incluí la consulta y la referencia esperada.
- **Conversá sobre un cambio amplio** en [Discussions](https://github.com/pablomadriaga/agents/discussions). Una corrección pequeña puede ir directamente a un pull request.

Usá datos sintéticos o anonimizados. Mantené fuera de issues, forks y commits las credenciales, conversaciones completas, datos identificatorios, investigaciones inéditas y registros privados. Consultá las [pautas de convivencia](CODE_OF_CONDUCT.md) y el [canal de seguridad](SECURITY.md).

## Proponer un cambio

1. Creá un fork y una rama desde la última versión de `main`. Hacé un cambio que pueda revisarse por separado. Para ediciones pequeñas podés usar el editor de GitHub.
2. Explicá el problema y mostrá el antes y el después o la fuente corregida. Para un ejemplo público incluí entradas y resultado esperado. Mantené alineadas las portadas en ambos idiomas. Para el sitio editá [el generador](tools/site.py) y ejecutá `python tools/site.py`.
3. Ejecutá `python tools/check.py` desde la raíz con Python 3.11 o posterior. Informá pruebas, fallos y pendientes. Este control verifica la distribución. Si cambia el comportamiento, probá también el problema original y otro cercano que deba resolverse de forma distinta. Conservá modelo, herramientas y datos. Separá selección automática, recuperación y resolución. Informá repeticiones, costo y tiempo si los mediste. Agregá los archivos nuevos al índice de Git para que el control los vea. Si confiás en el código, sumá `--search` para ejecutar las seis búsquedas locales.
4. Abrí un pull request hacia `main`, vinculá el issue si existe y explicá la evidencia. Podés enviar un borrador. Quien mantiene la colección revisa el cambio, resuelve el empaquetado y verifica los casos afectados antes de integrarlo. Consultá los [reconocimientos](CONTRIBUTORS.md).

### Las ocho bibliotecas distribuidas acá

Para **apren-do**, empezá por el [mapa](agents-skills/apren-do/pedagogia/README.md). Probá un pedido de una pista y otro de una solución completa. Usá proyectos ficticios y mantené en privado las consultas de quienes aprenden.

Para **Terri-mation**, contá una situación de un lugar ficticio sin usar el término especializado. Cambiá un solo dato y comprobá si la [interpretación](agents-skills/terri-mation/SKILL.md) sigue siendo válida. Protegé la identidad de los habitantes.

Para **Producto UX**, probá el [ejemplo de la beca](agents-skills/producto-ux/references/ejemplos/nombrar.md) con y sin horario y canal de publicación confirmados. Incluí el texto propuesto y el hecho que respalda cada promesa. Diferenciá los ensayos simulados de lo observado con participantes.

Cada carpeta se instala por separado. Enlazá la referencia más precisa, conservá los identificadores y citá fuentes, versiones y límites. Preservá los procedimientos en español y proponé traducciones junto a ellos. Sincronizá los documentos comunes de Observatory y justificá cualquier diferencia deliberada.

Son ediciones publicadas. Un cambio de texto puede dejar desactualizados el buscador, los mapas, los árboles y las huellas. Podés enviar la edición puntual en borrador o proponer el cambio en un issue. Indicá qué queda por regenerar. Antes de publicar, quien mantiene la colección reconstruye los recursos afectados desde las fuentes editoriales, sincroniza las copias, prueba instalaciones limpias y repite las verificaciones. Cambiar solo una huella oculta el problema. Preservá los instrumentos históricos sellados.

## Derechos

Aportá solo material que estés autorizado a compartir. Las contribuciones intencionales para su incorporación siguen la sección 5 de [Apache 2.0](LICENSE). Identificá la fuente exacta, licencia, atribución y cambios de cualquier material externo. Enlazá los recursos restringidos. Al redistribuir, conservá los avisos pertinentes e identificá los archivos modificados. Consultá el [alcance](THIRD_PARTY_NOTICES.md). Podés comunicar un hallazgo sin entregar datos privados.
