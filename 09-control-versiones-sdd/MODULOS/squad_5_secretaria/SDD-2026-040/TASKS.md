# Tareas — `SDD-2026-040`

- [x] **T1:** Auditar `frontend/app/(landing)/page.tsx` y las 7 secciones claras bajo el Hero.
- [x] **T2:** Crear `LandingAndeanPatternBackground.tsx` (guardas textiles + 7 bandas pareadas + parallax scroll) y exportarlo en `frontend/modules/landing/index.ts`.
- [x] **T3:** Montar `<LandingAndeanPatternBackground />` en `frontend/app/(landing)/page.tsx` sobre `bg-[#FCFBF9]` preservando `lg:sticky`.
- [x] **T4:** Actualizar las 7 secciones claras a `bg-transparent` retirando `<SubtleAndeanPattern />` sin tocar textos, botones, tarjetas, navbar ni footer.
- [x] **T5:** Ejecutar `audit_primereact.py`, `lint`, `worker:check`, `tsc --noEmit` y `build:vinext` y cerrar expediente SDD.
