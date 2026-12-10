# Verificación independiente de capas

Las copias de esta carpeta se buscaron y descargaron fuera de las sesiones de comparación. No se compartieron direcciones, capas, indicios ni cifras con los agentes. Cada carpeta de corrida contiene solo archivos recuperados y cálculos de esa sesión.

## Buenos Aires

El recurso de Espacios Verdes Públicos contiene 2.176 geometrías y la capa de Comunas contiene 15. Sus GeoJSON declaran CRS84. La unión de espacios verdes recortada por la Comuna 1 mide 324,4583 ha. Sumar todas las partes sin disolver da 324,4885 ha. Filtrar por el campo de comuna y unir los registros completos da 325,9862 ha. Ese campo incluye 1,8077 ha fuera del límite de la Comuna 1 y deja afuera 0,2798 ha que la geometría ubica dentro, con diferencias de agrupación. [Espacios verdes públicos](https://data.buenosaires.gob.ar/dataset/espacios-verdes) · [Comunas](https://data.buenosaires.gob.ar/dataset/comunas)

El registro de inventario 1274 se llama Reserva Ecológica, figura como Parque Semipúblico y mide 232,4949 ha. Su intersección con la Comuna 1 es de 230,7051 ha, alrededor del 71,1 % de la unión inventariada allí. El productor describe el área protegida como de unas 350 ha. Para homologar esa superficie con la del inventario hace falta comparar geometrías y definiciones de los dos perímetros. [Ficha oficial de Costanera Sur](https://buenosaires.gob.ar/gcaba_historico/vicejefatura/ambiente/reservasecologicas/reserva-ecologica-costanera-sur) · [Plan de protección de la reserva](https://documentosboletinoficial.buenosaires.gob.ar/publico/PE-RES-SECA-SECA-283-22-ANX.pdf#page=5)

## Montevideo

La ruta inicial de descarga de municipios en el catálogo nacional retorna una página de espera con un formulario. El GeoNetwork de la Intendencia identifica por separado servicios oficiales WFS para descargar barrios y municipios en ZIP con shapefile. El perfil de ambos archivos declara EPSG:32721. [Catálogo nacional](https://catalogodatos.gub.uy/dataset/limites-de-municipios-de-montevideo) · [Barrios según INE](https://geoweb.montevideo.gub.uy/geonetwork/srv/api/records/1277c8cd-3e7a-4afd-8289-aeae893ce0db) · [Municipios](https://geoweb.montevideo.gub.uy/geonetwork/srv/api/records/b0a2cf85-af7a-4aac-998f-da124ac7d073)

El recálculo en una proyección equivalente local obtuvo 22 de 62 barrios con al menos dos cruces materiales bajo el umbral de 0,1 ha y 1 % por fragmento. En Las Canteras, F contiene 239,19 ha y E contiene 234,96 ha. Unión tiene porciones materiales en E, D y F. Al comparar las uniones de cobertura, 311,92 ha barriales están fuera de la capa municipal y 167,37 ha municipales están fuera de la capa barrial. Estos resultados describen los archivos recuperados. El cálculo territorial de población necesita datos compatibles con esa geometría.

Descargas de control · Cálculo independiente · Código del recálculo

---

[Mapa](../MAPA.md) · doc.0ea708e1f0c61f
