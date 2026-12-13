# Especificación del Cambio — `SDD-2026-040`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-040` |
| **Versión objetivo / asociada** | `Sin liberar / v0.2.0` (`PATCH`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-71` (Portal Web Institucional Público) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-26` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

Las secciones claras (`#FFFFFF` y `#FAFAF9`) de la landing institucional contaban con una estructura editorial limpia, pero requerían una capa gráfica continua e unificada de fondo que recorra todo el landing page completo (desde la primera sección bajo el Hero hasta antes del Footer) reforzando la identidad escolar, infantil y andina-ayacuchana de los **Planteles de Aplicación Guamán Poma de Ayala (UNSCH)** sin modificar ningún texto, botón, tarjeta, tipografía, navbar ni footer existente.

---

## 3. Objetivo y Alcance

- **Objetivo:** Diseñar e integrar un fondo ilustrado global y continuo en estilo *line-art* minimalista mediante `<LandingAndeanPatternBackground />` montado en `frontend/app/(landing)/page.tsx` sobre un lienzo `#FCFBF9`, con wrappers `bg-transparent` y `relative z-10` en las 7 secciones claras bajo el Hero (retirando el `<SubtleAndeanPattern />` por sección).
- **Estilo y paleta:** Trazos finos (`strokeWidth` `1.2`–`1.5`, `fill="none"`, `strokeLinecap="round"`, `strokeLinejoin="round"`), paleta bicolor guinda (`#6B1426`) y dorado/ocre (`#B89352` / `#C5A467`), posicionado en márgenes laterales (`opacity-[0.10]` + `scale-75` en `<768px`, `md:opacity-[0.16]`–`[0.18]` + `md:scale-100` en escritorio) con parallax sutil en scroll (`framer-motion` `useScroll` + `useTransform` + `useReducedMotion`, `will-change-transform`).
- **Motivos cubiertos:** 2 guardas textiles laterales continuas (`SideTextileBorder`) y 7 bandas pareadas (`top-[1.5%]` a `top-[91%]`) con Sol Inti, halcones (*Huamán*) y cóndores en vuelo, llamas/alpacas en andenes agrícolas, cantuta, retama y mariposas, arquería y campanario de Huamanga, retablo ayacuchano, Chakana y mandala solar, pergamino de crónica de Guamán Poma y constelación Cruz del Sur, antorcha y compás/escuadra, estudiantes leyendo y libro abierto, y cosecha de granos andinos.
- **Regla crítica de alcance / Fuera del alcance:** Prohibido modificar textos, botones, tarjetas, tipografía, navbar, hero, footer o rutas internas de la intranet.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Landing) | `frontend/modules/landing/components/LandingAndeanPatternBackground.tsx` | Crear |
| Frontend (Landing) | `frontend/modules/landing/index.ts` | Modificar |
| Frontend (Landing Page) | `frontend/app/(landing)/page.tsx` | Modificar |
| Frontend (Landing Secciones) | `BentoSection.tsx`, `AmbitionSection.tsx`, `FocusDriversSection.tsx`, `GameChangersSection.tsx`, `DeliveryThemesSection.tsx`, `StrengthsStatsSection.tsx`, `CarteleraDigitalSection.tsx` | Modificar (`bg-transparent`, retiro de `<SubtleAndeanPattern />`) |

---

## 5. Criterios de Aceptación

1. **CA-01:** Fondo continuo global sin cortes ni costuras entre las 7 secciones claras (`bg-[#FCFBF9]` en contenedor raíz y `bg-transparent` en secciones), con `pointer-events-none select-none` y `z-0` detrás de `relative z-10`.
2. **CA-02:** Cobertura completa de guardas textiles laterales y 7 bandas pareadas de iconografía escolar, infancia, fauna e identidad andina-ayacuchana en márgenes laterales.
3. **CA-03:** Estilo *line-art* bicolor (`#6B1426` y `#B89352`/`#C5A467`), parallax sutil por scroll respetando `prefers-reduced-motion`, y preservación de `lg:sticky` en `DeliveryThemesSection.tsx`.
4. **CA-04:** `audit_primereact.py`, `npm run lint`, `npm run worker:check`, `tsc --noEmit` y `npm run build:vinext` con `0` errores.
