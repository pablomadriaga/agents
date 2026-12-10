# Instrumentos disponibles

La navegación por enlaces funciona sin instalar bibliotecas. Los comandos parten de la carpeta de esta skill. El buscador y los cálculos propios usan Python 3.11 o posterior y biblioteca estándar. La documentación incluye técnicas que requieren datos, acceso autorizado, bibliotecas o servicios específicos al aplicarlas. Verificá versión, permisos y vigencia para la tarea concreta. Sin red registrá las verificaciones pendientes.

El buscador usa términos del título, problemas, vocabulario afín y texto por pasaje con peso de rareza. Un resultado es una pista. Leé alcance, población y excepciones. Con --json obtenés rangos y términos coincidentes. Con -k elegís cuántos candidatos devolver. El mapa y los enlaces permiten navegar cuando el vocabulario difiere demasiado. El índice se reconstruye al editar la biblioteca en el laboratorio. Las decisiones de ediciones anteriores son antecedentes para interpretar la entrada actual.

## Preferencia binaria unilateral

`python scripts/preferencia.py archivo.json` lee un objeto JSON con decisivos, p_nula, p_alternativa mayor que la nula, alfa y opcionalmente favor. Las probabilidades deben estar estrictamente entre cero y uno. Devuelve votos mínimos, error efectivo, potencia y, con votos observados, cola superior. Un mínimo nulo indica que ningún conteo alcanza ese alfa con ese tamaño. Cálculo en coma flotante, las colas extremas pueden redondear a cero.

Usalo para un tamaño fijo, personas independientes y dirección elegida de antemano. Documentá empates y abandonos sobre la muestra completa. Si existen estratos, repetición por participante, varias alternativas o miradas sucesivas, diseñá el análisis correspondiente. Para afirmar un efecto hacen falta datos. Las herramientas de diseño, activos, cuentas y navegador dependen de la rama y deben comprobarse en su etapa.

---

[Mapa](MAPA.md) · uso.instrumentos
