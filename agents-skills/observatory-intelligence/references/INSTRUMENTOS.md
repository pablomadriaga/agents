# Instrumentos disponibles

La navegación por enlaces funciona sin instalar bibliotecas. Los comandos parten de la carpeta de esta skill. El buscador y los cálculos propios usan Python 3.11 o posterior y biblioteca estándar. La documentación incluye técnicas que requieren datos, acceso autorizado, bibliotecas o servicios específicos al aplicarlas. Verificá versión, permisos y vigencia para la tarea concreta. Sin red registrá las verificaciones pendientes.

El buscador usa términos del título, problemas, vocabulario afín y texto por pasaje con peso de rareza. Un resultado es una pista. Leé alcance, población y excepciones. Con --json obtenés rangos y términos coincidentes. Con -k elegís cuántos candidatos devolver. El mapa y los enlaces permiten navegar cuando el vocabulario difiere demasiado. El índice se reconstruye al editar la biblioteca en el laboratorio. Las decisiones de ediciones anteriores son antecedentes para interpretar la entrada actual.

## Cálculos por estrato

Pasá un archivo JSON UTF-8 que contenga una lista de registros con id único y estrato, ambos cadenas. En `python scripts/medir.py reglas archivo.json` agregá a y b booleanos o null si se desconoce. Cada fila representa una oportunidad. El cálculo usa pares completos e informa faltantes. Revisá si las pérdidas son selectivas.

En `python scripts/medir.py pares archivo.json` agregá control y candidata como aciertos booleanos contra la misma referencia y critico como indicador de veto por fallo de la candidata. Fijá previamente cómo puntuar omisiones. Se reportan discordancias y fallos críticos, incluso compartidos. La inferencia requiere conocer unidades independientes y márgenes.

## Instrumentos heredados

Desde [captura y replay](knowledge-core/laboratorio.md) y [descubrimiento por segmentos](knowledge-core/descubrimiento-ejecutable.md) usá datos propios. Los scripts se encuentran en references/knowledge-core/scripts. Usá --help en los comandos principales y rutas de salida fuera del paquete. lab.py escribe un almacén SQLite y admite entradas locales o acceso HTTP autorizado. descubrir.py opera con CSV y plan. event_study.py y vista_eventos.py son específicos del contrato de eventos documentado en su código. Revisá alcance antes de extrapolar. Los proveedores opcionales descritos en los estudios solo se requieren al elegirlos. Los ensayos de Scrapy y DuckDB quedan en el laboratorio.

El motor de decisiones de Sol se conserva en references/knowledge-core/scripts/referencia.py. Usá validar para comprobar las fichas del motor, decidir para seguir sus condiciones, impacto para dependencias y evaluar para el contraste categórico con protocolo congelado. Consultá --help para los insumos. El buscador general abarca también las ampliaciones.

---

[Mapa](MAPA.md) · uso.instrumentos


## Contrastes y comprobaciones

- [¿Cambia la conclusión según quién recibe el borde?](biblioteca/territorio/medicion/superposicion/sensibilidad/escenarios.md)

[Mapa](MAPA.md)
