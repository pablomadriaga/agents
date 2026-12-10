# Instrumentos disponibles

La navegación por enlaces funciona sin instalar bibliotecas. Los comandos parten de la carpeta de esta skill. El buscador y los cálculos propios usan Python 3.11 o posterior y biblioteca estándar. La documentación incluye técnicas que requieren datos, acceso autorizado, bibliotecas o servicios específicos al aplicarlas. Verificá versión, permisos y vigencia para la tarea concreta. Sin red registrá las verificaciones pendientes.

El buscador usa términos del título, problemas, vocabulario afín y texto por pasaje con peso de rareza. Un resultado es una pista. Leé alcance, población y excepciones. Con --json obtenés rangos y términos coincidentes. Con -k elegís cuántos candidatos devolver. El mapa y los enlaces permiten navegar cuando el vocabulario difiere demasiado. El índice se reconstruye al editar la biblioteca en el laboratorio. Las decisiones de ediciones anteriores son antecedentes para interpretar la entrada actual.

## Medición en JSON UTF-8

`python scripts/territorio.py reparto archivo.json` recibe lista de objetos con origen único, cantidad extensiva no negativa y pesos como diccionario de destino a fracción del origen. Rechaza sobreasignación y devuelve remanente por origen. Debés verificar que las zonas constituyan una partición y que el auxiliar sea defendible.

`python scripts/territorio.py moran archivo.json` recibe objeto con valores por ID, pesos por ID y vecino, permutaciones positivas y semilla entera. Exige al menos tres unidades, variación, pesos no negativos, diagonal cero y resolución previa de islas. Usa los pesos tal como se entregan. Contrasta cola superior bajo intercambiabilidad simple con empates numéricos. Para dependencia por bloques o residuos ajustá el diseño.

Los ejemplos locales en examples incluyen consultas RDF, un modelo IFC y configuración de ensayo. Para convertir IFC se requieren IfcOpenShell y RDFLib. Las consultas con funciones espaciales e inferencia requieren un motor compatible verificado. Una consulta RDF local cubre solo las capacidades de su motor. Los paquetes del verificador del laboratorio quedan separados.

---

[Mapa](MAPA.md) · uso.instrumentos


## Contrastes y comprobaciones

- [¿Cambia la conclusión según quién recibe el borde?](biblioteca/territorio/medicion/superposicion/sensibilidad/escenarios.md)

[Mapa](MAPA.md)
