# Especificación del Cambio — `SDD-2026-039`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-039` |
| **Versión objetivo / asociada** | `Sin liberar / v0.2.0` (`PATCH`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`, `frontend/app/(landing)/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-71` (Portal Web Institucional Público) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-26` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

1. **Barra de scrolling flotante en todas las rutas del landing (`LandingScrollBar.tsx`):**
   - Barrita lateral derecha flotante sin pista ni riel base, en el color puro institucional `#6B1D2F` (hover `#561625`), con arrastre real 1:1 (`setPointerCapture`).
2. **Comportamiento del `Navbar` al hacer scroll (`Navbar.tsx`):**
   - En estado inicial (`window.scrollY <= 40`) mantiene el diseño flotante compacto (`top-4 max-w-7xl mx-auto rounded-xl bg-[#6B1D2F]/95`).
   - Al hacer scroll (`window.scrollY > 40`) transiciona suavemente (`transition-all duration-300`) a una barra fija de ancho completo pegada al borde superior (`top-0 max-w-full rounded-none bg-[#6B1D2F]/98 backdrop-blur-md border-b border-white/10 shadow-md`), evitando que se filtre contenido por los bordes.
3. **Sección Editorial "Mensaje Institucional + Plan 2035" (`BentoSection.tsx`):**
   - Reemplazo de las dos cajas gigantes (rosa pastel y rojo ladrillo con 3 carnets inclinados) por una sección editorial dividida de ancho completo (`bg-[#FAFAF9] py-20 lg:py-28 border-b border-neutral-200/80`):
     - **Columna Izquierda (7 cols):** `Badge` `"Visión Institucional • Regeneración"`, ícono discreto `Quote`, cita editorial del **Mg. Yecid Ramírez Chipana**, línea divisoria guinda (`w-12 h-0.5 bg-[#6B1D2F]`) y firma institucional sin botón redundante.
     - **Columna Derecha (5 cols):** tarjeta única focalizada `"El plan para el futuro de Guamán Poma"` en `bg-[#6B1D2F]`, vista previa documental sutil (`FileText`) y botón blanco sólido `"Ver el plan institucional"` con `ArrowUpRight`.
4. **Ritmo Editorial, Anti-Saturación de Cajas y Unificación Cromática (`#6B1D2F`) en el resto del Landing:**
   - Alternancia de fondos limpios (`bg-[#FAFAF9]` ↔ `bg-white`) y eliminación de fondos pastel rosas/cremas saturados en `AmbitionSection.tsx`, `FocusDriversSection.tsx`, `GameChangersSection.tsx`, `DeliveryThemesSection.tsx`, `StrengthsStatsSection.tsx` y `CarteleraDigitalSection.tsx`, reservando `Card` de `shadcn/ui` para colecciones repetitivas.

---

## 3. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Landing) | `frontend/modules/landing/components/LandingScrollBar.tsx` | Crear |
| Frontend (Landing) | `frontend/modules/landing/components/Navbar.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/HeroSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/BentoSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/AmbitionSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/FocusDriversSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/GameChangersSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/DeliveryThemesSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/StrengthsStatsSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/CarteleraDigitalSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/index.ts` | Modificar |
| Frontend (Landing Layout) | `frontend/app/(landing)/layout.tsx` | Modificar |
| Frontend (Estilos Globales) | `frontend/app/globals.css` | Modificar |

---

## 4. Requisitos y Criterios de Aceptación

1. **CA-01 (`Navbar` compacto con adaptación a borde superior al hacer scroll):** Transición suave de flotante (`top-4 rounded-xl`) a ancho completo (`top-0 rounded-none`) cuando `scrollY > 40`.
2. **CA-02 (`BentoSection` editorial 7/5 columnas):** Sin bloque rosa pastel ni vectores inclinados; cita editorial limpia del Mg. Yecid Ramírez Chipana a la izquierda y tarjeta única del Plan 2035 en `#6B1D2F` a la derecha.
3. **CA-03 (Unificación cromática `#6B1D2F` y alternancia de fondos):** Secciones del landing alternando `#FAFAF9` y `#FFFFFF`, uso de `Card`, `Badge`, `Button` y `Sheet` de `shadcn/ui`.
4. **CA-04 (Calidad técnica):** `audit_primereact.py`, `npm run lint`, `npm run worker:check`, `tsc --noEmit` y `npm run build:vinext` con `0` errores.
