# Rutas y accesibilidad

[Cálculo geoespacial](../../../../vigente/references/geometria.md)


Para interiores, agregá piso o referencia vertical, espacios y transiciones con el tipo y estado de cada acceso. En un fixture de dos pisos superpuestos solo deben conectar las escaleras, ascensores o pasajes registrados. Cuando un producto use geometría urbana 3D, declarale nivel de detalle, referencia vertical y revisión. Comprobá conservación de IDs y semántica entre el dataset y sus derivados de visualización. [IndoorGML](../../fuentes/autoridades/desarrollos-internacionales/donde-buscar-una-practica.md#corea-del-sur) · [PLATEAU](../../fuentes/autoridades/desarrollos-internacionales/donde-buscar-una-practica.md#japón).

1. Versioná la red. Cada tramo conserva ID, geometría, nodos origen y destino, sentido acreditado, modo, restricciones, intervalo de validez, costo y unidad. La unión lógica entre aristas exige una intersección a nivel, conexión topológica u otro dato acreditado.
2. Anclá origen y destino a accesos representativos. Conservá ubicación original, ubicación anclada, tramo elegido, tolerancia y motivo. Probá ramas paralelas, cruces a distinto nivel y anclajes fuera de cobertura. Tratá aristas desconocidas con una política explícita según la pregunta.
3. Ejecutá el algoritmo de red y devolvé secuencia, sentido, costo, km o tiempo, revisiones y método. Diferenciá ruta cartográfica, acceso confirmado, acceso indeterminado y ausencia de ruta en la red bajo las restricciones evaluadas. El último estado depende de cobertura suficiente para esa afirmación.
4. En cierres, inundaciones y accesos sensibles, verificá fecha, evidencia y jurisdicción para los tramos decisivos. Registrá alternativas solo cuando su cobertura y estado las sostengan. Conservá evidencia de campo o del organismo cuando sea el fundamento de una confirmación.

---

[Mapa](../../../../MAPA.md) · doc.b2bd2b93bcf9e4
