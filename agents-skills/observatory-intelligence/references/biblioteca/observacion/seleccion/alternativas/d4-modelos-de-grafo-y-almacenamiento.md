# D4 Modelos de grafo y almacenamiento

[Alternativas arquitectónicas](../../../../investigacion-observatorios/alternativas.md)


**Evidencia documental.** Los grafos nombrados permiten organizar un dataset RDF. SQL recursivo permite recorrer relaciones en tablas. Elegir uno u otro depende de las consultas y de la interoperabilidad buscada. [RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) · [Consultas recursivas en PostgreSQL](https://www.postgresql.org/docs/current/queries-with.html)

| Opción | Beneficio | Costo o riesgo | Cuándo elegirla |
|---|---|---|---|
| Relaciones tipadas en tablas, con cuatro vistas lógicas | Usa claves y consultas transaccionales conocidas. Facilita validar integridad. | Las consultas largas o entre vocabularios pueden volverse difíciles de mantener. | Si responde las consultas intermodelo sin joins ambiguos ni duplicación manual. |
| Dataset RDF con grafos nombrados | Facilita publicar vocabularios y ejecutar consultas SPARQL sobre varios grafos. | Agrega mapeos, validación y operación de otro entorno. | Si la interoperabilidad o las consultas reales justifican el costo y el mapeo conserva fechas, versiones y evidencia. |
| Exportación derivada de un almacén principal hacia un grafo | Permite ensayar análisis, navegación o interoperabilidad con una proyección regenerable. | Riesgo de retraso, identidades divergentes y confusión sobre qué versión responde una consulta. | Si hay un caso de uso claro para la proyección y se puede reconstruir desde una versión declarada. |

**Hipótesis de partida.** Conservar cuatro perspectivas lógicas en el mapa. Comparar almacenamiento con una consulta que las cruce y con casos de ciclos, versiones y fuentes parcialmente conservadas. E10

---

[Mapa](../../../../MAPA.md) · doc.3bac5dc1cf46f8
