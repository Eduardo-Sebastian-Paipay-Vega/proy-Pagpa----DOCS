# Pruebas — `SDD-2026-030`

Resultados observados el 2026-11-23 en la rama `sebas`, sin commit.

| Prueba | Comando / acción | Resultado |
|---|---|---|
| Tipos frontend | `npx tsc --noEmit -p .` (en `frontend/`) | Sin errores |
| Lint frontend | `npm run lint` | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes personalizadas) |
| Build frontend | `npm run build` | Compilado correctamente |
| Build backend | `npm run build` (en `backend/`) | Sin errores |
| Pruebas backend | `npm test` | 16/16 |
| Escáner anti-mock | `node .claude/skills/mock-free-audit/scripts/scan-mocks.mjs . --strict` | 8 hallazgos, todos dentro del propio script del escáner (`.agents/` y `.claude/skills/`); 0 en `frontend/` y `backend/` |
| Auditor PrimeReact | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | 0 errores, 0 avisos (PrimeReact 10.9.9 instalado, sin uso) |
| Búsqueda manual | `grep -rni "mock\|DemoSimulator\|IS_QA_ENABLED\|simulaci"` en `frontend/{modules,app,components}` | Solo un comentario de diseño ("Mockups") y la mención histórica de la auditoría en `shared/display.ts` |
| Navegador local | `/login`, `/tramites/consulta`, `/contacto`, `/verificar` en `localhost:3000` | Sin simulador ni botón "Usar Mock"; `/contacto` muestra "El calendario cívico aún no está publicado en el portal."; el único error de consola es el 401 esperado de la comprobación de sesión sin cookie |

## No verificado

- Las pantallas de la intranet con sesión iniciada no se recorrieron en el navegador en esta sesión. Su compilación y tipos sí se verificaron.
