# ¿Cambió el fenómeno o cambió lo que pudimos observar?

[Mapa de la biblioteca](../../MAPA.md) · [Observación e identificabilidad](../reference/observacion-identificabilidad.md) · [Escala e interacción](../reference/visual-y-redes.md)

Abrí este procedimiento si dos recuentos o dos mapas sugieren un cambio y necesitás decidir si corregir el instrumento, ampliar la evidencia o revisar un hallazgo publicado.

## Entrada y salida

**Entrada.** Pregunta, captura original fijada, contrato de cobertura, definición de identidad, dos instrumentos o escenarios y consumidores que podrían cambiar. **Salida.** Un plan ejecutable, un recibo con miembros y diferencias por producto, una afirmación acotada, sus objeciones y la siguiente observación que puede resolverlas.

1. **Fijá qué estás contando.** Especificá unidad, población observable, intervalo UTC, límite espacial, unidad de exposición y predicado de inclusión antes del contraste. Diferenciá tiempos del fenómeno, de revisión de la fuente y de captura. Si el universo es incierto, delimitá qué representa el recuento y qué población latente queda abierta.
2. **Reconstruí ambos instrumentos sobre las mismas entradas.** Conservá todas las categorías originales y hacé explícito todo filtro. Validá estructura, recuento y claves de la captura. Compará resultados por unidad y segmento, incluidos los que deberían conservarse. La coincidencia de dos totales permite que sus miembros sean distintos.
3. **Relocalizá cada diferencia.** Si un elemento pasa de una celda a otra, retraelo de la anterior y añadilo a la nueva. Si conserva membresía y cambia una coordenada, categoría o campo que ve el usuario, actualizá ese detalle. Verificá el conjunto exacto de IDs mediante recálculo completo. Para otro consumidor, declarale su propio criterio de equivalencia.
4. **Someté el resultado al diseño de observación.** Compará umbrales y cortes justificados, conservá sus denominadores y estratificá cuando cambia la composición. Un desequilibrio por categoría puede producir un cambio de signo en la comparación de conteos. Si el patrón sale de la exploración, fijalo como hipótesis para contrastar con nueva evidencia.
5. **Elegí la próxima medición por poder discriminante.** Identificá explicaciones que siguen siendo compatibles. Elegí una observación que prediga resultados distintos bajo esas explicaciones. Llevá a Evolution cualquier cambio que afecte un instrumento o conclusiones históricas y vinculá productos con sus miembros y versiones. [Protocolo de traspaso](../impacto.md#registro-de-traspaso).

### Por qué importa el diseño de detección

Un registro resulta de un evento, de que el sistema lo detecte y de que el catálogo lo publique con un valor que satisfaga el filtro. Detectabilidad, medición y reglas de inclusión pueden variar con la zona, el tiempo o la intensidad. Por eso dos recuentos por unidad de tiempo pueden describir exactamente el catálogo y dejar abierta la comparación de intensidad del fenómeno. En sismología, la magnitud de completitud depende de la región y el intervalo y puede aumentar transitoriamente en una secuencia de réplicas. Un umbral de descarga fija la consulta, mientras que un umbral de completitud requiere evidencia independiente o una estimación sobre un catálogo adecuado. [Mignan y Woessner, *Estimating the Magnitude of Completeness*](https://doi.org/10.5078/corssa-00180805).

La sensibilidad a un escenario de omisión puede expresarse sin estimar casos perdidos. Dados recuentos observados `a`, `b` y duraciones `T₁`, `T₂`, la menor adición entera a la segunda ventana que alcanza la tasa de la primera es `max(0, ceil(a × T₂ / T₁) − b)`. Este cálculo describe un escenario unidireccional con la primera ventana fija. Para acotar un patrón real hacen falta límites defendibles sobre errores de ambas ventanas. Para atribuirlo o calcular incertidumbre de un proceso de réplicas, definí un modelo que represente su dependencia temporal y un diseño capaz de contrastarlo.

## Transferir el procedimiento

- **Territorio.** En dos ediciones de un padrón de comercios, usá ID de establecimiento, fechas de observación y cobertura por municipio. Separá cierre, cambio de identificador y pérdida de publicación. Un recuento coincidente de locales puede ocultar reemplazo de miembros.
- **Economía.** En un índice revisado, conservá edición o *vintage*, fecha efectiva y disponibilidad. Compará el dato publicado en la fecha de decisión con la revisión actual y la diferencia entre definiciones antes de corregir informes históricos.
- **Tecnología.** Cuando se modifica cómo clasifica releases un lector, probá ambas versiones sobre los mismos eventos y contrastá estabilidad por ecosistema. Preservá la diferencia entre ausencia en una página y una versión retirada.

El instrumento analítico lo determina la pregunta. Para contrastar cuentas e identidad basta la biblioteca estándar. Para caracterizar detección, temporalidad, distancias, cambios de régimen o dependencia, consultá los [ecosistemas científicos](../../investigacion-observatorios/ecosistemas-cientificos.md), la [referencia de inferencia](../reference/inferencia-y-descubrimiento.md) y la [de visualización](../reference/visual-y-redes.md). Fijá el contrato independientemente de si se implementa con R, Julia, Python, JavaScript u otro entorno.

---

[Mapa](../../MAPA.md) · doc.c3aaa8f33a219d
