# Ruta por problema

[Discovery Intelligence](../../../../investigacion-observatorios/metodologias-de-descubrimiento.md)


La imagen 5 arranca con «¿Dónde instalar trece comercios?». La ruta separa cinco clases de conocimiento. El **problema** es la entrada y define qué resultado importa. Las relaciones son de muchos a muchos. Una disciplina puede aportar varios métodos y una misma capacidad visual puede servir a metodologías diferentes.

| Clase | Qué representa | Ejemplo para la pregunta de las ubicaciones |
|---|---|---|
| **Disciplina científica** | Campo con preguntas, modelos y criterios de evidencia. | Geografía económica e investigación operativa. |
| **Metodología** | Diseño de investigación que determina qué medir, cómo comparar y cómo interpretar. | Estimar demanda, construir tiempos de acceso y comparar formulaciones de cobertura bajo restricciones. |
| **Algoritmo** | Procedimiento que transforma o analiza una entrada bajo condiciones explícitas. | Dijkstra para caminos mínimos con pesos no negativos, o un algoritmo exacto de programación entera para una formulación de localización. |
| **Implementación** | Paquete, motor, servicio o código versionado que materializa una parte del procedimiento. | JuMP u OR-Tools para formular o resolver el problema según el motor elegido. `sf` y PySAL son candidatos para tareas geoespaciales diferentes. |
| **Capacidad visual** | Acción de investigación que una representación hace posible. | Comparar isócronas y cobertura entre escenarios y seleccionar zonas para examinar los datos de demanda. |

Cada método debería enlazar requisitos de datos, supuestos, comparaciones, algoritmos posibles, implementaciones evaluadas y capacidades visuales que ayudan a inspeccionarlo. Una vista puede devolver al agente a cualquiera de esos pasos. Las versiones del software y del método ayudan a explicar qué cambió si una corrida posterior produce otro resultado. [Catálogo](../../../observacion/seleccion/areas/a2-catalogo.md) · [Interoperabilidad y catálogo científico](../../../analisis/implementacion/ecosistemas-cientificos/integracion-y-reproducibilidad.md#qué-cambia-en-el-catálogo)

---

[Mapa](../../../../MAPA.md) · doc.654c1235d62114
