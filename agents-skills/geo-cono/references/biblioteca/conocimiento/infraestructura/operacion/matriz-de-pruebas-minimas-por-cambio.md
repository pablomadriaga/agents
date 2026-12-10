# Matriz de pruebas mínimas por cambio

[Operación y publicación](../../../../vigente/references/operacion.md)


| Cambio | Ejercicio | Evidencia que guardar |
| --- | --- | --- |
| Ontología o normalización | Cambio aditivo y lectura de datos de la versión anterior y un caso SHACL inválido | Grafo, versión de shapes, consulta de consumidores y reporte esperado |
| Ingesta incremental | Repetición de lote, interrupción antes de activar, reanudación, captura parcial y baja confirmada | IDs antes y después, revisión visible y cursor |
| Índice o materialización | Recalcular solo afectados y comparar con cálculo exacto en muestra | Revisiones, invalidaciones, cardinalidad y discrepancias |
| Rendimiento | Consultas frecuentes y de cola con datos representativos, caché fría y caliente | Tamaño, concurrencia, hardware, motor/configuración y percentiles y plan si está disponible |
| Publicación | Revisar API y visualización con fuente caída, cobertura parcial y cero verificado | Estado, fecha y revisión que ve el consumidor |
| Corrección territorial | Reproducir cálculo anterior y nuevo con los mismos insumos comparables | Motivo, fuente, versión y resultado de ambos |

Medí al menos volumen cambiado, errores, antigüedad de fuentes, latencia de actualización y latencia de consultas representativas. Una optimización entra cuando conserva resultados y mejora una medida ligada al uso. Definí los presupuestos con las necesidades del servicio. Separá el atraso de publicación del tiempo real del fenómeno.

---

[Mapa](../../../../MAPA.md) · doc.3776304378aeda
