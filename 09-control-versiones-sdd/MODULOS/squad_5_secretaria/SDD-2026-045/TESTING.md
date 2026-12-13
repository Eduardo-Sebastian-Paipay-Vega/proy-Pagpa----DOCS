# Evidencias de Pruebas — `SDD-2026-045` (`SDD-2026-010`)

> Resultados observados el 2026-11-27 tras la edición final del código.

## 1. Calidad técnica y compilación (`frontend/`)

| Comando | Resultado | Notas |
|---|---|---|
| `npm run lint` (`eslint .`) | **Exit 0** (`0 errors`, `1 warning`) | El único aviso es preexistente y ajeno al alcance (`SYNC_BATCH_CHUNK_SIZE` en `squad_2_asistencia/services/kiosco-staff.service.ts`). |
| `npx tsc --noEmit` | **Exit 0** | 0 errores de tipado en todo el proyecto. |
| `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | **Exit 0** (`0 error(es), 0 aviso(s)`) | Sin imports de PrimeReact en `frontend`. |
| `npm run build:vinext` (`vite build`) | **Exit 0** (`Build complete.`) | Entornos `rsc`, `ssr` y `client` compilados limpiamente; todas las rutas de `app/(landing)` (`/`, `/admision`, `/contacto`, `/niveles`, `/noticias`, `/noticias/:slug`, `/por-que-elegirnos`, `/servicios`, `/testimonios`, `/tramites/consulta`, `/verificar`, `/verificar/:token`, `/verificar/credencial/:codigo`) incluidas en el árbol de salida. |
| `npm run build` (`next build` in-place) | **Compiló (`✓ Compiled successfully`), falló en `Collecting page data`** | Compilación y chequeo de tipos exitosos, pero falló con `[Error: Invariant: no direct app page entry found for /_not-found]` debido a escritura concurrente sobre `frontend/.next` por procesos `next dev` activos en el entorno (condición documentada también en `SDD-2026-044`). |

## 2. Alcance y preservación

- Verificado con `git diff --stat`: cero ediciones en `app/(intranet)`, `app/kiosco`, `app/(system)`, servicios (`*.service.ts`, `*.server.ts`) o `backend/`.
- Todos los `data-testid` de `PublicMesaPartesView.tsx` (`expediente-error`, `expediente-not-found`, `expediente-tracking-card`, `expediente-official-response`, `mesa-partes-receipt`, `generated-expediente-code`, `generated-tracking-code`) y `PublicQrVerifierView.tsx` (`certificate-verify-error`, `certificate-authentic-card`, `sha256-hash-value`, `certificate-invalid-card`) conservados intactos.

## 3. Pendiente

- Inspección visual en navegador (desktop `1440px` y móvil `375px`) y ejecución de pruebas E2E contra servidor activo no realizadas en esta sesión.
