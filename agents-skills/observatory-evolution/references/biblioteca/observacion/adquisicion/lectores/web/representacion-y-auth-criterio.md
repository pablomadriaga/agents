# Detectar cambios en captura HTTP y contrato de acceso

ID `obs.fuentes.http`

## Contrato del lector
Fijá identidad de la URL, método, formatos admitidos, reglas de acceso, idioma o representación si aplican, cabeceras válidas y medida de cobertura. Registrá qué fuente puede revelar originales y qué licencia permite preservarlos.

## Ejecución
1. Guardá fecha, código, URI final, hash, validadores y tipo de contenido. Un 304 referencia la representación validada por la solicitud y el original previo debe existir. Un 200 con una página de error falla el contrato.
2. Medí esquema, claves, páginas, autenticación y signos de truncamiento antes de aceptar la captura. Registrá controles de permisos sin incluir credenciales en trazas.
3. Si la fuente quedó restringida, conserva el insumo previo y el hueco. Resolvé acceso mediante el canal autorizado. Cuando vuelve, volvé a validar formato y cobertura.
4. Para HTML dinámico operá con el lector que conserva evidencia de cómo se obtuvo la representación. Compará lectores sobre la misma carga o replay fijado, con casos vacíos, errores y cambios genuinos.

## Cierre
Diferenciá cambio de fuente, cambio de representación, error de lector y desactualización. Reportá bytes preservados, cobertura comparable, controles de extracción y decisión de aceptación.

## Fuentes y rutas relacionadas

[scraping-fuentes-cambiantes.md](../../../../../investigacion-observatorios/scraping-fuentes-cambiantes.md) · [composicion.md](../../../../../knowledge-core/composicion.md) · Complementa [obs.fuentes.cadencia](../../planificacion/eventos-efimeros-criterio.md) · Verifica [obs.cambio.replay](../../../../evolucion/instrumentos/lectura/contraste/comparacion-misma-captura-criterio.md)

## Decisiones relacionadas

- [Una URL estable devuelve cosas distintas](representacion.md)

---

[Mapa](../../../../../MAPA.md) · obs.fuentes.http
