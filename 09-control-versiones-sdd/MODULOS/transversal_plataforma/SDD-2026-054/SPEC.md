# Especificación del Cambio — `SDD-2026-054`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-054` |
| **Versión objetivo / asociada** | `Sin liberar` (`PATCH`) |
| **Módulo real** | `transversal_plataforma` (impacto directo en `squad_5_secretaria` / `Navbar`) |
| **Squad / Responsable** | Transversal (`frontend/components/ui/`) y Squad 5 (`frontend/modules/landing/`) |
| **RF / RNF / CU vinculados** | `RF-71` (Portal Web Institucional), `RNF-01` (Usabilidad y responsividad móvil) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-27` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `Sí (corrección visual en móvil reportada en caliente; expediente registrado inmediatamente tras la verificación)` |

---

## 2. Problema o Necesidad (Por qué se modifica)

En vista móvil y tablet (`< 1024 px`) del portal público (`http://localhost:3000`), al abrir el menú hamburguesa de `Navbar.tsx`:

1. `SheetContent` (`frontend/components/ui/sheet.tsx`) se renderizaba en línea dentro del árbol DOM de `Navbar.tsx`, cuyo contenedor inmediato tiene `backdrop-blur-md` (`backdrop-blur-lg` al hacer scroll). Conforme a CSS Filter Effects Level 2, un ancestro con `backdrop-filter` establece un *containing block* para descendientes `position: fixed`, atrapando el overlay y el panel lateral dentro de los `56–64 px` de alto del navbar y recortando toda la lista de navegación.
2. En anchos estrechos (`360 px`), los espaciados y tamaños del `Navbar` (`gap-4`, `px-4`, `text-sm`, botón `Admisión 2027` con `px-4` y trigger sin `shrink-0`) dejaban margen ajustado para el botón hamburguesa, y al sacar `SheetContent` vía portal fuera de `.bbd-page nav` se requerían anillos de foco explícitos sobre fondo `#6B1D2F`.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Hacer que `SheetContent` se monte en `document.body` mediante `createPortal` con gestión completa de bloqueo de scroll, foco y cierre con `Escape`, y ajustar el `Navbar` móvil para evitar desbordes o solapamientos entre `360 px` y `768 px` sin alterar la vista de escritorio (`>= 1024 px`).
- **Dentro del alcance:**
  - `frontend/components/ui/sheet.tsx`: portal a `document.body`, guardia SSR (`mounted`), bloqueo de scroll en `body`, captura/retorno de foco, cierre seguro con `Escape` respetando diálogos apilados (`role="dialog"`), anillo de foco en el botón de cierre y `shrink-0` en `SheetHeader`.
  - `frontend/modules/landing/components/Navbar.tsx`: cierre automático del menú al cambiar de ruta, ajustes responsivos `< sm` (`360 px`), `pr-12` en `SheetHeader`, `min-h-0 overscroll-contain` en el cuerpo scrollable y `focus-visible:ring-white/60` en enlaces del drawer.
- **Fuera del alcance:**
  - Cambios en rutas, lógica de negocio, backend, base de datos o vista de escritorio (`>= 1024 px`).
  - Migración de `Sheet` a `Sidebar` de PrimeReact o adición de dependencias.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Compartido) | `frontend/components/ui/sheet.tsx` | Modificado |
| Frontend (Landing / Squad 5) | `frontend/modules/landing/components/Navbar.tsx` | Modificado |
| Documentación SDD | `SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-054/*` | Creado |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (R1):** Al abrir el menú móvil en `360 px` y `768 px` (tanto con `scrollY = 0` como con `scrollY = 400`), `[role="dialog"]` es hijo directo de `document.body`, cubre `100vw × 100vh` y el panel ocupa el alto completo del viewport sin recortes.
2. **CA-02 (R2):** Mientras el drawer está abierto, `document.body.style.overflow === 'hidden'` (restaurándose al cerrar), `Escape` cierra solo si es el último `[role="dialog"]` en el DOM y devuelve el foco al botón disparador, y el clic en el backdrop cierra el drawer.
3. **CA-03 (R3):** En `360 px`, `768 px` y `1280 px` no existe desborde horizontal (`scrollWidth <= innerWidth`), los botones del `Navbar` caben en `360 px`, `X` no se solapa con `SheetHeader` y la vista de escritorio `1280 px` permanece intacta.
4. **CA-04 (Calidad técnica):** `audit_primereact.py`, `npm run lint`, `npx tsc --noEmit` y `npm run build:vinext` terminan con código `0` y sin errores.
