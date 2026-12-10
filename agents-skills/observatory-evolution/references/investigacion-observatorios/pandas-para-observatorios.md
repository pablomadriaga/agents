# pandas para observatorios

**Revisión documental · diciembre de 2026**

[Mapa de la biblioteca](../MAPA.md) · [Monitoreo incremental](monitoreo-incremental.md) · [Evidencia reproducible](../biblioteca/observacion/seleccion/areas/a5-evidencia.md) · [Interoperabilidad entre Julia y R](julia-y-r-interoperabilidad.md)

Usá **pandas para sanear capturas y analizar recortes que entren en el presupuesto de memoria**. Asegurá primero el grano, la identidad, los tipos y el linaje. Si una operación global supera el presupuesto, ejecutá esa parte con un motor que pueda leer o agregar por particiones y entregale el recorte a pandas. Esta guía se apoya en cinco búsquedas documentales. El resultado y la capacidad de recuperación se comprueban con los datos, versiones y entorno del observatorio. [Guía de escala de pandas](https://pandas.pydata.org/docs/user_guide/scale.html).


## 1. Leé la captura por trozos con un esquema

[Leer 1. Leé la captura por trozos con un esquema](../biblioteca/analisis/implementacion/pandas-para-observatorios/1-lee-la-captura-por-trozos-con-un-esquema.md)

## 2. Cruzá con cardinalidad comprobada

[Leer 2. Cruzá con cardinalidad comprobada](../biblioteca/analisis/implementacion/pandas-para-observatorios/2-cruza-con-cardinalidad-comprobada.md)

## 3. Reconciliá duplicados y guardá el linaje

[Leer 3. Reconciliá duplicados y guardá el linaje](../biblioteca/analisis/implementacion/pandas-para-observatorios/3-reconcilia-duplicados-y-guarda-el-linaje.md)

## 4. Tratá fechas, tipos y faltantes como parte del método

[Leer 4. Tratá fechas, tipos y faltantes como parte del método](../biblioteca/analisis/implementacion/pandas-para-observatorios/4-trata-fechas-tipos-y-faltantes-como-parte-del.md)

## 5. Materializá Parquet y medí el límite

[Leer 5. Materializá Parquet y medí el límite](../biblioteca/analisis/implementacion/pandas-para-observatorios/5-materializa-parquet-y-medi-el-limite.md)

## Verificación antes de publicar

[Leer Verificación antes de publicar](../biblioteca/analisis/implementacion/pandas-para-observatorios/verificacion-antes-de-publicar.md)

## Registro de 5 consultas

[Leer Registro de 5 consultas](../biblioteca/analisis/implementacion/pandas-para-observatorios/registro-de-5-consultas.md)

## Decisiones relacionadas

- [Combinar Python, R, Julia y una vista JavaScript](../biblioteca/analisis/visual-y-redes/ecosistemas/intercambio.md)

---

[Mapa](../MAPA.md) · doc.bdd5764d6edea2
