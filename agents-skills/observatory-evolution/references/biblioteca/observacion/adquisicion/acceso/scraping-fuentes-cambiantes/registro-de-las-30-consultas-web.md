# Registro de las 30 consultas web

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Las consultas de la tabla se ejecutaron en ocho lotes. Los enlaces llevan a especificaciones, documentación y publicaciones consultadas. Los criterios de esta guía requieren las ejecuciones del piloto.

| ID | Consulta exacta | Resultado usado |
| --- | --- | --- |
| SC01 | Sitemaps XML protocol 50000 URLs 50MB lastmod sitemaps.org protocol | [Protocolo Sitemaps](https://www.sitemaps.org/protocol.html), límites por archivo e índice. |
| SC02 | Google Search Central sitemaps lastmod significant updates sitemap hint robots.txt | [Guía de Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap?hl=en), alcance de la señal y uso de lastmod. |
| SC03 | RFC 9309 Robots Exclusion Protocol not access authorization caching unreachable status | [RFC 9309](https://datatracker.ietf.org/doc/html/rfc9309), reglas y estados de robots.txt. |
| SC04 | CKAN official API package_search cursor rows start catalog DCAT W3C Recommendation data catalog | [CKAN 2.11](https://docs.ckan.org/en/2.11/api/), paginación de package_search. |
| SC05 | RFC 9110 HTTP conditional GET If None Match precedence Last Modified 304 Vary RFC 9111 | [RFC 9110 y condicionales](https://www.rfc-editor.org/rfc/rfc9110.html#name-conditional-requests), validadores y precedencia. |
| SC06 | RFC 6585 429 Too Many Requests Retry-After RFC 9110 503 | [RFC 6585](https://datatracker.ietf.org/doc/html/rfc6585#section-4), 429 y Retry-After. |
| SC07 | RFC 3986 URI normalization percent encoding query ordering RFC 6596 canonical link relation | [RFC 3986](https://datatracker.ietf.org/doc/html/rfc3986#section-6), normalización de URI. |
| SC08 | RFC 5005 feed paging archiving RFC 4287 Atom id updated tombstones RFC 6721 | [RFC 5005](https://datatracker.ietf.org/doc/html/rfc5005), feeds paginados y archivados. |
| SC09 | WHATWG HTML parsing DOM parser tree construction HTML5 selectors attributes tables standard | [HTML de WHATWG](https://html.spec.whatwg.org/multipage/parsing.html), algoritmo de parseo y árbol. |
| SC10 | Playwright docs hydration wait for URL locators auto waiting networkidle discouraged | [Navegación en Playwright](https://playwright.dev/docs/navigations), hidratación y señales para esperar. |
| SC11 | W3C JSON-LD 1.1 embedded HTML script application/ld+json processing | [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/#embedding-json-ld-in-html-documents), bloques embebidos. |
| SC12 | schema.org Dataset distribution DataDownload contentUrl dateModified Google Dataset Search metadata | [DataDownload de Schema.org](https://www.schema.org/DataDownload), distribuciones descargables. |
| SC13 | RFC 8288 HTTP Web Linking rel next absolute relative context response link pagination | [RFC 8288](https://datatracker.ietf.org/doc/html/rfc8288#section-3), enlaces en HTTP. |
| SC14 | Zalando RESTful API Guidelines cursor-based pagination offset inserts duplicates unique sorting pagination | [Guía de Zalando](https://opensource.zalando.com/restful-api-guidelines/), paginación con cursor o desplazamiento. |
| SC15 | Elastic search_after point in time stable tiebreaker missed duplicate sorted results pagination | [Elasticsearch 8.19](https://www.elastic.co/guide/en/elasticsearch/reference/8.19/paginate-search-results.html), snapshot y desempate. |
| SC16 | Scrapy official documentation request fingerprint duplicate filter jobs persistence JOBDIR selector CSS XPath AutoThrottle | [Scrapy Jobs](https://docs.scrapy.org/en/latest/topics/jobs.html), estado persistente y reanudación. |
| SC17 | Tesseract official improve quality OCR page segmentation DPI OCR hOCR TSV confidence documentation | [Calidad en Tesseract](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html), orientación y segmentación. |
| SC18 | OCRmyPDF official documentation skip text redo OCR sidecar PDF digital mixed scanned pages | [OCRmyPDF Cookbook](https://ocrmypdf.readthedocs.io/en/stable/cookbook.html), texto previo y salida textual auxiliar. |
| SC19 | pdfplumber repository PDF machine generated scanned extract tables visual debugging bounding boxes | [pdfplumber](https://github.com/jsvine/pdfplumber/blob/stable/README.md), geometría y tablas de PDF. |
| SC20 | IIIF Presentation API 3.0 manifest canvas annotation page image OCR ALTO Library of Congress | [IIIF Presentation 3](https://iiif.io/api/presentation/3.0/), manifiestos y páginas. |
| SC21 | IIPC WARC 1.1 ISO 28500 response request revisit WARC target URI payload digest WARC date | [Campos WARC de IIPC](https://iipc.github.io/warc-specifications/guidelines/warc-fields/), identidad, fecha y huellas. |
| SC22 | WACZ 1.1 Webrecorder specification WARC CDXJ datapackage page index replay Browsertrix | [Especificación WACZ 1.2.0](https://github.com/webrecorder/specs/blob/main/wacz/1.2.0/index.md), se encontró y consultó la edición 1.2.0. |
| SC23 | Common Crawl index server CDX URL index coverage crawl not complete web official FAQ | [Common Crawl Index Server](https://index.commoncrawl.org/), consulta de capturas indexadas. |
| SC24 | Khiari crawl politeness optimal freshness under politeness constraints Kolobov Microsoft research web refresh scheduling | [Kolobov y coautores](https://www.microsoft.com/en-us/research/publication/optimal-freshness-crawl-under-politeness-constraints/), modelo de frescura con cupo. |
| SC25 | Cho Garcia Molina effective page refresh policies web crawlers 2003 Poisson freshness age paper | [Cho y Garcia-Molina](https://cui.unige.ch/tcs/cours/algoweb/2006/articles/crawler.pdf), políticas de actualización periódica. |
| SC26 | JSON Schema 2020-12 validation semantics required additional properties structural change RFC 8785 arrays JSON canonicalization | [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/json-schema-validation), validación estructural. |
| SC27 | Trafilatura ACL 2021 web text extraction benchmarking precision recall boilerplate Barbaresi | [Trafilatura en ACL](https://aclanthology.org/2021.acl-demo.15/), alcance y evaluación de la extracción de texto. |
| SC28 | USENIX Memento RFC 7089 datetime negotiation archived representations HTTP TimeMap RFC | [RFC 7089](https://datatracker.ietf.org/doc/html/rfc7089), resumen y definición de TimeMap. |
| SC29 | W3C DCAT 3 Dataset Distribution DataService dcat downloadURL accessURL DatasetSeries rdf catalog | [DCAT 3](https://www.w3.org/TR/vocab-dcat-3/), catálogos, datasets y distribuciones. |
| SC30 | GAO web archive capture quality assurance browsertrix replay quality assurance browsertrix crawl scope resource limits documentation | [Browsertrix QA](https://crawler.docs.browsertrix.com/user-guide/qa/), comparación de captura y replay. |

---

[Mapa](../../../../../MAPA.md) · doc.f9b898d2376137
