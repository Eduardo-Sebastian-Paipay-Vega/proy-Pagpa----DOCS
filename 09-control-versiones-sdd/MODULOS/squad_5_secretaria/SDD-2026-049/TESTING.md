# Evidencia de Verificación — `SDD-2026-049`

**Fecha:** 2026-11-27  
**Rama:** `dev`

| Compuerta | Comando | Resultado observado |
|---|---|---|
| Auditor PrimeReact | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` (PrimeReact `10.9.9`) |
| Typecheck | `npx tsc --noEmit` (en `frontend/`) | Código `0`, sin errores |
| Lint | `npm run lint` (en `frontend/`) | Código `0`, `0` errores (`1` aviso preexistente en `squad_2_asistencia/services/kiosco-staff.service.ts`) |
| Build Next.js | `npm run build` (en `frontend/`) | Código `0`, `77/77` páginas estáticas; `/proyecto`, `/proyecto/intranet`, `/proyecto/app-asistencias` y `/proyecto/equipo` generadas como `○ (Static)` |
| Build Vinext | `npm run build:vinext` (en `frontend/`) | Código `0`, `Build complete` con las 4 rutas incluidas |
| Regresión SEO | `node --test tests/seo/seo.test.mjs` | `13/13` pruebas aprobadas (`0` fallos, `0` omitidas) |
| Inspección visual en navegador (~360 / ~768 / ~1280 px) | — | **Pendiente / no ejecutada en esta sesión** |
