# Herramientas de análisis geoespacial

[Volver a geo-cono](../SKILL.md) · [Ciclo de análisis y cartografía](ciclo-analisis.md) · [Calidad de relaciones](calidad-relaciones.md)

## Índice

- [Elegir herramienta según el trabajo](#elegir-herramienta-según-el-trabajo)
- [Flujo reproducible en R](#flujo-reproducible-en-r)
- [Repetición entre motores y entornos](#repetición-entre-motores-y-entornos)

## Elegir herramienta según el trabajo

Partí del software y los formatos que ya sostienen el proyecto. Elegí otro entorno cuando cubra una operación, una forma de despliegue o una necesidad de reproducibilidad concreta. Comprobá disponibilidad, versiones, licencias y permisos en el entorno que ejecutará el cálculo.

| Entorno | Cuándo usarlo | Qué dejar para reproducir |
| --- | --- | --- |
| **QGIS Desktop** | Explorar capas, inspeccionar geometrías y atributos, comparar mapas, diseñar simbología o armar una cadena de Processing. | Conservá proyecto y fuentes, el modelo o algoritmo de Processing, su proveedor, versión y parámetros. Verificá qué selección o filtro estaba activo. [Documentación de QGIS](https://docs.qgis.org/3.40/en/docs/user_manual/processing/standalone.html) |
| **PyQGIS y qgis_process** | Automatizar lógica específica de QGIS. PyQGIS expone el proyecto, las capas y Processing. `qgis_process` ejecuta algoritmos disponibles desde la línea de comandos. | Fijá entorno QGIS, versión, identificador de algoritmo, parámetros, proveedores y extensiones requeridas. Ejecutá una muestra con el entorno de destino. [PyQGIS Developer Cookbook](https://docs.qgis.org/3.40/en/docs/pyqgis_developer_cookbook/) · [Processing desde CLI](https://docs.qgis.org/3.40/en/docs/user_manual/processing/standalone.html) |
| **ArcPy** | Ejecutar geoprocesamiento de ArcGIS, usar formatos y geodatabases del entorno Esri o automatizar flujos existentes de ArcGIS Pro. | Fijá versión y entorno Python, herramientas, parámetros, licencia y extensiones. Registrá parámetros de entorno que afectan al cálculo, como extensión, sistema de salida, tamaño de celda, máscara y ráster de alineación. [ArcPy](https://pro.arcgis.com/en/pro-app/latest/arcpy/get-started/installing-arcpy.htm) |
| **ArcGIS Notebooks y ArcGIS Notebook Server** | Trabajar en cuadernos de ArcGIS Pro, Online o Enterprise según dónde vivan los datos y quién deba ejecutar. Notebook Server se usa en Enterprise. ArcGIS API for Python permite operar con contenido y servicios de un portal. Disponibilidad de ArcPy, extensiones y permisos dependen del entorno y del runtime. | Registrá ubicación, runtime, permisos, dependencias y forma de acceso. Reiniciá y ejecutá todo contra las mismas entradas. Para tareas recurrentes mové el cálculo comprobado a una función o script invocable y probá fallos de fuente. [Notebooks de Pro](https://doc.esri.com/en/arcgis-pro/latest/arcpy/get-started/pro-notebooks.html) · [ArcGIS Notebooks](https://developers.arcgis.com/documentation/portal-and-data-services/portals/notebooks/) · [Runtime en Notebook Server](https://enterprise.arcgis.com/en/notebook/11.5/use/linux/specify-the-runtime-of-a-notebook.htm) · [ArcGIS API for Python](https://developers.arcgis.com/python/latest/guide/overview-of-the-arcgis-api-for-python/) |
| **R** | Combinar transformación, cálculo espacial, estadística, visualización y generación de informes reproducibles. Es una ruta central del Observatorio para el prototipo en R. | Versioná script, R, paquetes y motores geométricos. Anotá CRS, grilla, unidades, tratamiento de bordes y fuentes. Separá las funciones de cálculo del notebook, reporte, API o interfaz que las llama. [Ecosistema R espacial](https://r.geocompx.org/) · [Spatial Data Science con R](https://r-spatial.org/book/) |
| **Julia** | Probar algoritmos geoespaciales, ráster multidimensional, modelado geoespacial o geostatística si lo pide el caso. Usá `GeoInterface.jl` para interfaces geométricas compatibles, `ArchGDAL.jl` para acceso vía GDAL, `Rasters.jl` para trabajo ráster y `GeoStats.jl` para flujos geoestadísticos. | Fijá `Project.toml` y `Manifest.toml`, anotá los motores y probá intercambio en una muestra. Medí tiempo, memoria y resultados antes de migrar un cálculo. [GeoInterface](https://juliageo.org/GeoInterface.jl/stable/) · [ArchGDAL](https://yeesian.com/ArchGDAL.jl/stable/) · [Rasters](https://rafaqz.github.io/Rasters.jl/stable/) · [GeoStats](https://juliaearth.github.io/GeoStatsDocs/stable/) · [Entornos Julia](https://pkgdocs.julialang.org/v1/environments/) |
| **Python o JavaScript** | Con Python, `GeoPandas` y `Shapely` sirven para transformaciones vectoriales y `Rasterio` para insumos ráster. En web, herramientas como Turf.js pueden apoyar cálculos acotados e inspección. | Reutilizá el cálculo validado del proyecto para resultados publicados. Si calculás en otro motor, probá unidades, geodésica o plano, predicados de borde y precisión. [GeoPandas](https://geopandas.org/en/stable/) · [Shapely](https://shapely.readthedocs.io/en/stable/) · [Rasterio](https://rasterio.readthedocs.io/en/stable/) · [Turf.js](https://turfjs.org/) |

## Flujo reproducible en R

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

En el Observatorio, seguí `prototipo-r/ARQUITECTURA.md`. La lógica territorial se verifica fuera del navegador. El cálculo sirve a casos de uso y a la API HTTP. El mapa o tablero presenta los resultados y su respaldo. [Ejercicio de superposición y grillas en R](casos.md#qué-relación-acredita-una-superposición).

## Repetición entre motores y entornos

1. Fijá producto de entrada, formato, CRS, ejes, unidades, tolerancia, tratamiento del borde, grilla, máscara y transformación.
2. Ejecutá las mismas entradas de control en los motores que usarás. Compará IDs, cardinalidad, predicados, área, cobertura efectiva y unidades. Las tolerancias de comparación dependen de precisión y finalidad.
3. Si difieren, aislá operación, versión o configuración y revisá el contrato antes de publicar. Guardá un ejemplo mínimo con el caso positivo, borde, no coincidencia y dato sin cobertura cuando correspondan.
4. Conservá la ejecución completa como artefacto regenerable. Un proyecto SIG, cuaderno o tablero tiene que enlazar a sus fuentes, sus parámetros y las pruebas del cálculo que presenta.
