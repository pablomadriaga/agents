# Registro de 30 consultas

[Julia y R en un mismo observatorio](../../../../investigacion-observatorios/julia-y-r-interoperabilidad.md)


Las aperturas directas permitieron leer manuales y verificar pasajes. La columna de evidencia enlaza la fuente primaria empleada para cada pregunta, incluidos manuales recuperados por apertura directa.

| ID | Consulta exacta | Pregunta verificada | Evidencia primaria |
|---|---|---|---|
| JR01 | RCall.jl JuliaInterop official documentation installation R_HOME preferences R dynamic library Julia | Instalación y selección de R por proyecto | [RCall.jl, instalación](https://juliainterop.github.io/RCall.jl/stable/installation/) |
| JR02 | RCall.jl JuliaInterop conversions missing NA factors DataFrame date official documentation | Conversiones y pérdidas en la frontera | [RCall.jl, conversiones](https://juliainterop.github.io/RCall.jl/stable/conversions/) |
| JR03 | RCall.jl JuliaInterop GitHub releases compatibility Julia R changelog | Incidentes y cambios del puente | [Releases de RCall.jl](https://github.com/JuliaInterop/RCall.jl/releases) |
| JR04 | JuliaCall R package CRAN documentation installation Julia setup project JuliaCall | Distribución de JuliaCall para R | [Ficha en CRAN](https://cran.r-project.org/web/packages/JuliaCall/index.html) |
| JR05 | JuliaCall R package GitHub JuliaCall releases compatibility Julia Project JuliaConnectoR | Alcance de soporte y dependencia de RCall | [Repositorio oficial de JuliaCall](https://github.com/JuliaInterop/JuliaCall) |
| JR06 | JuliaConnectoR R package CRAN Julia TCP JuliaConnectoR process official documentation | Alternativa con comunicación entre procesos | [Manual de JuliaConnectoR](https://cran.r-project.org/web/packages/JuliaConnectoR/refman/JuliaConnectoR.html) |
| JR07 | Julia official manual running external programs project command line project threads Rscript base system2 | Invocar herramientas externas y capturar estado | [Manual de Julia](https://docs.julialang.org/en/v1/manual/running-external-programs/), [manual de R](https://stat.ethz.ch/R-manual/R-devel/library/base/html/system2.html) |
| JR08 | Julia Pkg official managing packages environments Manifest-v version julia --project instantiate | Entornos y manifiestos versionados | [Manual de Pkg](https://pkgdocs.julialang.org/v1/toml-files/) |
| JR09 | Posit renv official lockfile dependencies system requirements R version restore reproducibility | Qué restaura el lockfile de R | [Introducción a renv](https://rstudio.github.io/renv/articles/renv.html), [hoja de referencia de Posit](https://opensource.posit.co/resources/cheatsheets/renv/) |
| JR10 | Arrow.jl Apache Arrow Julia Arrow.Table write immutable documentation supported types | Implementación del formato Arrow en Julia | [Repositorio de Apache Arrow Julia](https://github.com/apache/arrow-julia) |
| JR11 | Apache Arrow R package read IPC write Arrow feather read parquet documentation schemas timezone | Lectura y escritura de IPC y Parquet en R | [Guía de Apache Arrow para R](https://arrow.apache.org/docs/r/articles/read_write.html) |
| JR12 | Apache Arrow columnar specification null validity dictionary struct timestamp data types timezone | Nulos, diccionarios y tipos temporales | [Formato columnar de Apache Arrow](https://arrow.apache.org/docs/format/Columnar.html) |
| JR13 | Apache Parquet logical types specification TIMESTAMP isAdjustedToUTC DECIMAL integer local time | Escala decimal y semántica de timestamps | [Tipos lógicos de Parquet](https://parquet.apache.org/docs/file-format/types/logicaltypes/) |
| JR14 | Parquet2.jl documentation Julia write read Dataset decimal timestamp implementation parquet | Lector y escritor Julia a verificar | [Parquet2.jl](https://expandingman.gitlab.io/Parquet2.jl/) |
| JR15 | GeoParquet specification primary geometry columns CRS missing OGC CRS84 null axis order | Perfil geoespacial, CRS y columna primaria | [GeoParquet 1.1](https://geoparquet.org/releases/v1.1.0/), [GeoParquet 2.0](https://geoparquet.org/releases/v2.0.0/) |
| JR16 | R sf official documentation st_crs st_transform axis order EPSG 4326 CRS84 | Orden de ejes y transformación | [sf, transformación de coordenadas](https://r-spatial.github.io/sf/reference/st_transform.html) |
| JR17 | Julia Unitful.jl official documentation units conversion dimensions affine temperature uconvert | Conversión de unidades | [Unitful.jl, conversiones](https://juliaphysics.github.io/Unitful.jl/stable/conversion/) |
| JR18 | Julia manual missing values official missing NaN R base NA_integer_ NA_real_ distinction | Semántica de faltantes en ambos lenguajes | [Valores faltantes en Julia](https://docs.julialang.org/en/v1/manual/missing/), [NA de R](https://stat.ethz.ch/R-manual/R-devel/library/base/html/NA.html) |
| JR19 | R base R manual Date POSIXct timezone daylight savings as.POSIXct ISOdatetime official | Conversión entre representaciones temporales de R | [Manual de R](https://stat.ethz.ch/R-manual/R-devel/library/base/html/as.POSIXlt.html) |
| JR20 | Julia Dates standard library and TimeZones.jl official ambiguous nonexistent ZonedDateTime DST | Separación entre tipos civiles y zonas con DST | [Julia Dates](https://docs.julialang.org/en/v1/stdlib/Dates/), [TimeZones.jl](https://juliatime.github.io/TimeZones.jl/stable/types/) |
| JR21 | Julia manual arrays column major performance R base array column major R manual array | Forma, ejes y orden de memoria | [Julia Performance Tips](https://docs.julialang.org/en/v1/manual/performance-tips/), [arreglos de R](https://stat.ethz.ch/R-manual/R-devel/library/base/html/array.html) |
| JR22 | R bit64 integer64 documentation double 2^53 Arrow R int64 round trip Julia | Enteros de 64 bits en la frontera con R | [bit64 en CRAN](https://cran.r-project.org/web/packages/bit64/index.html), [tipos de Arrow para R](https://arrow.apache.org/docs/r/articles/data_types.html) |
| JR23 | Quarto official documentation execution engines Knitr Julia Jupyter Julia single document multiple engines | Motor por documento y motores de Julia | [Opciones de ejecución de Quarto](https://quarto.org/docs/computations/execution-options.html), [Julia en Quarto](https://quarto.org/docs/computations/julia.html) |
| JR24 | Quarto official freeze project render cache computational reproducibility execute freeze | Cuándo se ejecuta un documento en un proyecto | [Ejecución de proyectos Quarto](https://quarto.org/docs/projects/code-execution.html) |
| JR25 | JuMP official documentation solutions termination status primal dual infeasible optimal MathOptInterface | Interpretación de terminación y estados de la solución | [Soluciones en JuMP](https://jump.dev/JuMP.jl/stable/manual/solutions/) |
| JR26 | SciML DifferentialEquations official documentation saving saveat tolerance solver return codes SciMLBase successful_retcode | Grilla, tolerancias y estado de integración | [Opciones del solucionador](https://docs.sciml.ai/DiffEqDocs/stable/basics/common_solver_opts/), [SciMLBase](https://docs.sciml.ai/SciMLBase/stable/interfaces/Solutions/) |
| JR27 | R official stats glm prediction intervals R ggplot2 reference geom ribbon statistical visualization | Escala de predicción y representación de intervalos | [Predicción de GLM en R](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/predict.glm.html), [ggplot2](https://ggplot2.tidyverse.org/reference/geom_ribbon.html) |
| JR28 | Julia R interoperable process reproducible data analysis targets R tarchetypes external files Julia JuliaCall published | Orquestación basada en archivos como dependencia | [targets, declarar una tarea](https://docs.ropensci.org/targets/reference/tar_target.html) |
| JR29 | Julia Project Manifest native dependencies artifacts preferences documentation R renv system dependencies BLAS | Dependencias nativas y preferencias fuera de un solo lockfile | [Artefactos de Julia](https://pkgdocs.julialang.org/v1/artifacts/), [Preferences.jl](https://juliapackaging.github.io/Preferences.jl/stable/), [renv con Docker](https://rstudio.github.io/renv/articles/docker.html) |
| JR30 | Apache Arrow interoperability testing integration cross language canonical test cases parquet testing | Pruebas de integración entre lectores de distintos lenguajes | [Apache Arrow, pruebas de integración](https://arrow.apache.org/docs/format/Integration.html) |

---

[Mapa](../../../../MAPA.md) · doc.7c8df1df1cf10e
