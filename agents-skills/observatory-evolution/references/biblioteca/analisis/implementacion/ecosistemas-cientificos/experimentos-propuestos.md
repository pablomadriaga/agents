# Experimentos propuestos

[R, Julia y Python en los observatorios](../../../../investigacion-observatorios/ecosistemas-cientificos.md)


| Prueba | Comparación controlada | Qué cambiaría la decisión |
|---|---|---|
| **R espacial y series** | Empezar con una tarea concreta, como calcular accesibilidad territorial o pronosticar una serie con correcciones históricas. Comparar R y Python con las mismas evidencias y el mismo método. Si aparece un método especializado, evaluarlo aparte con el mismo protocolo. En espacio, fijar geometrías, CRS y métrica. En series, fijar ventanas, validación temporal y tratamiento de faltantes y revisiones. | R entra como implementación preferida para esa tarea si aporta una metodología o validación mejor, o reduce esfuerzo sin perder corrección y capacidad de reconstrucción. |
| **Julia para ubicación** | Usar demanda y cinco ubicaciones sintéticas como en la imagen. Fijar demanda, matriz de tiempos de acceso en vez de inferirla de los círculos, presupuesto, restricciones y función objetivo. Comparar JuMP y Pyomo con la misma formulación, versión de HiGHS, límites y tolerancias. | Medir factibilidad, objetivo, brecha de optimalidad y costo de ejecución desde arranque frío y en repeticiones. Si hay soluciones empatadas, comparar calidad y restricciones satisfechas. Incorporar Julia si simplifica el modelo, permite uno que se necesita o produce una ventaja repetible. |
| **Simulación basada en agentes** | Definir un modelo pequeño con reglas, entradas y métricas acordadas. Comparar Agents.jl y una alternativa pertinente, como Mesa o NetLogo. Correr réplicas y variar supuestos de comportamiento. | Comparar distribuciones y sensibilidad. Si los escenarios cambian principalmente por un supuesto sin respaldo suficiente, priorizar validarlo antes de añadir complejidad al runtime. |
| **Ejecución y entrega reproducibles** | Construir el mismo caso con procesos separados y archivos versionados y con rixpress si aporta al ensayo. Ejecutar en ambiente limpio, cambiar una entrada y generar un informe Quarto que cite los artefactos. | Medir pérdida de tipos o metadatos, concordancia numérica, preparación, costo de mantenimiento y selección de tareas que se vuelven a ejecutar. Adoptar la composición que cumpla los contratos con menor fricción operativa. |

Estos ensayos extienden el mapa de preservación y repetición, descubrimiento visual y obsolescencia. El material revisado da candidatos y criterios. Las comparaciones de ejecución quedan propuestas.

---

[Mapa](../../../../MAPA.md) · doc.66cacc252e6857
