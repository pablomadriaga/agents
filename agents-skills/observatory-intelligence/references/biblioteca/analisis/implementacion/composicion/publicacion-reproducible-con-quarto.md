# Publicación reproducible con Quarto

[Componer un observatorio por problema](../../../../knowledge-core/composicion.md)


Considerá Quarto cuando el resultado deba leerse y repetirse como informe, tablero, sitio o libro. Conservá el documento fuente, el código, el manifiesto de insumos con revisiones y un entorno reproducible. SQL puede preparar las tablas mediante el motor de datos elegido. Para un documento que se beneficie de combinar lenguajes en ejecución, el motor nativo `julia` admite bloques R y Python mediante las integraciones `RCall.jl` y `PythonCall.jl`, que se importan explícitamente. Documentá la versión de Quarto, el motor efectivo y los entornos y dependencias que use cada bloque. [Julia en Quarto](https://quarto.org/docs/computations/julia.html) · [Opciones de ejecución](https://quarto.org/docs/computations/execution-options.html)

Renderizá con las entradas preservadas en un entorno limpio y verificá cifras, membresías y figuras clave. Si la publicación incluye exploración interactiva, comprobá el universo inicial y la exportación o recuperación de una selección. Entregá el documento `.qmd` y sus archivos vinculados junto con la salida renderizada y el registro de comprobación. [Dashboards](https://quarto.org/docs/dashboards/) · [Sitios](https://quarto.org/docs/websites/) · [Libros](https://quarto.org/docs/books/)

---

[Mapa](../../../../MAPA.md) · doc.94e581bed9afe1
