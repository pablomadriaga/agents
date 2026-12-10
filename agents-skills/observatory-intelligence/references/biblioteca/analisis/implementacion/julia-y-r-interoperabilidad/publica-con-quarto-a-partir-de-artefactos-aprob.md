# Publicá con Quarto a partir de artefactos aprobados

[Julia y R en un mismo observatorio](../../../../investigacion-observatorios/julia-y-r-interoperabilidad.md)


Para un informe estadístico o territorial, elegí un documento R con Knitr que lea el lote validado de Julia. Si necesitás una nota de simulación, agregá un documento Julia con motor explícito y enlazalo al mismo recibo. Quarto documenta un motor Julia y otro Jupyter con IJulia. El motor se resuelve por documento, con opciones de prioridad de proyecto. Tratá la exportación y su hash como dependencias de la publicación. Una renovación de datos puede dejar intacto el texto fuente que inspecciona `freeze: auto` en un render completo de proyecto. Probá que un cambio de captura dispare el cálculo y la publicación esperados, y registrá versiones del motor y rutas de los productos. [Selección de motor](https://quarto.org/docs/computations/execution-options.html#engine-binding), [motores de Julia](https://quarto.org/docs/computations/julia.html), [ejecución de proyectos y freeze](https://quarto.org/docs/projects/code-execution.html).

---

[Mapa](../../../../MAPA.md) · doc.083f83ec115ebe
