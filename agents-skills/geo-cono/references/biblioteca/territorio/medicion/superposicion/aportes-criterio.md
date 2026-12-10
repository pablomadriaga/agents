# Atribuir una diferencia de superficie

Aplicá esta ficha cuando dos capas compatibles difieren en superficie o cuando una diferencia total debe traducirse en entidades que merecen inspección. Su alcance es la discrepancia observada dentro del soporte común y los supuestos de borde.

## Procedimiento

1. Fijá revisión, fecha, cobertura válida, clases comparables, CRS, resolución, unidad y regla de borde. Conservá la zona sin cobertura de cada insumo. Para áreas vectoriales, probá un CRS apropiado al área y registrá el método. Para grillas, compará alineación, recorte, NoData y aporte de celdas parciales.
2. Sobre el soporte común calculá por separado `A ∩ B`, `A \ B` y `B \ A`. Guardá los totales, ámbitos y unidades. Contrastá `área(A)` con la intersección más la diferencia correspondiente, dentro de una tolerancia numérica documentada. Un borde compartido tiene área cero.
3. Descomponé cada dirección por identificador. Si dos entidades aportan al mismo fragmento, definí una atribución exclusiva reproducible o informá el solapamiento de aportes y el total único. Reconciliá la suma de fragmentos y la superficie de su unión antes de expresar porcentajes.
4. Calculá la fracción de cada aporte sobre el total de su dirección. Conservá además el aporte en unidades absolutas. Recalculá con otro borde, recorte o resolución admisible y aplicá el umbral solicitado a cada versión. Declarar si el umbral es estricto o inclusivo forma parte de la regla.
5. Entregá un total por sentido y una tabla ID, aporte base, fracción, aporte alternativo y decisión. Clasificá los casos como estables, sensibles al supuesto o indeterminados. Para una visita precisá qué afirmación se busca comprobar y qué geometría original la sustenta.

## Control y resultado

Con 30 ha de A fuera de B y 9 ha en el sentido inverso, las primeras 30 se atribuyen como 18, 8 y 4 ha tras deduplicar. El primer aporte es 60 %. Si el borde alternativo da 13, 2 y 5 ha y el criterio exige más de 6 ha en las dos delimitaciones, solo el primer caso supera el criterio en ambas. El segundo depende del borde. Conservá 9 ha como total del sentido inverso.

Si cambia cobertura, fecha o clasificación, limitá el resultado al dominio efectivamente comparable. Para afirmar una transformación del territorio, contrastá la discrepancia con otra evidencia fechada. Guardá máscara, parámetros, artefacto del cruce y los fragmentos que sostienen la decisión.

[Calidad de capas](../../../../vigente/references/calidad-relaciones.md) · [Descubrimiento territorial](../../../../vigente/references/descubrimiento-territorial.md) · [Casos de superposición](../../../../vigente/references/casos.md)

## Fuentes y rutas relacionadas

[calidad-relaciones.md](../../../../vigente/references/calidad-relaciones.md) · [descubrimiento-territorial.md](../../../../vigente/references/descubrimiento-territorial.md) · [casos.md](../../../../vigente/references/casos.md) · Complementa [geo.fuentes.contrato](../../fuentes/seleccion/catalogo-y-contrato-criterio.md)

## Decisiones relacionadas

- [¿Por qué dos cálculos de superficie difieren?](bordes.md)
- [Pasar población entre límites que no coinciden](reparto.md)

---

[Mapa](../../../../MAPA.md) · geo.cruces.aportes
