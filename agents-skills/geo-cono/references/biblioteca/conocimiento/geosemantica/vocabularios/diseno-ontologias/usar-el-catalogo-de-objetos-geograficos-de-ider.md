# Usar el Catálogo de Objetos Geográficos de IDERA

[Diseñar y verificar ontologías geoespaciales](../../../../../vigente/references/diseno-ontologias.md)


La [documentación de Luis Reynoso](https://opendata.fi.uncoma.edu.ar/IDERA/ontologia_COG-IDERA.html) presenta la representación del COG de IDERA **V2.2**. El [RDF publicado](https://cdg-idera.github.io/ontologias/catalogo-objetos/catalogo-idera.ttl) declara `owl:versionInfo "2.2"`. El catálogo conserva su organización y códigos y publica componentes implementables para datos de instancia. El [repositorio del grupo CDG‑IDERA](https://github.com/cdg-idera/ontologias) enlaza documentación, formas y ejemplos.

- **Distinguí los recursos del catálogo de las clases para instancias.** En el ejemplo documentado, la entrada `…/og/110101` se vincula mediante `idera:defineClaseImplementable` a `…/feature/110101`. El recorrido organizativo por clase, subclase, objeto, atributo y dominio se representa con propiedades del catálogo. Consultá ese recorrido y la jerarquía OWL como relaciones distintas.
- **Alineá los campos de la capa.** Usá las propiedades implementables cuando resulten adecuadas o conservá nombres locales y registrá `idera:correspondeAtributo` conforme al modelo publicado. Confirmá tipo de dato, dominio, geometría y revisión. Una coincidencia de rótulo queda sujeta a la definición y al esquema del publicador.
- **Verificá IRI y revisión.** La página navegable puede usar una URL con barra final. Copiá el IRI exacto que aparece en el RDF para generar triples o consultas. Guardá `owl:versionIRI`, captura y evidencia del mapeo. [Ejemplos del COG](https://github.com/cdg-idera/ontologias/tree/main/catalogo-objetos/ejemplos) · [Documentación navegable](https://cdg-idera.github.io/ontologias/catalogo-objetos/docs/).

---

[Mapa](../../../../../MAPA.md) · doc.c0234dde626ff2
