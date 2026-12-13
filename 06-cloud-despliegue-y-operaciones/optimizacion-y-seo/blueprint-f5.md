# Blueprint de Optimización del Landing (`F5`, pendiente de `GATE 1`)

> **Fecha:** 2026-11-27. **Objetivo medido:** `https://staging.pagpa.org/` (rama `dev`, commit desplegado previo a `a30d26d4`).
> **Preset:** `balanced`. **Modo:** solo lectura. No se modificó código.
> **Datos de campo (CrUX):** no hay. Todas las cifras son de **laboratorio**: Chrome DevTools, móvil 390×844 DPR3, Slow 4G, CPU 4×, caché ignorada.

## 0. Línea base (`F2`)

| Métrica (lab, móvil) | Medido | Presupuesto `balanced` | Estado |
|---|---|---|---|
| LCP (traza) | **10 052 ms** (render delay 9 484 ms = 94 %) | 2 500 ms | ❌ |
| FCP | 2 680 ms | 1 800 ms | ❌ |
| TTFB | 568–734 ms | 800 ms | ✅ |
| CLS | 0.00 | 0.1 | ✅ |
| DOMContentLoaded / load | 5 148 / 16 118 ms | — | — |
| Peticiones | 99 | 35 | ❌ |
| Transferencia inicial | 2 403 KB | 1 000 KB | ❌ |
| JS | 76 archivos, 328 KB (906 KB decodificado) | 150 KB | ❌ |
| CSS | 2 archivos, 73 KB | 75 KB | ⚠️ al límite |
| Imágenes | 7, 1 823 KB | hero ≤ 150 KB | ❌ |
| Nodos DOM | 998 | 1 500 | ✅ |

`docs/optimizacion/baseline.json` quedó congelado con `landing-opt-cli.mjs linea-base`. El CLI escanea todo el repo (97 hallazgos); 15 corresponden a `frontend/`.

## 1. Hallazgos estructurados (`F3`/`F4`)

```yaml
- id: LP-PERF-001
  category: performance
  severity: critical
  title: "El texto LCP del hero se sirve invisible (opacity:0) hasta la hidratación"
  evidence:
    file: frontend/modules/landing/components/HeroSection.tsx:74-75
    measured_value: "SSR contiene style=\"opacity:0;transform:translateY(20px)\"; LCP 10 052 ms, render delay 9 484 ms"
    measured_impact: "LCP espera a descargar y ejecutar ~328 KB de JS y a que framer-motion termine la animación"
  root_cause: "motion.div con initial={{opacity:0,y:20}} en un componente 'use client'; el HTML del servidor nace oculto"
  recommendation:
    - "Sustituir la entrada del bloque de texto del hero por una animación CSS (@keyframes) que parta visible, o initial={false}, para que el párrafo LCP pinte con el HTML"
    - "Mantener prefers-reduced-motion y el aspecto final idéntico"
  risk: low
  estimated_effort: low
  requires_approval: true
  verification_method: "Traza DevTools móvil: LCP y render delay; comparar contra baseline.json"

- id: LP-ASSET-001
  category: assets
  severity: high
  title: "Se precarga el emblema original de 899 KB para un logo de 32 px"
  evidence:
    file: frontend/modules/landing/components/Navbar.tsx:134-143 + frontend/public/emblema-unsch.webp (1146×1373)
    measured_value: "<link rel=preload href=/emblema-unsch.webp> → 899 KB a t=932 ms, compitiendo con el hero; además de la variante optimizada w=64 (3 KB)"
    measured_impact: "37 % de toda la transferencia; consume ancho de banda en la ventana crítica del LCP"
  root_cause: "El shim de Image de vinext (priority) emite un ReactDOM.preload del src original además del srcset; el archivo fuente no está redimensionado"
  recommendation:
    - "Redimensionar el archivo fuente a ≤ 256 px de alto (mismo nombre, sin cambiar referencias), objetivo < 20 KB"
    - "Lo mismo beneficia a SystemPageFrame.tsx y al sondeo HEAD de OfflineIndicator.tsx, que usan la misma ruta"
  risk: low
  estimated_effort: low
  requires_approval: true
  verification_method: "Network: tamaño de /emblema-unsch.webp; revisión visual del navbar en 3 viewports"

- id: LP-ASSET-002
  category: assets
  severity: high
  title: "Patrón andino de fondo de 791 KB"
  evidence:
    file: frontend/modules/landing/components/LandingAndeanPatternBackground.tsx:12 + frontend/public/patron-andino-linea-fina.webp (1672×941)
    measured_value: "791 KB vía CSS a t=2 717 ms; se muestra al 20–24 % de opacidad y en mosaico"
    measured_impact: "Segundo recurso más pesado; retrasa load (16 s) y consume datos móviles"
  root_cause: "WebP de alta calidad sin recomprimir para un uso decorativo de baja opacidad"
  recommendation:
    - "Recomprimir el mismo archivo (calidad 50–60, mismas dimensiones de mosaico) con objetivo ≤ 150 KB; validar visualmente que el patrón no pierda trazo"
  risk: medium  # identidad visual (SDD-2026-041)
  estimated_effort: low
  requires_approval: true
  verification_method: "Network + capturas comparativas antes/después a 1440, 768 y 390"

- id: LP-PERF-002
  category: performance
  severity: medium
  title: "76 chunks de JS (328 KB) para una página pública"
  evidence:
    file: frontend/modules/landing/components/Home.tsx (cliente) y secciones con framer-motion
    measured_value: "76 archivos JS; mayores 68, 45, 45 y 33 KB; 10.5 KB de JS heredado; recálculos de estilo hasta 638 ms y layout hasta 839 ms; reflow forzado"
    measured_impact: "Retrasa hidratación e interactividad; agrava LP-PERF-001"
  root_cause: "Secciones enteras marcadas 'use client' por animaciones de entrada; framer-motion en todo el árbol"
  recommendation:
    - "Fase posterior: perfilar qué secciones bajo el pliegue pueden pasar a server components o cargarse con dynamic(); requiere diseño propio y no entra en P0"
  risk: medium
  estimated_effort: high
  requires_approval: true
  verification_method: "Conteo de JS y traza de main thread"

- id: LP-PERF-003
  category: performance
  severity: medium
  title: "Fuentes Roboto/Roboto Condensed llegan entre 2.6 y 6.6 s"
  evidence:
    file: frontend/app/layout.tsx:33-44 (preload: false)
    measured_value: "6 fuentes, 135 KB; roboto y roboto-condensed sin preload"
    measured_impact: "Cambio de fuente tardío; sin CLS medido (0.00)"
  root_cause: "preload: false decidido para no descargarlas en rutas que no las usan"
  recommendation:
    - "Evaluar en P2 si el hero usa Roboto; solo entonces precargar ese peso. Si no, dejarlo como está"
  risk: low
  estimated_effort: low
  requires_approval: true
  verification_method: "Traza: inicio de descarga de woff2 y FCP"

- id: LP-PERF-004
  category: third-party
  severity: low
  title: "Cloudflare Web Analytics en la cadena crítica"
  evidence:
    file: inyectado por Cloudflare (no está en el repo)
    measured_value: "beacon.min.js → cdn-cgi/rum, cadena de 7 818 ms; 105 ms de hilo principal"
    measured_impact: "Bajo en hilo principal; alarga la cadena de red, no el LCP directamente"
  root_cause: "Inyección automática del panel de Cloudflare"
  recommendation:
    - "Sin cambio de código. Opcional: decidir en el panel si se mantiene RUM (es la única fuente de datos de campo)"
  risk: low
  estimated_effort: low
  requires_approval: true
  verification_method: "Network"

- id: LP-CLS-001
  category: layout-stability
  severity: low
  title: "Portadas de noticias sin width/height"
  evidence:
    file: frontend/modules/landing/components/Home.tsx:~1061
    measured_value: "<img src={item.imagenPortada}> sin dimensiones; CLS medido 0.00 en la carga inicial"
    measured_impact: "Riesgo latente de CLS cuando las portadas cargan tarde"
  root_cause: "img nativo sin atributos de tamaño"
  recommendation:
    - "Añadir width/height o aspect-ratio en el contenedor"
  risk: low
  estimated_effort: low
  requires_approval: true
  verification_method: "CLS en traza con red lenta"
```

### Dimensiones evaluadas sin hallazgos bloqueantes

- **LP-05 SEO** (`seo-cli.mjs auditar --strict`): 89/100, 0 errores, 0 avisos. robots, sitemap, metadata y QA en L3; JSON-LD, seguridad y `lang` en L2.
- **LP-08 Accesibilidad:** Lighthouse móvil `/contacto` = 100 tras SDD-2026-047. La auditoría de tokens no pudo correr: falta `docs/diseno/design-tokens.json`. El proyecto usa `docs/design-tokens.json` y `docs/diseno/TOKENS_DISENO.md`. Sus avisos son duplicados dentro de skills, ajenos al landing.
- **LP-07 CRO:** sin datos de conversión, así que no se emiten cifras.

### Árbol de causa raíz (`F4`)

```
LCP 10 s (móvil lab)
├── 94 % render delay
│   └── párrafo LCP con opacity:0 en SSR ............ LP-PERF-001 (P0)
│       └── visible solo tras hidratar 328 KB de JS ... LP-PERF-002 (P3)
└── competencia de red en la ventana crítica
    ├── emblema original 899 KB precargado .......... LP-ASSET-001 (P0)
    ├── patrón andino 791 KB ......................... LP-ASSET-002 (P1)
    └── fuentes tardías / RUM ........................ LP-PERF-003/004 (P2)
```

## 2. Puntuación por dimensión (independiente, sin promediar)

| Dimensión | Estado | Base |
|---|---|---|
| Rendimiento (CWV lab) | **Bajo** | LCP 4× el presupuesto, transferencia 2.4× |
| Activos | **Bajo** | 2 imágenes suman 1.69 MB |
| Estabilidad visual | Alto | CLS 0.00 |
| SEO técnico | Alto | 89/100, 0 errores |
| Accesibilidad | Alto | Lighthouse 100 (`/contacto`) |
| CRO | No medible | Sin datos |

## 3. Plan priorizado (`P0`–`P3`)

| TASK_ID | Prioridad | FINDING_ID | Objetivo | Archivos afectados | Impacto esperado | Riesgo | Esfuerzo | `TEST_PLAN` | `ROLLBACK_PLAN` |
|---|:---:|---|---|---|---|:---:|:---:|---|---|
| `T-01` | P0 | LP-PERF-001 | Hero visible desde el HTML | `frontend/modules/landing/components/HeroSection.tsx` | Eliminar la mayor parte de los 9.5 s de render delay (a confirmar midiendo) | Bajo | Bajo | lint, tsc, `next build`, `build:vinext`, auditor PrimeReact, traza móvil, capturas 3 viewports, reduced-motion | `git revert <commit>` |
| `T-02` | P0 | LP-ASSET-001 | Emblema fuente ≤ 20 KB | `frontend/public/emblema-unsch.webp` | −~880 KB en la ventana crítica | Bajo | Bajo | Network + revisión visual navbar, menú móvil, páginas de estado | `git revert` (binario versionado) |
| `T-03` | P1 | LP-ASSET-002 | Patrón ≤ 150 KB | `frontend/public/patron-andino-linea-fina.webp` | −~640 KB | Medio | Bajo | Capturas antes/después, visto bueno del equipo | `git revert` |
| `T-04` | P1 | LP-CLS-001 | Dimensiones en portadas | `frontend/modules/landing/components/Home.tsx` | Prevenir CLS | Bajo | Bajo | Traza con red lenta | `git revert` |
| `T-05` | P2 | LP-PERF-003 | Revisar preload de la fuente del hero | `frontend/app/layout.tsx` (fuera de `scope.json`: es el layout raíz) | FCP | Bajo | Bajo | Traza | `git revert` |
| `T-06` | P3 | LP-PERF-002 | Reducir JS del cliente | Secciones del landing | Hidratación/INP | Medio | Alto | Requiere su propio plan | — |

Todos los cambios se registran como un expediente `SDD-2026-048` (o el siguiente libre) en `SDD_VERSIONES/MODULOS/squad_5_secretaria/`. Al cerrar se ejecuta `landing-opt-cli.mjs comparar` y `seo-cli.mjs auditar --strict`.

## 4. No verificado

- Desktop y el resto de rutas públicas no se trazaron. Solo se midió `/` en móvil.
- El efecto real de cada tarea se conocerá en `F8`; las cifras de impacto son estimaciones de bytes, no de ms.
- Origen exacto del `preload` del src original dentro de vinext: se deduce de `node_modules/vinext/dist/shims/image.js` (`preloadImageResource`), no se trazó paso a paso.
