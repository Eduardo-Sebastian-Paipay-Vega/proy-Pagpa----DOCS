# Plan Técnico — `SDD-2026-045` (`SDD-2026-010`)

## 1. Estrategia por Fases
1. **Fase 1 (Auditoría):** Inventario de `app/(landing)/layout.tsx`, `page.tsx`, las 8 vistas en `modules/landing/views/` y las 3 vistas públicas en `modules/squads/squad_5_secretaria/components/`, verificando Tailwind v3.4.17 y `data-testid`.
2. **Fase 2 (Primitivas):** Crear `InstitutionalPageHeader.tsx` y `SectionContainer.tsx` (`SectionContainer`, `SectionHeading`, `FadeUp`) en `frontend/modules/landing/components/` y mover `<LandingAndeanPatternBackground />` a `app/(landing)/layout.tsx`.
3. **Fase 3 (Migración por lotes):**
   - **Lote A:** `/por-que-elegirnos`, `/niveles`, `/servicios`, `/admision`.
   - **Lote B:** `/noticias`, `/noticias/[slug]`, `/testimonios`, `/contacto`.
   - **Lote C:** `/tramites/consulta`, `/verificar`, `/verificar/[token]`, `/verificar/credencial/[codigo]`.
4. **Fase 4 (Verificación y Registro):** Ejecutar `npm run lint`, `npx tsc --noEmit`, `npm run build` y registrar el expediente en `SDD_VERSIONES/`.

## 2. Riesgos y Mitigación
- **Regresión en `/`:** Verificar que `HeroSection` (`z-10`) cubra limpiamente `LandingAndeanPatternBackground` (`z-0`).
- **Ruptura de E2E o lógica RF-60:** Conservar intactos todos los `data-testid`, validaciones Zod, `TurnstileField`, `window.print()` y redirección de credenciales de 48 hex.
- **Reversión segura en Git:** `git checkout -- frontend/app/(landing)/ frontend/modules/landing/ frontend/modules/squads/squad_5_secretaria/components/Public*.tsx` y eliminación de los dos componentes nuevos si fuera necesario.
