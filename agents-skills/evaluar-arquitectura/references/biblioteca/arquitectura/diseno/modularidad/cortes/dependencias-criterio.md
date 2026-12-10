# Límites de módulos y dirección de dependencias

Abrí esta ficha cuando una responsabilidad cambia junto a otras, hay reglas duplicadas, aparecen ciclos o se considera introducir capas, puertos, cortes verticales o módulos. Partí de la reconstrucción confirmada y del escenario que falla.

1. Seguí una operación y un cambio reciente o representativo. Identificá llamada, import, contrato público, dueño de la regla, acceso a datos y efecto observable. Registrá los módulos que deben cambiar juntos y el motivo que comparten.
2. Dibujá el borde candidato con **responsabilidad | contrato de entrada | datos que controla | dependencias admisibles | motivo de cambio**. Marcá qué dependencias apuntan a detalles de infraestructura y cuáles expresan coordinación real del dominio.
3. Contrastá conservar el límite y refinar el diseño dentro de él frente a la alternativa que cambia el mecanismo decisivo. Un puerto sirve cuando existe una variación o una frontera que probar. Una agrupación por caso de uso puede reducir el recorrido de cambios que atraviesan capas. Un módulo de dominio sirve para reunir una invariante con un dueño estable. Una duplicación pequeña puede mantener independientes decisiones con motivos de cambio diferentes.
4. Estimá el cambio que cada límite localiza y el contrato extra que exige mantener. Incluí migración, pruebas, ciclo de releases y la capacidad de evolución. Si los problemas se concentran en contención, fallos o despliegues, analizá por separado ese borde físico.

Salida. Mapa de dependencias actuales, borde propuesto, cambio que quedaría localizado, fortalezas por preservar y contraejemplo que puede invalidarlo. Verificá con una prueba de dependencias prohibidas o simulando un cambio representativo. Un recuento de archivos solo tiene sentido si refleja el problema medido.

## Fuentes y rutas relacionadas

[procedimiento-previo.md](../../../../../vigente/procedimiento-previo.md) · [informe.md](../../../../../vigente/references/informe.md) · Complementa [arq.decision.datos](../../datos/autoridad/propiedad-criterio.md) · Complementa [arq.decision.alternativas](../../../decision/calidad/matriz-criterio.md)

## Decisiones relacionadas

- [Hexagonal y Clean Architecture frente a una frontera cambiante](puertos.md)
- [Organizar por flujo de cambio o por capa](vertical.md)

---

[Mapa](../../../../../MAPA.md) · arq.decision.modulos
