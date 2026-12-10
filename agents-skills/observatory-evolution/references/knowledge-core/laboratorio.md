# Laboratorio reproducible

[Mapa de la biblioteca](../MAPA.md) · [Adquisición](observacion.md) · [Cambios e impacto](impacto.md)

El [laboratorio de Python](scripts/lab.py) opera por demanda sobre CSV delimitado por coma, UTF-8 o UTF-8 con BOM, encabezados únicos y claves no vacías. Requiere Python 3.11 o posterior y no añade dependencias. El almacenamiento SQLite conserva bytes por hash y un historial de observaciones. Ejecutá los ejemplos desde `knowledge-core/`, en un entorno de trabajo con escritura sobre el archivo SQLite. Usá rutas absolutas si ejecutás el script desde otro lugar. Reemplazá los nombres de archivo, rutas y campos de la sintaxis por los de tu propio corte.

## Capturar y decidir

```shell
python scripts/lab.py observe --store piloto.sqlite --source comercio --file ENTRADA.csv --key id --partition sector
python scripts/lab.py observe --store piloto.sqlite --source comercio-web --url https://example.org/export.csv --key id --partition sector
```

Sustituí la ruta o URL de ejemplo por una fuente de CSV bajo un contrato conocido. Cada `--source` queda vinculada al tipo, ubicación, clave y columna de partición iniciales. El recibo JSON contiene estado, acción, bytes recibidos, captura candidata, captura activa y diferencias si la adquisición fue válida. `accepted` significa que el laboratorio aceptó el insumo. Una diferencia de bytes con valores iguales se puede preservar con acción `no_actuar`. `review` indica cambio de esquema o pérdida de cobertura pendiente. Para aceptar bajas, verificá el inventario o la autoridad de la fuente y usá `--confirm-removals SHA_REVISADO`. La confirmación queda ligada al candidato y a la base con la que se revisó. Para un nuevo esquema, evaluá el corte y creá un contrato versionado.

HTTP conserva validadores de la última captura aceptada para la URL exacta. El lector requiere una respuesta `200` delimitada por `Content-Length` o mediante transferencia `chunked` y observa redirecciones como señales de revisión del origen. `not_modified` registra el `304` y cero bytes en el cuerpo. `--force-full` prueba una reconciliación completa. Una interrupción o archivo ausente da `unavailable`, sin avanzar el estado aceptado. Los contenidos inválidos capturados quedan archivados y el recibo indica por qué quedaron fuera del estado vigente. La comprobación de integridad local se realiza al recuperar bytes por digest. Revisá `status` y `action` del recibo al encadenar comandos. El código de salida `2` indica error de invocación o de la operación solicitada.

## Evaluar impacto y reconstruir

El grafo JSON mapea cada nodo a sus dependencias directas de entrada, indicando los campos consumidos o `null` si se desconoce ese alcance. Guardá el ejemplo siguiente en `grafo.json`.

```json
{
  "dataset": {},
  "ventas": {"dataset": ["amount"]},
  "red": {"dataset": ["sector"]},
  "informe": {"ventas": null},
  "mapa": {"red": null}
}
```

```shell
python scripts/lab.py impact --graph grafo.json --root dataset --field amount
python scripts/lab.py replay --store piloto.sqlite --capture SHA_ACEPTADO --group sector --value amount --only comercio
```

`impact` calcula impacto potencial. Si cambia el universo de registros, la estructura o un aspecto que los campos declarados no cubren, omití `--field` para recorrer todo el alcance. El filtro por campo solo restringe las dependencias directas de la raíz. `replay` calcula recuentos y sumas decimales desde los bytes guardados sin leer el origen. Se puede repetir `--only` para elegir grupos. Una partición pedida que desapareció devuelve `null` para que la eliminación pueda aplicarse a la salida previa. Validá el resultado parcial frente a una ejecución sin `--only` antes de usar una política de recálculo selectivo.

## Explorar y contrastar

```shell
python scripts/lab.py discover --store piloto.sqlite --capture SHA_EXPLORADO --group sector --value amount
python scripts/lab.py confirm --store piloto.sqlite --explored SHA_EXPLORADO --capture SHA_RESERVADO --group sector --value amount --higher A --lower B --min-gap 6
```

`discover` propone una diferencia descriptiva entre la mayor y la menor media observadas. `confirm` verifica una dirección y un umbral definidos previamente en una captura distinta. Ambos comandos requieren capturas conservadas y aceptadas. Para generalizar, verificá que los cortes sean realmente comparables e independientes para el diseño, definí una unidad de análisis y aplicá las pruebas apropiadas. [Procedimiento de descubrimiento](descubrimiento.md)

El laboratorio limita el cuerpo a 16 MiB, registra observaciones de una en una y realiza lecturas completas del CSV candidato. El recálculo selectivo conserva los grupos requeridos y todavía recorre la captura. Las estrategias de watchers permanentes, CDC, scraping dinámico, ejecuciones distribuidas, IVM general y publicación necesitan un runtime y pruebas acordes. [Mapa de la biblioteca](../MAPA.md)

## Decisiones relacionadas

- [Historial incremental local, remoto y CDC](../biblioteca/ingenieria-de-datos/historia/diario.md)

---

[Mapa](../MAPA.md) · doc.ba3d62780eafc3
