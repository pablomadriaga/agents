# Publicaciones efímeras y programación

[Metodologías científicas para adquirir datos de fuentes difíciles](../../../../../../investigacion-observatorios/metodologias-adquisicion-fuentes-adversas.md)


Separá los tiempos del fenómeno, la publicación y la primera y última observación verificadas. Si se vio un objeto por primera vez, su fecha de aparición puede estar en el intervalo entre una ausencia comprobada anterior y la captura. Si una consulta estuvo indisponible, registrá ese intervalo como desconocido. Para un objeto efímero, una racha de capturas cada cierto tiempo también deja desconocidos los eventos que empezaron y terminaron entre visitas.

Como cota de diseño en un modelo idealizado, si una publicación dura d, tiene fase uniforme respecto a visitas espaciadas T y cada visita durante su disponibilidad la captura, la probabilidad de verla es **min(1, d/T)**. La expresión se obtiene midiendo qué fracción de un intervalo contiene al menos una visita durante la vida del objeto. El patrón se usa para dimensionar el riesgo de pasar por alto recursos de corta duración. Si los eventos se concentran en horarios o las consultas fallan, estimá la pérdida por estrato y revisá la política con una fuente de contraste.

Asigná revisitas por valor de la observación, velocidad de cambio y probabilidad de pérdida. Medí solicitudes totales y por origen, demora hasta captura, registros válidos por solicitud y cobertura por estrato. Ante un evento que cambia el ritmo de publicación, registrá el disparador y la duración de la campaña extraordinaria. Cuando un origen publique un feed o un corte masivo adecuado, incorporalo como fuente con su propia cobertura, retención y política de conciliación. [Frescura con presupuesto y límites por origen](https://www.microsoft.com/en-us/research/publication/optimal-freshness-crawl-under-politeness-constraints/) · [Histórico y novedades por API](../../../../../../investigacion-observatorios/consumo-masivo-apis.md)

---

[Mapa](../../../../../../MAPA.md) · doc.7d4239ddc4e2fa
