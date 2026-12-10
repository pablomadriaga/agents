# De la pregunta a las pruebas

[Diseñar y verificar ontologías geoespaciales](../../../../../vigente/references/diseno-ontologias.md)


1. **Formulá preguntas de competencia.** Acordá clase de entidad, territorio, fecha, unidad, escala y exclusiones. Para «¿qué cursos de agua están próximos a la ciudad de Neuquén?», fijá qué geometría representa la ciudad y los cauces, qué distancia cuenta como proximidad y qué hacer con datos ausentes. En el tutorial de IDERA, la consulta de recursos relacionados en GeoNames recupera candidatos con esa relación registrada. Para aplicar un umbral, usá geometrías y un cálculo de distancia acordes a la pregunta. [Caso de Neuquén en CDG‑IDERA](https://cdg-idera.github.io/geosemantica/ontologias.html).
2. **Construí un modelo mínimo.** Diferenciá clases, individuos, atributos, relaciones, observaciones y geometrías. Decidí qué propiedades son inversas, simétricas o transitivas según su definición y evidencia. Por ejemplo, una relación de desembocadura directa no se propaga por toda la red. Si necesitás alcance aguas abajo, calculá un recorrido dirigido y documentá el predicado derivado.
3. **Reutilizá por significado.** Leé definiciones y axiomas, versiones, dependencias y licencias. Seleccioná términos de los módulos que la pregunta necesita. Registrá correspondencias sin forzar equivalencia. Probá la propagación de `owl:sameAs`, dominios y rangos antes de habilitarla. [Inventario de geociencias](../../../../../vigente/references/ontologias-geociencias.md) · [Modelado modular](https://corescholar.libraries.wright.edu/cse/744/).
4. **Prepará ejemplares RDF y pruebas.** Versioná datos, esquema, formas, reglas y consultas con entradas que identifiquen la revisión. Validá atributos y geometrías que exija el uso. Ejecutá la consulta con un caso positivo, uno negativo y uno indeterminado. Cuando una inferencia sea parte del producto, probala con y sin el axioma y en el motor de destino.
5. **Publicá para revisión.** Usá IRI persistentes y documentación navegable. Incluí definiciones, ejemplos, cambios, responsables y recurso descargable. Guardá la procedencia de equivalencias, inferencias y mapeos. Si usás WIDOCO para documentar, comprobá que quien consume el vocabulario también pueda recuperar la revisión RDF y encontrar las pruebas.

### Preguntas que distinguen geometría y significado

| Pregunta | Evidencia y control adverso |
| --- | --- |
| ¿Un camino atraviesa una zona protegida? | Cruce calculado con geometrías fechadas y una definición que distinga atravesar de tocar el perímetro. Probá un segmento tangente. |
| ¿El cauce es límite de dos jurisdicciones? | Instrumento o fuente competente que documente ese papel. Probá dos polígonos contiguos cuyo límite pasa cerca del cauce sin seguirlo. |
| ¿Una observación pertenece a una cuenca? | Ubicación representativa, vigencia, geometría y predicado acordado. Probá una estación sobre el borde y una ubicación sin precisión suficiente. |
| ¿Dos organismos describen el mismo objeto? | Evidencia entre identificadores, tipo, alcance y vigencia. Probá un homónimo y una geometría compartida por objetos distintos. |

---

[Mapa](../../../../../MAPA.md) · doc.9dc9751f15ae97
