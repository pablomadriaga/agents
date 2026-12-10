# 4. Paginación con altas, retiros y reordenamientos

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Seguí primero el enlace publicado de continuación o el cursor opaco. Para enlaces HTTP `Link`, usá un parser de Web Linking y el contexto del enlace para resolver referencias. Aplicá los mismos filtros y el perfil de representación durante todo el recorrido. Si la API ofrece una vista fija, guardá su identificador con el cursor. Una clave de desempate estable completa el orden cuando varias filas tienen la misma fecha. Elasticsearch documenta una combinación concreta de `search_after` y punto en el tiempo. Verificá en cada API cuándo vence su cursor y qué consistencia ofrece. [Web Linking](https://datatracker.ietf.org/doc/html/rfc8288#section-3) · [Paginación en Zalando](https://opensource.zalando.com/restful-api-guidelines/#should-prefer-cursor-based-pagination-avoid-offset-based-pagination) · [Elasticsearch 8.19](https://www.elastic.co/guide/en/elasticsearch/reference/8.19/paginate-search-results.html)

Con páginas por desplazamiento sobre un listado vivo, altas o bajas antes de la posición actual pueden mover registros entre páginas. Deduplícalos por clave y medí solapamientos, progresión, repetición de páginas y primer y último identificador por página. Si hay filtros por fecha, acotá ventanas con un límite superior y repetí un solapamiento acorde a los retrasos observados. Si solo existe un listado vivo, releé los bordes y tramos faltantes y conciliá contra un inventario comparable. La deduplicación corrige repetidos y la recuperación de omisiones requiere una segunda observación o una exportación con cobertura conocida. Revisá también correcciones históricas fuera de la ventana. [Riesgos del desplazamiento en Zalando](https://opensource.zalando.com/restful-api-guidelines/#should-prefer-cursor-based-pagination-avoid-offset-based-pagination) · [Conciliación](../../../../ingenieria-de-datos/historia/monitoreo-incremental/senales-y-atribucion.md)

En cada página, almacená la huella o captura, el cursor de entrada, las claves únicas nuevas, duplicados, el cursor siguiente y el límite restante. Detectá ciclos por cursor y perfil de filtros. Un cursor repetido, una página sustitutiva o un límite agotado vuelve parcial el corte. Confirmá un retiro con declaración de la fuente o con ausencias persistentes en cortes comparables y una verificación puntual del registro. Definí por fuente cómo tratar cambios de clave, redirecciones y fichas temporalmente ausentes. Si un cursor vence sin posibilidad de reanudar con la misma vista, reiniciá desde una ventana durable y reconciliá históricos cercanos.

---

[Mapa](../../../../../MAPA.md) · doc.2793b930f9008e
