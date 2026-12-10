# Apriori, FP-growth o intersección vertical

Si las cestas son cortas y el umbral alto, enumerá por tamaño. Uní prefijos frecuentes, eliminá candidatos con algún subconjunto infrecuente y recorré otra vez las cestas. Medí cuántos candidatos sobreviven antes de materializar el nivel siguiente. Un umbral bajo en datos densos puede hacer inviable Apriori.

Si abundan prefijos compartidos, ordená ítems frecuentes por soporte global y comprimí los caminos con conteos. En FP-growth cada sufijo induce una base condicional ponderada y otra poda local con el mínimo absoluto original. En particiones agregá soportes globales antes de descartar por una cuota local arbitraria.

Con pocos documentos por ítem, intersectá listas de IDs ordenadas o mapas de bits por extensión del prefijo. Estimá memoria por densidad. Contrastá los tres caminos en un corte pequeño por identidad y soporte exacto. Un límite de longitud o una muestra cambian la pregunta y deben constar.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [Discovery Intelligence](../../../../../investigacion-observatorios/metodologias-de-descubrimiento.md)

## Decisiones relacionadas

- [¿Qué cosas aparecen juntas? Unidad, soporte y conjuntos cerrados](cestas.md)
- [¿Una regla agrega información sobre la frecuencia de base?](../reglas.md)

---

[Mapa](../../../../../MAPA.md) · o.enumeracion
