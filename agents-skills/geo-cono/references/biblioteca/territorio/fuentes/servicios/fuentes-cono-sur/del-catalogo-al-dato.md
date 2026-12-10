# Del catálogo al dato

[Fuentes del Cono Sur](../../../../../vigente/references/fuentes-cono-sur.md)


Registrá tres referencias enlazadas.

| Referencia | Datos mínimos |
| --- | --- |
| Registro de catálogo | ID, organismo, título, propósito, clasificación, cobertura espacial/temporal, revisión del registro, licencia, restricciones y enlace a distribuciones |
| Distribución o capa original | Identificador y URL de fuente, colección, protocolo, granularidad, tipo geométrico, CRS y ejes declarados, revisión publicada, instante de captura, filtro y huella si hay copia |
| Capa o versión normalizada | ID y versión, entradas, transformaciones, CRS y ejes efectivos, aptitud por uso, limitaciones, recuentos, pérdidas y prueba reproducible |

Identificá la entidad oficial que publica, el operador del portal y el repositorio de datos. Registrar una distribución en el catálogo acredita que fue anunciada. La aptitud se verifica en el dato, la documentación y una muestra. OGC API Records sirve al descubrimiento, OGC API Features al acceso a entidades, WMS a representaciones cartográficas, WFS al acceso vectorial y STAC al catálogo de activos espaciotemporales. Comprobá las capacidades, filtros, paginación, CRS de intercambio y propiedades de cada servicio. DCAT describe datasets, servicios y distribuciones. Si un WMS ofrece `GetFeatureInfo`, verificá su alcance antes de usarlo como fuente de geometría o atributos.

Consultá el [Perfil de Metadatos IDERA](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) aplicable al recurso. Para elegir entre visualización, teselas, entidades, coberturas y registros, usá la [matriz de servicios y pruebas](../directorio-fuentes/servicios-geoespaciales-ogc.md).

Si hay varios publicadores, registrá custodio del dato, editor de metadatos y operador del agregador por separado. Probá qué puede seguir respondiendo el catálogo cuando una distribución local está caída. [Red de geoportales de Ucrania](../../autoridades/desarrollos-internacionales/donde-buscar-una-practica.md#ucrania).

---

[Mapa](../../../../../MAPA.md) · doc.95d20bf8fb257d
