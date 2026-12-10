# Ridgecrest · transferencia

Cálculo reproducido con el instrumento conservado en esta biblioteca y la captura inmutable del proyecto. Caja inclusiva oeste, sur, este, norte [-118.0, 35.5, -117.2, 36.4]. Tiempo UTC con inicio incluido y fin excluido. Umbral inclusivo sobre magnitud preferida. El control simula el filtro de tipo mw. La candidata conserva todos los tipos publicados. Una diferencia de membresía identifica un efecto del filtro sobre esta captura. Para atribuir un cambio físico se necesita otra evidencia.

[Consulta de procedencia de USGS ComCat](https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2019-07-07T00%3A00%3A00&endtime=2019-07-13T00%3A00%3A00&minlatitude=35.2&maxlatitude=36.5&minlongitude=-118.4&maxlongitude=-117.0&minmagnitude=3&eventtype=earthquake&orderby=time-asc). Repetir la consulta hoy podría devolver otra edición. Los punteros JSON se refieren exclusivamente al original con la huella indicada.

Captura SHA-256 75f9cf6aa0c0afc417e8e9468f18ad15cf9a75652d9e096eb50c602e9c6a9653. Plan SHA-256 15ef37db5f0e681c165c9696ded477dcaa93dbb55cdf557b48d253001533ceaf.

| Inicio UTC | Fin UTC | Umbral | Control | Candidata | Miembros y campos de la vista |
|---|---|---:|---:|---:|---|
| 2019-07-08T00:00:00Z | 2019-07-10T00:00:00Z | 3.4 | 12 | 20 | Recalcular por diferencia verificada |
| 2019-07-08T00:00:00Z | 2019-07-10T00:00:00Z | 4.2 | 0 | 0 | Conservar por paridad comprobada |
| 2019-07-10T00:00:00Z | 2019-07-12T00:00:00Z | 3.4 | 31 | 40 | Recalcular por diferencia verificada |
| 2019-07-10T00:00:00Z | 2019-07-12T00:00:00Z | 4.2 | 3 | 3 | Conservar por paridad comprobada |

Las huellas siguientes usan IDs ordenados lexicográficamente, en UTF-8 con LF después de cada ID. El recibo del laboratorio conserva ambas listas completas y el plan. Para reproducir desde cero solicitá los bytes con la huella indicada. Esta distribución conserva el resultado y los localizadores. La captura y las consignas quedan en custodia separada.

## early · umbral 3.4

Control · SHA-256 60c5dd201c04ec65348ea76621e1b285f3c6154da7997e0529decd37a68785b6

Candidata · SHA-256 6ca0c5226a587dd14641164fe6621bde8832773e06eca39f8ee0f19c1549dbae

Altas contra el control, ordenadas por posición en el original.

| Puntero JSON | ID | Magnitud | Tipo |
|---|---|---:|---|
| /features/63 | ci37264764 | 3.5 | ml |
| /features/69 | ci38483591 | 3.49 | ml |
| /features/72 | ci38484231 | 3.56 | ml |
| /features/73 | ci38484311 | 3.55 | ml |
| /features/77 | ci38486591 | 3.47 | mlr |
| /features/83 | ci38488767 | 3.48 | ml |
| /features/106 | ci38502215 | 3.42 | ml |
| /features/110 | ci38505679 | 3.43 | ml |

## early · umbral 4.2

Control · SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Candidata · SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

Sin altas, bajas ni revisiones en la comparación de esta vista.

## late · umbral 3.4

Control · SHA-256 d1b05d0661b3ddf9ec5c9498163e49e2b89d8a4c596e07b683eda69ed8f0a9d9

Candidata · SHA-256 3e77172af7dc7c3cb8d321d71328f5a6d987e0d8af9d2d82966be521b3ae7deb

Altas contra el control, ordenadas por posición en el original.

| Puntero JSON | ID | Magnitud | Tipo |
|---|---|---:|---|
| /features/115 | ci38511719 | 3.61 | mlr |
| /features/121 | ci38516463 | 3.45 | ml |
| /features/126 | ci38518087 | 3.43 | ml |
| /features/132 | ci38519951 | 3.49 | ml |
| /features/136 | ci37265572 | 3.51 | ml |
| /features/142 | ci37265580 | 3.66 | mlr |
| /features/149 | ci38525247 | 3.45 | ml |
| /features/162 | ci38530495 | 3.44 | ml |
| /features/178 | ci38539031 | 3.46 | ml |

## late · umbral 4.2

Control · SHA-256 f1c75f9ea95dbcec4341132522352cd600940ce42e3dd9617ed0b0950782094f

Candidata · SHA-256 f1c75f9ea95dbcec4341132522352cd600940ce42e3dd9617ed0b0950782094f

Sin altas, bajas ni revisiones en la comparación de esta vista.

[Contrastar alcances](../replay-ridgecrest.md)
