# Registro de Implementación — `SDD-2026-054`

## 1. Resumen de lo Implementado

Se corrigió el recorte del menú lateral móvil en el portal público provocado por el *containing block* de `backdrop-blur-md`/`backdrop-blur-lg` en `Navbar.tsx` sobre `SheetContent` renderizado en línea. `SheetContent` ahora se monta en `document.body` mediante `createPortal`, bloquea el scroll del fondo mientras está abierto, mueve y restaura el foco, y gestiona la tecla `Escape` respetando diálogos apilados. En `Navbar.tsx` se ajustaron los espaciados `< sm` para `360 px`, el cierre automático al navegar y los anillos de foco del drawer.

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `frontend/components/ui/sheet.tsx` | `createPortal(..., document.body)` con estado `mounted`, bloqueo/restauración de `document.body.style.overflow`, captura/retorno de foco (`panelRef`, `previouslyFocused`), guardia de apilamiento `[role="dialog"]` en `Escape`, anillo `focus-visible` en botón cerrar y `shrink-0` en `SheetHeader`. |
| Modificado | `frontend/modules/landing/components/Navbar.tsx` | `setMenuOpen(false)` al cambiar `pathname`; ajustes `< sm` (`gap-2 sm:gap-4`, `px-3 sm:px-6`/`px-3 sm:px-5`, `min-w-0`, logo `h-7 w-7 sm:h-8 sm:w-8`, `text-xs sm:text-base`, botón `Admisión 2027` `text-[11px] sm:text-sm px-2.5 sm:px-4 gap-1 sm:gap-2`, `shrink-0` en acciones y trigger); `pr-12` en `SheetHeader`, `min-h-0 overscroll-contain` en cuerpo del drawer y `focus-visible:ring-white/60` en enlaces. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Se conservó `z-50` en `SheetContent` (sin elevar a `z-[60]`) para mantener compatibilidad con `MapasCalorPanel.tsx`, donde un `Dialog` de Radix (`z-50`) puede abrirse encima del `Sheet`. Al estar al final de `document.body`, `z-50` supera igualmente a `Navbar` (`z-50`) y `LandingScrollBar` (`z-50`).
- No se modificaron vistas de escritorio (`>= 1024 px`), contratos OpenAPI ni migraciones SQL.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `3170092c` |
| **Commit del cambio** | Pendiente de commit local |
| **Comando de comparación** | `git diff -- frontend/components/ui/sheet.tsx frontend/modules/landing/components/Navbar.tsx` |
| **Comando de reversión segura** | `git restore --source 3170092c -- frontend/components/ui/sheet.tsx frontend/modules/landing/components/Navbar.tsx` |
