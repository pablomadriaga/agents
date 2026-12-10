# CRS y contrato geométrico

[Cálculo geoespacial](../../../../vigente/references/geometria.md)


Registrá el CRS fuente y el normalizado, el orden declarado de ejes, unidades, tipo, dimensionalidad, escala o precisión conocida, geometría original y operación de transformación. Si importan datum dinámico, elevaciones o precisión fina, registrá realización, época, referencia vertical y recursos de transformación. Comprobá coordenadas con un punto conocido y deliberadamente asimétrico.

- En GeoSPARQL WKT la tupla usa los ejes del SRS. Sin IRI, el estándar asigna CRS84. Por ejemplo, los dos literales siguientes describen el mismo punto ideal en la convención normativa. Probá su equivalencia en el motor concreto antes de aceptar EPSG:4326 con orden formal.
- GeoJSON RFC 7946 codifica primeras coordenadas longitud y latitud en grados, en WGS 84. Revisá el contrato de cada interfaz y su convención de bbox. Verificá que la transformación realmente intercambie o reproyecte cuando corresponda.
- Asignar un SRID declara qué significan números existentes. Transformar cambia las coordenadas. Conservá el original si debés reparar o reproyectar y registrá la operación, motor, recursos y pérdida de precisión cuando importe.
- La validación topológica puede ser bidimensional. Revisá Z, cruces elevados, huecos interiores y geometrías multipartes con controles acordes a la pregunta.

```turtle
@prefix geo: <http://www.opengis.net/ont/geosparql#> .
<urn:geo-cono:control> geo:asWKT
    "<http://www.opengis.net/def/crs/OGC/1.3/CRS84> POINT(-64 -30)"^^geo:wktLiteral ,
    "<http://www.opengis.net/def/crs/EPSG/0/4326> POINT(-30 -64)"^^geo:wktLiteral .
```

Fuentes [GeoSPARQL 1.1, §10.8](https://docs.ogc.org/is/22-047r1/22-047r1.html) · [PROJ FAQ](https://proj.org/en/stable/faq.html) · [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) · [PostGIS ST_Transform](https://postgis.net/docs/ST_Transform.html).

---

[Mapa](../../../../MAPA.md) · doc.c4df93a087ea95
