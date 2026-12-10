# Alcance de la edición 3.2.1

Las cinco bibliotecas se publican para revisión. Cada una contiene sus propios recursos de navegación y cálculo. Hay 1.437 archivos dentro de las skills, con 1.034 contenidos distintos por huella. Las dos Observatory comparten 392 de 396 archivos por ruta y bytes para que cada instalación funcione por separado.

## Qué se comprobó

- Los cinco paquetes se extrajeron en carpetas nuevas en Windows con Python 3.12.10. Pasaron 61 invocaciones de prueba, incluidas 26 entradas que debían rechazarse. Se comprobó la salida de texto de los instrumentos en 47 casos con dos configuraciones de codificación.
- Se verificaron 14.937 enlaces locales de las bibliotecas, incluidos 171 fragmentos. Los 1.357 documentos Markdown son alcanzables desde las entradas. El buscador léxico puede perder una referencia si la consulta usa vocabulario diferente. Conviene probar también los enlaces por decisión y el mapa.
- La conversión del ejemplo IFC requiere IfcOpenShell y RDFLib. Se verificaron la conversión y consultas locales. Falta comprobar el flujo completo en un servidor GraphDB limpio y repetir la instalación en otros sistemas operativos.
- En Observatory, descubrir.py 0.5.1 escribe la salida de consola en UTF-8. Para continuar un estudio sellado con la versión anterior, usá descubrir_050.py con Python en modo UTF-8 y verificá la huella del instrumento original.

## Qué pasó con agentes

En una edición previa, sobre siete pedidos repetidos dos veces por condición, se cumplieron todos los requisitos de la rúbrica en 4 de 14 respuestas sin estas bibliotecas, 7 con selección explícita y 9 con selección automática. Las medianas de entrada fueron aproximadamente 48.787, 70.331 y 69.383 tokens. Los tiempos medianos fueron 23,29, 28,01 y 29,05 segundos. Algunas respuestas omitieron declarar comprobaciones recientes pendientes.

En la última comparación, la distribución publicada seleccionó las entradas esperadas y recuperó procedimientos en seis de seis casos positivos. Cumplió la rúbrica completa en dos. Faltaron comprobaciones de reversión y de transferencia entre operación y cambio de instrumento. Los dos controles negativos se resolvieron sin activar estas cinco bibliotecas.

Son ensayos pequeños de Codex CLI con lector instrumentado, biblioteca aislada y sin navegación web. Las condiciones y los pedidos cambiaron entre ensayos. La mejora de acceso y la calidad de resolución se evalúan por separado. Las trazas privadas y las consignas reservadas permanecen en el laboratorio.

Para contribuir, consultá los [casos de revisión](README.md#cómo-probar-una-skill). Indicá qué versión probaste, qué abrió el agente, qué decisión tomó y qué evidencia permitiría corregirla.
