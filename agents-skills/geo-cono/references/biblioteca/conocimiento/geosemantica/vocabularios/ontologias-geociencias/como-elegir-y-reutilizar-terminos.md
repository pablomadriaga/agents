# Cómo elegir y reutilizar términos

[Ontologías y vocabularios para geociencias](../../../../../vigente/references/ontologias-geociencias.md)


1. Para cada pregunta decidí qué requiere una definición formal, qué requiere un código controlado y qué solo necesita un enlace de descubrimiento. Seleccioná recursos que cubran ese papel.
2. Abrí la definición oficial del término y su versión. Registrá IRI exacta, esquema, etiqueta original, traducción si se usa, licencia y alcance. Usá la IRI publicada para identificar el término aunque la página HTML redirija. Preservá el código y texto de origen.
3. Registrá si usás el término, enlazás documentación o importás axiomas. En RDF, una referencia bibliográfica o un enlace temático deja identificada una fuente. `owl:imports` puede cambiar los axiomas disponibles al razonador. Probá ese efecto y fijá las versiones si la pregunta depende de él.
4. Contrastá el mapeo con positivos, negativos y casos ambiguos. Revisá reemplazos, términos obsoletos, aliases y cambios de alcance en cada revisión. Si el término cubre solo una parte del significado local, conservá el vínculo como parcial o candidato.
5. Guardá la definición del método, el dato original y el resultado derivado en lugares identificables. La consulta debe permitir recuperar qué parte de la respuesta procede del dato, el mapeo, la regla o el motor de cálculo. [Diseño y verificación de ontologías](../../../../../vigente/references/diseno-ontologias.md).

---

[Mapa](../../../../../MAPA.md) · doc.cdcdd20d42c485
