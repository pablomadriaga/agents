# Elegir una fuente territorial y comprobar su contrato

Usá esta ficha para pasar de un portal, IDE o catálogo a un insumo apto para una pregunta territorial. Fijá tema, autoridad, jurisdicción, período, detalle, variables críticas y operación esperada.

## Procedimiento

1. Buscá por productor, jurisdicción y tema en el catálogo apropiado. Distinguí registro de catálogo, producto, distribución e instancia de servicio. Recuperá el identificador del registro, responsable, edición, fecha, escala, cobertura y licencia de la distribución concreta.
2. Acreditá la vía de acceso. En WMS o WMTS inspeccioná mapa, estilos y alcance. Para geometrías y atributos comprobá un WFS, OGC API Features, servicio de entidades o descarga. En WCS o archivos de cobertura verificá grilla, bandas, unidad y máscara. Una ficha de catálogo acredita descubrimiento. Un servicio anuncia capacidades. Una consulta de datos demuestra qué entregó bajo sus parámetros.
3. Con alcance autorizado, ejecutá una consulta pequeña sobre un objeto o zona conocida. Revisá versión, CRS y ejes, esquema, claves, atributos, límites, filtros, paginación y contenido recibido. Compará el recuento esperado con lo devuelto y repetí una página limítrofe si afecta la completitud. En series separá estación, serie y medición, con escala, unidad y estadístico.
4. Guardá productor, ID, URL exacta o localizador, licencia acreditada, fecha de acceso, parámetros, estado y huella del original que utilizaste. Para integrar otra capa, justificá la equivalencia de clase, edición temporal y granularidad. Registrá cuál de las dos fuentes acredita cada atributo.

## Control y resultado

Probá un objeto conocido y un recorte donde se espera ausencia. Una ficha que solo entrega imágenes queda como referencia visual para esa vía. Un 401 queda como acceso restringido. Un HTTP 200 con HTML cuando se pidió JSON merece verificar autenticación, error de aplicación o endpoint antes de interpretarlo. Clasificá cada insumo como apto, apto con límites o pendiente y documentá una causa concreta.

[Directorio](../../../../vigente/references/directorio-fuentes.md) · [APIs argentinas y pruebas registradas](../../../../vigente/references/apis-argentinas.md) · [Fuentes del Cono Sur](../../../../vigente/references/fuentes-cono-sur.md) · [Interoperabilidad](../../../../vigente/references/interoperabilidad.md)

## Fuentes y rutas relacionadas

[directorio-fuentes.md](../../../../vigente/references/directorio-fuentes.md) · [apis-argentinas.md](../../../../vigente/references/apis-argentinas.md) · [fuentes-cono-sur.md](../../../../vigente/references/fuentes-cono-sur.md) · [interoperabilidad.md](../../../../vigente/references/interoperabilidad.md)

## Decisiones relacionadas

- [Del visor a la capa reproducible](../servicio.md)
- [¿Quién puede respaldar este atributo?](autoridad.md)

---

[Mapa](../../../../MAPA.md) · geo.fuentes.contrato
