# ¿Una regla agrega información sobre la frecuencia de base?

Construí la tabla de presencia de A y B sobre las mismas oportunidades. Sea n el total y a, b, ab sus conteos marginales y conjunto. Soporte = ab/n. Confianza A→B = ab/a. Elevación = ab·n/(a·b). Exceso absoluto = ab/a − b/n. Si falta un denominador, declaralo indefinido. Al invertir la flecha cambia la confianza. La elevación se conserva.

Un consecuente ubicuo puede dar confianza alta con exceso nulo. Una coincidencia rara puede tener elevación enorme. Entregá los cuatro conteos, oportunidades desconocidas y una magnitud que altere la decisión. Para dependencia entre cestas, remuestreá emisores o bloques temporales enteros. Contrastá contra la mezcla dentro de emisor, período y disponibilidad.

Congelá las reglas seleccionadas y repetí en otra ventana independiente. Buscá desaparición tras deduplicar o condicionar por exposición compartida. Si importa que A anticipe B, abrí el análisis secuencial. Para cálculo reproducible con ventanas y desconocidos usá `python scripts/medir.py reglas archivo.json`.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [Discovery Intelligence](../../../../investigacion-observatorios/metodologias-de-descubrimiento.md)

## Decisiones relacionadas

- [¿Qué cosas aparecen juntas? Unidad, soporte y conjuntos cerrados](frecuencia/cestas.md)
- [¿En qué orden ocurre y cuánto tarda?](secuencias.md)
- [Descubrir sin gastar la confirmación](../../inferencia/descubrimiento/reserva.md)
- [Apriori, FP-growth o intersección vertical](frecuencia/enumeracion.md)

---

[Mapa](../../../../MAPA.md) · o.reglas
