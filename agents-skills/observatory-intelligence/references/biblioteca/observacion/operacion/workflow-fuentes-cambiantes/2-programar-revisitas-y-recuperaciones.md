# 2. Programar revisitas y recuperaciones

[Workflow para observatorios de fuentes cambiantes](../../../../knowledge-core/reference/workflow-fuentes-cambiantes.md)


Aplicá **HTTP Semantics (RFC 9110)**, **HTTP GET condicional y respuesta 304** y **Retry-After y HTTP 429**. Usá **ChangeDetection.io** o **Firecrawl Change Tracking** donde una señal de diferencia web aporte valor. Combiná **bitácora de adquisición**, **censura por intervalo** y **conciliación de faltantes e inventario por estrato** para medir qué pudo observar el sistema, cuándo y con qué demora.

Calculá la carga por origen y por clase de lector. Despachá las fuentes vencidas por partición, con cuotas, concurrencia acotada y capacidad reservada para fuentes raras o publicaciones efímeras. Preferí señales del productor cuando estén disponibles y reconciliá periódicamente. Registrá indisponibilidad, acceso restringido, respuesta parcial o defectuosa y retorno como estados distintos. Ante un cambio de autenticación, resolvé el canal autorizado, registrá el hueco y reconciliá cobertura y vigencia del cursor al recuperar el acceso. Un 304 acredita la representación condicional solicitada. Conservá el corte previo y la fecha del intento. [Solicitudes condicionales HTTP](https://www.rfc-editor.org/rfc/rfc9110.html#name-conditional-requests) · [Fuentes efímeras y programación](../../adquisicion/fuentes-dificiles/estudios/metodologias-adquisicion-fuentes-adversas/publicaciones-efimeras-y-programacion.md)

---

[Mapa](../../../../MAPA.md) · doc.6b4807de2937f8
