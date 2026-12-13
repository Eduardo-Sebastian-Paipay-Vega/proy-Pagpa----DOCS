# Plan Técnico de Implementación — `SDD-2026-054`

## 1. Estrategia Técnica (Cómo se realizará)

- **Frontend compartido (`frontend/components/ui/sheet.tsx`):** Reutilizar el componente `Sheet` existente (consumido por `Navbar.tsx`, `IntranetShell.tsx` y `MapasCalorPanel.tsx`) renderizando `SheetContent` mediante `createPortal(..., document.body)` con guardia `mounted` para evitar discrepancias SSR/hidratación. Mantener `z-50` para que el orden natural del DOM garantice que un `Dialog` de Radix abierto desde dentro de un `Sheet` (caso `Ficha360Dialog` en `MapasCalorPanel.tsx`) siga quedando por encima.
- **Landing (`frontend/modules/landing/components/Navbar.tsx`):** Ajustar únicamente clases `< sm` en el contenedor interno, logo, acciones y trigger, cerrar `menuOpen` en cambios de `pathname`, añadir `pr-12` a `SheetHeader`, `min-h-0 overscroll-contain` al listado scrollable y `focus-visible:ring-white/60` a los enlaces del drawer.
- **Protocolo PrimeReact Guardian:** Aplicado (G0–G6), confirmando `primereact@10.9.9` en modo `styled` y `0` imports en `frontend/modules/`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `react-dom` (`createPortal`), `lucide-react`, `@/lib/utils`.
- **Impacta a:**
  - `frontend/modules/landing/components/Navbar.tsx` (Portal público, Squad 5).
  - `frontend/modules/intranet/components/IntranetShell.tsx` (Drawer móvil de la intranet, Squad 1).
  - `frontend/modules/squads/squad_4_analitica/components/MapasCalorPanel.tsx` (Sheet de detalle de sección + `Ficha360Dialog`, Squad 4).

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| `Escape` en `Ficha360Dialog` cierra también el `Sheet` subyacente en `MapasCalorPanel` | Media / Media | Comprobar `document.querySelectorAll('[role="dialog"]')` y cerrar solo si `overlayRef.current` es el último diálogo activo |
| Pérdida de foco o scroll de fondo activo al abrir el drawer en móvil | Media / Media | Guardar/restaurar `document.body.style.overflow` y `document.activeElement` al abrir y cerrar |
| Colisión con `.next` si `next dev` está corriendo en `:3000` | Alta / Media | Verificar puerto `3000` antes de `next build`; no matar el proceso del usuario ni ejecutar `next build` in-place sobre `.next` en uso, validando con `tsc --noEmit` + `build:vinext` |

---

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npm run lint && npx tsc --noEmit`
- `cd frontend && npm run build:vinext` (y `npm run build` solo si el puerto `3000` está libre)
- Verificación visual y de teclado en Playwright Chromium contra `http://localhost:3000/` en `360×800`, `768×1024` y `1280×720`.

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `3170092c`
- **Reversión no destructiva recomendada:**
  - Antes de confirmar en commit: `git restore --source 3170092c -- frontend/components/ui/sheet.tsx frontend/modules/landing/components/Navbar.tsx`
  - Si se confirma en un commit: `git revert <commit_hash>`
- **Restricción:** prohibido ejecutar `git reset --hard`, `git push --force` o borrar ramas.
