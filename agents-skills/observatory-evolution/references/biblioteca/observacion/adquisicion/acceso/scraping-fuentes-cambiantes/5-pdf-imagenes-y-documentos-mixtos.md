# 5. PDF, imágenes y documentos mixtos

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Capturá primero el archivo original y validá que se pueda abrir y que su número de páginas sea coherente con lo esperado. Elegí extracción por página. Para texto nativo, registrá página, caja y orden de lectura, y verificá tablas con geometría si contienen campos críticos. Para páginas de imagen o con capa de texto corrupta, renderizá con parámetros versionados y probá OCR con orientación, idioma y segmentación adecuados. Conservá la transformación entre coordenadas del render y el original. La salida textual auxiliar de OCRmyPDF incluye texto reconocido por OCR y puede omitir el texto nativo de páginas que ya lo tenían. Si hay un manifiesto IIIF público, evaluá si sus canvases, imágenes y anotaciones identifican páginas y transcripciones con menor costo de integración. [pdfplumber](https://github.com/jsvine/pdfplumber/blob/stable/README.md) · [OCRmyPDF](https://ocrmypdf.readthedocs.io/en/stable/cookbook.html) · [Calidad en Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html) · [IIIF Presentation 3](https://iiif.io/api/presentation/3.0/)

Validá por tipo de documento y calidad visual. Medí error de caracteres sobre una muestra transcripta y coincidencia exacta de campos críticos por separado. Incluí números con signo, decimales, ceros iniciales, unidades, fechas, encabezados y notas al pie. Etiquetá valores dudosos con evidencia de página y región. Exigí revisión visual para campos críticos fuera del umbral acordado o con controles aritméticos fallidos. Si el nuevo PDF reemplaza al anterior en la misma URL, compará primero páginas y secciones. Preservá ambas capturas con su fecha de observación y la corrección observada por campo.

---

[Mapa](../../../../../MAPA.md) · doc.ebe44b4c8ab899
