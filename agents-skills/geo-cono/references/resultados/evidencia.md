# Evaluación de geo-cono con fuentes públicas

6 de diciembre de 2026

## Discrepancias trabajadas

### Ansenuza

La Ley 27.673 separa **185.939 ha aproximadas de parque** y **475.477 ha aproximadas de reserva nacional**. La ficha general de APN y la categoría de la fila del IGN pueden llevar a registrar las **661.416 ha combinadas** bajo una sola figura. El sitio Ramsar tiene una superficie publicada de **996.000 ha**. El cociente de superficies nominales es 66,41 %. El porcentaje del sitio cubierto por figuras nacionales requiere medir la intersección con la unión de los dos polígonos. El dossier del experimento carece de las geometrías de esa intersección. [Ley 27.673](https://www.boletinoficial.gob.ar/detalleAviso/primera/266378/20220713) · [Ficha de APN](https://www.argentina.gob.ar/parquesnacionales/centro/parque-nacional-ansenuza/ficha-del-area-protegida) · [IGN](https://www.ign.gob.ar/NuestrasActividades/Geografia/DatosArgentina/ParquesNacionales2) · [Sitio Ramsar](https://www.argentina.gob.ar/ambiente/agua/humedales/sitiosramsar/marchiquita)

Los anexos de Córdoba asignan 158.142 ha a Río Seco en el conjunto nacional, equivalentes a 23,91 % del agregado. La cabecera de SIB muestra solo San Justo y Tulumba. La ley también distingue la cesión de dominio y jurisdicción ambiental para el parque de la cesión de jurisdicción ambiental para la reserva. [SIB](https://sib.gob.ar/areas-protegidas/parque-nacional-ansenuza) · [Anexos de la Ley 10.775](https://legislaturacba.gob.ar/wp-content/uploads/2021/08/Anexos-I-y-II-LEY-10.775-DESCRIPCI%C3%93N-DE-POL%C3%8DGONOS-DEL-PARQUE-NACIONAL-Y-RESERVA-NACIONAL-ANSENUZA.pdf#page=3)

### Cruz del Eje

El Censo 2022 definitivo da **67.112 habitantes** para el departamento. Los **69.214** corresponden al total provisional y los **68.592** a la estimación al 1 de julio de 2022. El indicador de agua usa el universo de **64.748 personas en viviendas particulares** y el numerador **59.581**, lo que da **92,02 %**. Si se usa el total departamental, se publica 88,78 %, una diferencia de 3,24 puntos porcentuales. El cuadro distingue agua por red pública (59.581) y agua por cañería dentro de la vivienda (58.326). [Provisionales](https://www.indec.gob.ar/ftp/cuadros/poblacion/cnphv2022_resultados_provisionales.pdf#page=20) · [Censo definitivo](https://www.indec.gob.ar/ftp/cuadros/poblacion/censo2022_indicadores_demograficos.pdf#page=37) · [Condiciones habitacionales](https://biblioteca.indec.gob.ar/bases/minde/1c2022_4.pdf#page=30) · [Estimaciones](https://censo.gob.ar/wp-content/uploads/2026/02/Estimaciones_poblacion_-departamento_y_sexo_2022-2035.pdf#page=30)

Verifiqué directamente la fila 240 del cuadro oficial por gobiernos locales. El gobierno local 140182 suma 37.001 personas, de las cuales 34.759 están en viviendas particulares. La capa vectorial 2022 identifica la localidad censal de la cabecera con código 14028050. Comparte el aglomerado 0096 con El Brete, Las Playas y Media Naranja, localidades de otros gobiernos locales. La capa declara EPSG:22174. Estos niveles necesitan llaves distintas para publicar el indicador territorial. [Planilla oficial de INDEC](https://censo.gob.ar/wp-content/uploads/2024/07/c2022_cordoba_gobierno_local_c1.xlsx) · [Catálogo y GeoJSON](https://cbadatos.com.ar/dataset/departamento-cruz-del-eje-mapas-capas-y-tablas)

### Matanza–Riachuelo

La ficha institucional de ACUMAR publica **2.047 km²**, **64 km** para el cauce principal y **4.703.058 personas** del Censo 2022. Al dividir los dos valores de esa ficha se obtiene una razón descriptiva de **2.297,54 hab/km²**, sujeta al alcance de las cifras publicadas. El plan de drenaje usa **2.238 km²** y un recorrido mayor de unos **70 km**. EISAR declara **2.003,33 km²** y longitud máxima de la cuenca de unos **72 km**. El Centro Documental informa **unos 2.200 km² y 6 millones de habitantes** y su página enuncia 14 municipios, aunque enumera 12. Morón y Presidente Perón figuran en la lista institucional y faltan en la documental. Los metadatos consultados son insuficientes para homologar todas las superficies y universos poblacionales. [Ficha institucional](https://www.acumar.gob.ar/institucional/que-es-acumar/caracteristica-de-la-cuenca/) · [Plan de drenaje](https://www.acumar.gob.ar/wp-content/uploads/2016/12/Plan-Drenaje-Pluvial.pdf#page=12) · [EISAR](https://www.acumar.gob.ar/wp-content/uploads/2016/12/EISAR-21-24.pdf#page=180) · [Centro Documental](https://centrodocumental.acumar.gob.ar/la-cuenca)

Verifiqué los dos archivos del Monitor PISA descargados de su visor. El límite hidrográfico da **2.005,239 km²**, y el jurisdiccional **4.592,462 km²** tras unir 15 polígonos. Su intersección es **2.005,140 km²**. **2.587,322 km²** figuran solo en el perímetro jurisdiccional, un **56,34 %** de esa capa. El límite hidrográfico publicado como archivo difiere **41,76 km²** de la cifra textual de 2.047 km². Esta prueba confirma la incompatibilidad de usar los nombres de las capas como si designaran el mismo denominador. La pequeña diferencia hidrográfica que queda fuera del otro perímetro depende de las geometrías capturadas y no acredita por sí sola una exclusión administrativa. [Visor PISA](https://monitorpisa.acumar.gob.ar/mapa/) · [KML hidrográfico](https://monitorpisa.acumar.gob.ar/wp-content/uploads/2024/05/00-cuenca_matanza_riachuelo.kml) · [KMZ jurisdiccional](https://monitorpisa.acumar.gob.ar/wp-content/uploads/2024/05/01-limite_jurisdiccional.kmz) · Cálculo y método

## Cómo se comparó

Se prepararon tres encargos, dos sesiones nuevas por caso y condición, con Codex CLI 0.149.1 y gpt-6.2-sol configurado. El catálogo verificó **cero skills habilitadas** en el control y **solo geo-cono** en el brazo explícito. Cada par recibió los mismos extractos públicos y medidas comprobadas. El lector metodológico solo podía devolver archivos verificados de geo-cono en su brazo. Las sesiones respondieron sobre el dossier, con un límite común de 100 segundos en el ensayo principal. Condiciones, rúbrica, tiempos, lecturas y respuestas quedan guardados aparte.

Se puntuaron la decisión, el uso de evidencia y los hallazgos adicionales por separado. La comparación atribuye una ventaja repetible en un caso si una misma observación útil aparece en las dos sesiones de una condición y falta en las dos de la otra. Una observación inferida del dossier puede ser nueva para la tarea. Un valor ya presente, una hipótesis sin corroboración y un detalle que aparece una sola vez proporcionan evidencias diferentes. Los anexos incluyen los cálculos independientes. Las compilaciones preliminares con problemas de herramientas y un control que abrió Observatory Intelligence quedan fuera de la comparación aislada.

Consignas y dossier · Rúbrica · Catálogo verificado · Respuestas y telemetría · Inventario de evaluación del proyecto

---

[Mapa](../MAPA.md) · doc.ce1d69c63adb9b
