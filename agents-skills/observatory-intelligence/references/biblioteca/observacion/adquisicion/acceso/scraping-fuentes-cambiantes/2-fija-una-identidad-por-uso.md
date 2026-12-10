# 2. Fijá una identidad por uso

[Scraping de fuentes públicas cambiantes](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md)


Usá tres claves con responsabilidades precisas. **Petición** identifica el objetivo HTTP y la variante de adquisición que permite reutilizar un validador o evitar una segunda descarga en el mismo corte. **Artefacto** identifica los bytes que efectivamente preservaste. **Entidad** identifica el objeto observado a través de representaciones y versiones. Una huella compartida permite preservar un solo cuerpo y mantener todos los vínculos de procedencia.

Para la clave de petición, resolvé referencias relativas con el parser correspondiente y conservá la URL original. Para HTTP podés normalizar mayúsculas del esquema y del host, puertos implícitos y codificación de caracteres no reservados dentro de las reglas aplicables. Conservá el orden y la multiplicidad de parámetros, los escapes reservados, las barras y la distinción entre consultas vacías y ausentes hasta verificar equivalencia. El fragmento queda fuera de la petición HTTP. Retenelo en un localizador de navegador si selecciona una vista pública o en un localizador de evidencia si identifica una sección. Registrá redirecciones, `rel=canonical` y enlaces declarados como relaciones observadas. Contrastá claves, filtros y contenido antes de consolidar alias. [RFC 3986, resolución y normalización](https://datatracker.ietf.org/doc/html/rfc3986#section-6) · [Relación canonical](https://datatracker.ietf.org/doc/html/rfc6596#section-3)

---

[Mapa](../../../../../MAPA.md) · doc.b597630e326694
