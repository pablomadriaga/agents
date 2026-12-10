# D1 Una dos o varias skills

[Alternativas arquitectónicas](../../../../investigacion-observatorios/alternativas.md)


**Evidencia documental.** Agent Skills permite cargar contexto según la tarea. Esto respalda separar niveles de detalle. La cantidad de puntos de entrada es una decisión del proyecto. [Agent Skills](https://agentskills.io/specification#progressive-disclosure)

| Opción | Beneficio | Costo o riesgo | Cuándo elegirla |
|---|---|---|---|
| Una entrada con rutas de operación y evolución | Menos decisiones iniciales y menos descripción entre skills. | Puede cargar instrucciones irrelevantes o mezclar operar con modificar un método. | Si las tareas mixtas son frecuentes y las pruebas muestran mejor selección y éxito. |
| Dos entradas con Core común | Expone dos intenciones distintas y permite evaluar cada flujo por separado. | Pueden competir por la misma solicitud, sobre todo cuando diagnosticar un lector lleva a proponer una mejora. | Si conserva la calidad de las tareas mixtas y reduce errores o contexto en las tareas de una sola intención. |
| Varias skills por capacidad | Activación y reutilización más específicas en otros proyectos. | Aumenta el espacio de elección y la coordinación para problemas que requieren varios procedimientos. | Si alguna capacidad tiene un disparador reconocible, entradas y salidas independientes y uso frecuente fuera del observatorio. |

**Hipótesis de partida.** La opción de dos entradas merece competir contra una única entrada. Usar el mismo contenido de referencia en ambos casos y evaluar también tareas que cruzan responsabilidades. E01

---

[Mapa](../../../../MAPA.md) · doc.b1a14eb8667060
