# Ecosistemas que vale la pena observar

[R, Julia y Python en los observatorios](../../../../investigacion-observatorios/ecosistemas-cientificos.md)


| Ecosistema | Qué llevaría a la investigación | Fuentes |
|---|---|---|
| **R** | Tidyverse y data.table para trabajo tabular, Tidymodels para flujos predictivos, R-spatial y Tidyverts para preguntas espaciales y temporales. CRAN Task Views y rOpenSci aportan curación y procesos de revisión. ggplot2 y Shiny cubren figura y aplicación analítica respectivamente. | [Tidyverse](https://www.tidyverse.org/) · [data.table](https://rdatatable.gitlab.io/data.table/index.html) · [Tidymodels](https://www.tidymodels.org/) · [R-spatial](https://r-spatial.org/) · [Tidyverts](https://tidyverts.org/) · [ggplot2](https://ggplot2.tidyverse.org/) · [Shiny](https://shiny.posit.co/) |
| **Julia** | SciML para modelos científicos y solvers, JuliaDynamics y Agents.jl para dinámica y simulación, JuMP para optimización. JuliaStats, Turing, JuliaGraphs, JuliaGeo, JuliaData y Makie amplían los candidatos a estadística, inferencia bayesiana, grafos, espacio, tabulación y visualización. | [SciML](https://docs.sciml.ai/Overview/stable/) · [JuliaDynamics](https://github.com/JuliaDynamics) · [Agents.jl](https://juliadynamics.github.io/Agents.jl/stable/) · [JuMP](https://jump.dev/JuMP.jl/stable/) · [JuliaStats](https://juliastats.org/) · [Turing](https://turinglang.org/) · [JuliaGraphs](https://juliagraphs.org/) · [JuliaGeo](https://juliageo.org/) · [JuliaData](https://github.com/JuliaData) · [Makie](https://docs.makie.org/stable/) |
| **Python** | Punto de comparación para adquisición y operación, además de alternativa científica en cada fila del catálogo. La comunidad Scientific Python es útil para observar cambios de interoperabilidad y coordinación entre proyectos. | [Scientific Python](https://scientific-python.org/) |

### Qué monitorearía Observatory Evolution

| Señal | Fuente | Qué permite decidir |
|---|---|---|
| Curación por disciplina | [CRAN Task Views](https://cran.r-project.org/web/views/) y [repositorios de las vistas](https://github.com/cran-task-views) | Descubrir incorporaciones y retiros, leer su contexto y seguir el enlace al paquete o método. Las vistas citadas son Spatial, SpatioTemporal, OfficialStatistics, Econometrics, TimeSeries, NetworkAnalysis, ReproducibleResearch, Optimization y WebTechnologies. |
| Evaluación de software y prácticas de mantenimiento | [rOpenSci Peer Review](https://ropensci.org/software-review/) · [Guía de desarrollo](https://devguide.ropensci.org/) · [Guía de revisión estadística](https://stats-devguide.ropensci.org/) | Incorporar criterios para examinar software, pruebas y alcance de la revisión. rOpenSci distingue la revisión de herramientas para el ciclo de datos de la revisión de algoritmos estadísticos. |
| Registro, publicación de versiones y mantenimiento | [R-universe](https://docs.r-universe.dev/) · [Julia General](https://github.com/JuliaRegistries/General) · [Scientific Python](https://scientific-python.org/) | Registrar disponibilidad, cambios de versiones, problemas de compatibilidad y señales que ameriten una comprobación. |
| Evidencia científica y métodos emergentes | [JSS](https://www.jstatsoft.org/) · [JOSS](https://joss.theoj.org/) · [arXiv](https://info.arxiv.org/about/index.html) · [OpenAlex](https://docs.openalex.org/) | Encontrar artículos de métodos, software publicado, preprints y relaciones bibliográficas. Registrar el tipo de publicación y su vínculo con la versión evaluada. |

**Dos revisiones observadas el 5 de diciembre de 2026.** Los encabezados oficiales muestran `TimeSeries` **2026-11-28** y `Spatial` **2026-11-14**. Son buenos puntos de partida para ensayar E00. Una revisión de una vista puede abrir una investigación sobre una capacidad. La adopción requiere comprobar el cambio en documentación, código o resultados y evaluar su pertinencia. [CRAN TimeSeries](https://cran.r-project.org/web/views/TimeSeries.html) · [CRAN Spatial](https://cran.r-project.org/web/views/Spatial.html)

---

[Mapa](../../../../MAPA.md) · doc.a25d449860a0fa
