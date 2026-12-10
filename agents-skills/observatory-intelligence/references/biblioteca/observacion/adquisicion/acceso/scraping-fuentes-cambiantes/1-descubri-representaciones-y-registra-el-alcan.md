# 1. Descubrí representaciones y registrá el alcance

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


1. **Semillas.** Partí de entidades y períodos que pide la observación. Cargá la portada del productor, catálogos, índices por tema o período, descargas, feeds y semillas conocidas. Registrá quién publica, a qué población se refiere, las condiciones de acceso y reutilización y cómo llegaste a cada URL. En un catálogo DCAT distinguí dataset, distribución y servicio. `dcat:accessURL` puede llevar a una ficha o consulta y `dcat:downloadURL` apunta a una descarga. En CKAN, verificá qué filtros y límite del despliegue aplican a `package_search`. [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) · [CKAN 2.11](https://docs.ckan.org/en/2.11/api/#ckan.logic.action.get.package_search)
2. **Inventario por canal.** Guardá cada observación de listado con filtros, orden, fecha, páginas alcanzadas, estados terminales y procedencia de los enlaces. Separá fuentes primarias de los índices que sirven para descubrir sus localizadores. Recorré los sitemaps e índices publicados dentro del alcance. El protocolo admite hasta 50.000 entradas y 50 MiB sin comprimir por sitemap o índice. Usá `lastmod` para priorizar después de calibrarlo contra muestras de contenido. En un índice de sitemaps ese campo se refiere al archivo sitemap. Los sitemaps reflejan lo que el productor decidió enumerar. [Protocolo Sitemaps](https://www.sitemaps.org/protocol.html) · [Google sobre sitemaps y lastmod](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap?hl=en)
3. **Observación de lo reciente.** Guardá el identificador Atom y el momento observado. Inspeccioná si hay enlaces de archivo o paginación y si emite bajas explícitas. La ventana de un feed reciente puede expulsar entradas publicadas. Una fuente que implementa `at:deleted-entry` ofrece evidencia específica de retiro. Compará el horizonte del feed con el intervalo entre lecturas y buscá un archivo o índice para conciliación si la ventana queda corta. [Atom](https://datatracker.ietf.org/doc/html/rfc4287#section-4.2.6) · [Paginación y archivo de feeds](https://datatracker.ietf.org/doc/html/rfc5005) · [Bajas en Atom](https://datatracker.ietf.org/doc/html/rfc6721)
4. **Fuentes históricas y huecos.** Consultá índices como Common Crawl o un TimeMap Memento para recuperar localizadores y fechas de capturas disponibles. Registrá su procedencia, rango temporal y alcance. Para la cobertura actual usá observaciones del productor. Compará índices independientes por período, jurisdicción y tipo de documento. Abrí casos presentes en un solo canal y guardá qué explicación pudiste comprobar. [Common Crawl Index Server](https://index.commoncrawl.org/) · [Memento y TimeMap](https://datatracker.ietf.org/doc/html/rfc7089)

Aprobá una lista de orígenes y rutas públicas para el lector, incluidas las descargas en dominios delegados por el productor. Revisá alcance y políticas al seguir redirecciones o cargar dependencias de páginas. Aplicá `robots.txt` por origen y agente, identificá al cliente y respetá los límites publicados. El estándar define reglas para robots y la autorización surge de las condiciones de acceso y uso aplicables. Si la política queda inalcanzable por error de red o servidor, frená el recorrido de ese origen según el protocolo. Si aparece una restricción de acceso, detené esa ruta y registrá el estado. [RFC 9309](https://datatracker.ietf.org/doc/html/rfc9309#section-2.3.1.4)

### Qué guardar en el inventario

| Unidad | Datos mínimos | Qué permite reconstruir |
| --- | --- | --- |
| Fuente | Productor, alcance esperado, orígenes y canales aprobados, reglas de acceso, cobertura requerida y ventana de publicación. | Por qué se observa y qué población se espera ver. |
| Corte del inventario | Identificador, canal, inicio y fin UTC, filtros, orden, snapshot o cursor si existe, páginas vistas y motivo de terminación. | Qué listado se consultó y dónde se interrumpió. |
| Localizador observado | URL original, URL resuelta y final si hubo adquisición, enlace que la descubrió, relación observada, primer y último avistamiento. | Movimientos, alias y discrepancias entre canales. |
| Entidad | Clave estable del productor o clave compuesta validada, vínculos con localizadores y vigencia observada de cada vínculo. | Reemplazos en la misma URL y traslados entre URLs. |
| Captura y extracción | Método y variante, respuesta y huella con alcance explícito, fecha, lector y versión, fragmento o región de respaldo, salida y diagnósticos. | Cómo se obtuvo cada valor y si se puede reproducir. |

Guardá fecha declarada, fecha efectiva cuando la fuente la da y fecha de observación en columnas distintas. Abrí un caso de identidad cuando dos claves puedan corresponder a la misma entidad. Si la fuente carece de ID durable, documentá qué campos definen la clave provisional, cuándo colisiona y qué revisión confirma una fusión. Un inventario roto deja estados de cobertura indeterminada dentro de su ámbito y conserva la evidencia válida anterior.

---

[Mapa](../../../../../MAPA.md) · doc.b968ae1e1964c6
