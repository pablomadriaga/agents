# dirarte

Empezá por [la primera decisión](SKILL.md). El [mapa de etapas](references/metodo/recorridos-de-diseno.md) ubica el trabajo activo y su condición de cierre.

| Cuando necesitás | Abrí |
| --- | --- |
| Saber cuándo preguntar y avanzar | [Regla de avance y mapa](references/metodo/recorridos-de-diseno.md) |
| Recorrer el diseño de principio a fin | [Etapas 01–08](references/metodo/etapas/01-a-08.md) |
| Profundizar el diseño después de la primera vuelta | [Etapas 09–16](references/metodo/etapas/09-a-16.md) |
| Buscar novedades para la decisión de una etapa | [Investigar y traducir referencias](references/metodo/tendencias.md#investigar-la-decisión-de-cada-etapa) |
| Definir y mostrar paleta, tipo, tono, capas y gesto | [Vista de marca](references/metodo/vista-de-marca.md) |
| Elegir una dirección audaz | [Composición y carácter](references/metodo/composicion.md) |
| Entender qué hace interesante una escena y qué obliga a rehacerla | [Criterio visual](references/metodo/criterio-visual.md) |
| Elegir qué provocar en compradores, visitantes casuales o usuarios recurrentes | [Percepción, gusto y propósito de visita](references/metodo/percepcion-y-publico.md) |
| Calibrar imagen, tipografía y ambición visual | [Presencia de una escena](references/metodo/referentes-visuales.md) |
| Decidir si realmente se ve bien | [Acabado visual y prueba en navegador](references/metodo/acabado.md) |
| Ayudar a la persona a seguir resultados y conceptos | [Navegación dentro de una entrega](references/metodo/navegacion.md) |
| Resolver composición, tipografía y activos | [Identidad visual](references/biblioteca/lecturas/direccion-de-arte.md) |
| Cambiar una geometría rígida o darle forma al menú | [Formas, controles y menús](references/biblioteca/arte/identidad/formas/GUIA.md) |
| Diseñar un recorrido de descubrimiento, compra o recuperación | [Recorridos de interfaz](references/biblioteca/lecturas/ui-ux.md) |
| Resolver formularios, onboarding, registro, vencimientos o comparación de precios | [Psicología UX](references/biblioteca/interfaz/recorridos/psicologia-ux/GUIA.md) |
| Elegir herramientas, acordar su uso y seguir lo que producen | [Herramientas y entregas](references/biblioteca/lecturas/herramientas.md) · [Catálogo de 50 herramientas](references/biblioteca/produccion/herramientas/CATALOGO.md) |
| Construir una escena, una transición o un efecto ligado al scroll | [Escenas y movimiento](references/biblioteca/motion/escenas/INDICE.md) |

## Árbol del paquete

```text
dirarte
├── INDICE.md
├── SKILL.md
├── agents
│   └── openai.yaml
└── references
    ├── biblioteca
    │   ├── INDICE.md
    │   ├── arte
    │   │   └── identidad
    │   │       ├── activos
    │   │       │   ├── GUIA.md
    │   │       │   └── produccion
    │   │       │       └── brief-de-activo.md
    │   │       ├── composicion
    │   │       │   └── GUIA.md
    │   │       ├── formas
    │   │       │   └── GUIA.md
    │   │       └── tipografia
    │   │           └── GUIA.md
    │   ├── interfaz
    │   │   └── recorridos
    │   │       ├── compra
    │   │       │   └── GUIA.md
    │   │       ├── descubrimiento
    │   │       │   └── GUIA.md
    │   │       ├── psicologia-ux
    │   │       │   └── GUIA.md
    │   │       └── recuperacion
    │   │           ├── GUIA.md
    │   │           └── casos
    │   │               └── guardado-incierto.md
    │   ├── lecturas
    │   │   ├── direccion-de-arte.md
    │   │   ├── herramientas.md
    │   │   ├── movimiento.md
    │   │   └── ui-ux.md
    │   ├── motion
    │   │   └── escenas
    │   │       ├── INDICE.md
    │   │       ├── datos
    │   │       │   └── GUIA.md
    │   │       ├── encuadre
    │   │       │   └── GUIA.md
    │   │       ├── estados
    │   │       │   └── GUIA.md
    │   │       ├── narracion
    │   │       │   └── GUIA.md
    │   │       ├── objetos
    │   │       │   └── GUIA.md
    │   │       └── scroll
    │   │           ├── GUIA.md
    │   │           └── pruebas
    │   │               └── matriz-de-hitos.md
    │   └── produccion
    │       ├── herramientas
    │       │   └── CATALOGO.md
    │       └── verificacion
    │           ├── navegador
    │           │   └── GUIA.md
    │           └── render
    │               └── GUIA.md
    └── metodo
        ├── acabado.md
        ├── composicion.md
        ├── criterio-visual.md
        ├── etapas
        │   ├── 01-a-08.md
        │   └── 09-a-16.md
        ├── navegacion.md
        ├── percepcion-y-publico.md
        ├── recorridos-de-diseno.md
        ├── referentes-visuales.md
        ├── tendencias.md
        └── vista-de-marca.md
```

Cada `GUIA.md` resuelve una decisión y propone cómo comprobarla. Abrí los documentos del sexto nivel cuando el caso requiera preparar un activo para otra persona, resolver un guardado incierto o verificar hitos de scroll.
