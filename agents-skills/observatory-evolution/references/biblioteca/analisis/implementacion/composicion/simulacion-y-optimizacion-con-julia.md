# Simulación y optimización con Julia

[Componer un observatorio por problema](../../../../knowledge-core/composicion.md)


Considerá Julia cuando la decisión requiera optimizar ubicaciones o asignaciones con restricciones, o simular cómo evoluciona un sistema bajo distintos supuestos. Para localización de instalaciones, probá JuMP con un solver adecuado, como HiGHS para el problema lineal entero mixto. Para escenarios con dinámicas explícitas, evaluá los métodos de SciML que correspondan al modelo. [Tutorial de localización de JuMP](https://jump.dev/JuMP.jl/stable/tutorials/linear/facility_location/) · [Documentación de SciML](https://docs.sciml.ai/Overview/stable/)

1. Definí demanda por zona, ubicaciones candidatas, tiempos de viaje sobre la red, costos y capacidad. Marcá los pares sin trayectoria confirmada y declaralos como cobertura indeterminada en la comparación.
2. Elegí la métrica de decisión. Para maximizar la cobertura con presupuesto, `x_j` indica si abre el sitio `j` y `z_i` si queda cubierta la zona `i`. Maximizá `sum(demanda_i * z_i)` con `sum(costo_j * x_j) <= presupuesto` y `z_i <= sum(x_j de los sitios alcanzables desde i dentro del tiempo fijado)`. Si hay capacidad limitada, modelá las asignaciones y sus límites. Si la pregunta es reducir el esfuerzo de viaje, compará con el tiempo de viaje ponderado por demanda bajo las mismas reglas de atención y declarando cómo se trata la demanda no asignada.
3. Compará contra la situación vigente y verificá una instancia pequeña con soluciones conocidas o enumerables. Variá presupuesto, demanda y tiempos plausibles. Entregá solución, cobertura por zona, restricciones satisfechas, objetivo, estado del solver, cota o brecha si existe, y escenarios donde cambia la decisión. Registrá versiones y semillas cuando intervenga aleatoriedad. [Escenarios y decisiones](../../../../knowledge-core/reference/modelos-y-decisiones.md#escenarios-y-decisiones)

---

[Mapa](../../../../MAPA.md) · doc.5f12cf7ba8efa9
