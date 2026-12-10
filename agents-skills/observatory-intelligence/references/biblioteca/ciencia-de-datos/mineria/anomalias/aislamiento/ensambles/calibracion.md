# Convertir un ranking de anomalías en una cola de revisión

Separá referencia, calibración y prueba futura. Ajustá transformaciones en referencia. Si hay presupuesto K por turno, simulá selección con la información disponible y una regla de desempate estable. No uses el percentil del día completo para decidir una alerta de la mañana. Reservá parte de la revisión para una muestra aleatoria fuera de la cola y registrá probabilidades de inclusión.

Con etiquetas tardías publicá revisados, pendientes, precisión entre resueltos y cotas contando pendientes como todos falsos o todos ciertos. Para estimar omisiones hace falta observar fuera de la selección. Usá pesos de diseño solo donde exista probabilidad positiva de verificación. Informá resultados por fuente y por episodio.

En scikit-learn ajustá IsolationForest sobre X de referencia con semilla y tamaños explícitos. Ordená score_samples de menor a mayor. decision_function resta el desplazamiento del umbral. Conservá ambos y el identificador de fila. Verificá el signo con un punto control lejano y compará rankings antes de transferir un corte entre implementaciones.

## Para profundizar

[Qué enseñan los currículos modernos de minería de datos](../../../../../../investigacion-observatorios/curriculos-mineria-de-datos.md) · [OUT](https://scikit-learn.org/stable/modules/outlier_detection.html) · [IF](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)

## Decisiones relacionadas

- [Elegir muestra, atributos y número de árboles](parametros.md)
- [Explicar un aviso sin atribuir causas espurias](explicacion.md)
- [Reconstruir qué se sabía al predecir](../../../../inferencia/tiempo/reloj.md)
- [Isolation Forest. Cuándo una observación fácil de aislar importa](bosque.md)
- [Entrenar con pasado y puntuar un corte nuevo en Python](implementacion/reproducir.md)
- [Reemplazar un detector o modelo predictivo](../../../../../evolucion/instrumentos/analisis/modelo.md)

---

[Mapa](../../../../../../MAPA.md) · o.calibracion
