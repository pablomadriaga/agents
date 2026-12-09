# Fuentes del Cono Sur

[Volver a geo-cono](../SKILL.md) · [Directorio de fuentes y geoservicios](directorio-fuentes.md) · [Bibliografía regional](bibliografia.md#cono-sur)

## Índice

- [Del catálogo al dato](#del-catálogo-al-dato)
- [Argentina y el contexto local](#argentina-y-el-contexto-local)
- [Capas de países vecinos](#capas-de-países-vecinos)
- [Comparaciones defendibles](#comparaciones-defendibles)

## Del catálogo al dato

Registrá tres referencias enlazadas.

| Referencia | Datos mínimos |
| --- | --- |
| Registro de catálogo | ID, organismo, título, propósito, clasificación, cobertura espacial/temporal, revisión del registro, licencia, restricciones y enlace a distribuciones |
| Distribución o capa original | Identificador y URL de fuente, colección, protocolo, granularidad, tipo geométrico, CRS y ejes declarados, revisión publicada, instante de captura, filtro y huella si hay copia |
| Capa o versión normalizada | ID y versión, entradas, transformaciones, CRS y ejes efectivos, aptitud por uso, limitaciones, recuentos, pérdidas y prueba reproducible |

Identificá la entidad oficial que publica, el operador del portal y el repositorio de datos. Registrar una distribución en el catálogo acredita que fue anunciada. La aptitud se verifica en el dato, la documentación y una muestra. OGC API Records sirve al descubrimiento, OGC API Features al acceso a entidades, WMS a representaciones cartográficas, WFS al acceso vectorial y STAC al catálogo de activos espaciotemporales. Comprobá las capacidades, filtros, paginación, CRS de intercambio y propiedades de cada servicio. DCAT describe datasets, servicios y distribuciones. Si un WMS ofrece `GetFeatureInfo`, verificá su alcance antes de usarlo como fuente de geometría o atributos.

Consultá el [Perfil de Metadatos IDERA](https://www.idera.gob.ar/index.php/recursos/perfil-de-metadatos) aplicable al recurso. Para elegir entre visualización, teselas, entidades, coberturas y registros, usá la [matriz de servicios y pruebas](directorio-fuentes.md#servicios-geoespaciales-ogc).

Si hay varios publicadores, registrá custodio del dato, editor de metadatos y operador del agregador por separado. Probá qué puede seguir respondiendo el catálogo cuando una distribución local está caída. [Red de geoportales de Ucrania](desarrollos-internacionales.md#ucrania).

## Argentina y el contexto local

| Iniciativa | Uso concreto | Control de aceptación |
| --- | --- | --- |
| IDERA y su catálogo de objetos | Seleccionar definición, atributos, dominio y familia de objeto y descubrir metadatos y productores | Citar versión de ficha y grado de correspondencia entre objeto local y estándar. Documentar extensiones y términos ambiguos |
| IGN Capas SIG y marco POSGAR | Cartografía nacional y referencia geodésica documentada | Revisar tema, escala, actualización, fuente y sistema exacto por capa. Conservar escala y época cuando afecten a comparaciones |
| Georef | Normalización territorial, localidades, unidades y direcciones según endpoint | Guardar ID, tipo, versión o fecha y fuente de origen. Verificar límites, vigencia y alcance en la publicación competente |
| IDECOR | Capas, mapas y geoservicios provinciales | Revisar tema, producto, escala, período de referencia y condiciones de uso de la capa. No inferir derechos, titularidad o acceso de la vista cartográfica |
| INDEC y Redatam | Censos, bases y encuestas según universo y geografía | Verificar edición, definiciones, geografía, denominador, cobertura representativa y cambio de límites |
| Organismo sectorial competente | Estado vial, infraestructura, agua, escuela, salud u obra | Validar qué atribución se acredita, instrumento y fecha del hecho. Un inventario geográfico puede localizar una obra sin certificar avance |

Si trabajás en un proyecto con conectores, revisá su contrato y fixtures antes de agregar una API. Abrí preguntas con el identificador local cuando exista. En el Observatorio, conservá la separación entre interfaces HTTP, casos de uso, cálculo y acceso a fuentes.

Consultá las [APIs y geoservicios argentinos](apis-argentinas.md) para distinguir autenticación, catálogo, descarga, estaciones, observaciones y geoservicios por organismo. Antes de vincular registros, validá el [contrato técnico y semántico](interoperabilidad.md).

## Capas de países vecinos

Tratálas como puntos de descubrimiento y verificá la autoridad de cada capa. [IDE Chile](https://www.ide.cl/) · [INDE Brasil](https://inde.gov.br/) · [Geoservicios IDE Uruguay](https://www.gub.uy/infraestructura-datos-espaciales/geoservicios-ide-uruguay) · [Directorio regional de CEPAL](https://geo.cepal.org/cepalgeo/national_sdi/?country=BRA&lang=es). Si el ámbito incluye Paraguay, Bolivia u otro territorio, localizá y contrastá el organismo oficial competente para la variable y fecha. En un cruce de fronteras, conservá IDs, jerarquías nacionales, versiones y criterios de representación de cada publicador. Si discrepan representaciones de un límite, mostrá su alcance y atribución sin equiparar una diferencia de geometría con un cambio jurídico.

SIRGAS da un marco regional que requiere leer la realización, época y convención de cada producto. Para cruzar capas de distintos países, comprobá transformación, escala, resolución y tolerancia con puntos de control locales. [SIRGAS](https://www.sirgas.org/en/sirgas-definition/) · [IBGE, transición a SIRGAS](https://www.ibge.gov.br/en/geosciences/geodetic-positioning/sirgas-en/19191-geodetic-reference-system-change-project.html) · [IGN, POSGAR 07](https://www.ign.gob.ar/NuestrasActividades/Geodesia/Posgar07?page=0%2C0%2C1).

## Comparaciones defendibles

- Para series históricas, fijá universo, unidad, denominador, geografía, fecha y comparabilidad de la definición. Si cambian límites, conservá las geometrías de ambas ediciones y la tabla de correspondencia con método y error. Evitá la interpolación si la distribución subyacente es desconocida.
- La EPH tiene cobertura de aglomerados documentada según operativo. Antes de atribuir una estimación a un departamento, verificá el alcance muestral y que el indicador sea comparable con su fuente. El censo mide su propio universo y período. [Bases y cobertura del INDEC](https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos-3).
- Alineá granularidad antes de unir. Un dato departamental puede contextualizar una escuela. Asignarlo como valor de esa escuela exige una medición o una estimación defendible. Mostrá la granularidad en cada respuesta.
- Para dos organismos que difieren, compará objeto, cobertura, fecha, definición y autoridad temática. Si ambas observaciones son válidas dentro de su alcance, preservalas con los respectivos calificadores. Si el caso sigue abierto, documentá qué dato permitiría resolverlo.
