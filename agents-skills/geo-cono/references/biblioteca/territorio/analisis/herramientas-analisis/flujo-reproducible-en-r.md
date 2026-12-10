# Flujo reproducible en R

[Herramientas de análisis geoespacial](../../../../vigente/references/herramientas-analisis.md)


| Paso | Herramienta | Control |
| --- | --- | --- |
| Escribir y depurar | [RStudio IDE](https://posit.co/products/open-source/rstudio/) | Trabajá con un proyecto y rutas controladas. Confirmá que el script se ejecute con una sesión limpia o con `Rscript`. |
| Ordenar y unir tablas | [tidyr](https://tidyr.tidyverse.org/) y [dplyr](https://dplyr.tidyverse.org/) | Definí granularidad de filas, claves y cardinalidad. Usá `relationship` en una unión compatible cuando sepas qué cardinalidad esperás. Probá faltantes y multiplicación de filas. |
| Procesar vectores | [sf](https://r-spatial.github.io/sf/) | Comprobá CRS, geometrías, unidades y predicados. Fijá el comportamiento efectivo de S2 o GEOS si altera el resultado, especialmente en límites y coordenadas geográficas. [Geometría esférica en sf](https://r-spatial.github.io/sf/articles/sf7.html) |
| Procesar ráster | [terra](https://rspatial.github.io/terra/) | Comprobá CRS, extensión, origen, resolución, alineación, valores NoData y máscara. Elegí método de remuestreo por tipo de variable y conservá la revisión de insumos. |
| Explorar y diseñar mapas temáticos | [ggplot2](https://ggplot2.tidyverse.org/) | Probá mapas y gráficos complementarios. Conservá escalas, leyenda, período y unidad. Controlá cómo se presentan faltantes e incertidumbre. |
| Mostrar un mapa web | [Leaflet para R](https://rstudio.github.io/leaflet/) | Separá coordenadas de visualización y motor de cálculo. Indicá fecha y evidencia en los detalles de cada capa, y usá símbolos visibles con la base elegida. |
| Publicar informe o tablero | [R Markdown](https://rmarkdown.rstudio.com/) y [flexdashboard](https://rstudio.github.io/flexdashboard/articles/using.html) | Renderizá con entradas y dependencias versionadas. Un flexdashboard puede llevar widgets HTML interactivos y publicarse como HTML. Si usa Shiny para cómputo reactivo, documentá el servicio que requiere. [Integración con Shiny](https://rstudio.github.io/flexdashboard/articles/shiny.html) |
| Reproducir | `Rscript --vanilla`, `sessionInfo()` y [renv](https://rstudio.github.io/renv/) cuando el proyecto lo adopte | Conservá versión y dependencias. Registrá también las versiones de GDAL, GEOS, PROJ y S2 que intervengan. Verificá el script desde cero con un caso de control. |

En el Observatorio, seguí `prototipo-r/ARQUITECTURA.md`. La lógica territorial se verifica fuera del navegador. El cálculo sirve a casos de uso y a la API HTTP. El mapa o tablero presenta los resultados y su respaldo. [Ejercicio de superposición y grillas en R](../../../../vigente/references/casos.md#qué-relación-acredita-una-superposición).

---

[Mapa](../../../../MAPA.md) · doc.79be11f4a845f2
