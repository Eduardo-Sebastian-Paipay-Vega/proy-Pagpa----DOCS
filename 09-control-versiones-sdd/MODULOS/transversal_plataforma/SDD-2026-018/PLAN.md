# Plan Técnico de Implementación — `SDD-2026-018`

## 1. Estrategia Técnica

1. `git merge dev --no-ff --no-commit` para revisar cada conflicto antes de registrar.
2. Vistas `AsistenciaModuleView.tsx` y `CalificacionesModuleView.tsx`: adoptar la versión de `dev` (reescritura a shadcn/ui) y reaplicar la intención de la rama donde ahora vive la lógica (capa de servicios).
3. Documentos SDD: conservar ambas historias (regla de solo adición) y renumerar el expediente transversal a `SDD-2026-017`.
4. Commits separados: merge, corrección funcional y documentación/pruebas, para poder revertirlos de forma independiente.

## 2. Dependencias e Impacto Cruzado

- `POST /api/v1/attendance/sync-batch` acepta hasta 1000 registros y hace upsert `ON CONFLICT (matricula_id, fecha)`, lo que hace seguro reintentar un lote.
- `@playwright/test` está declarado en `frontend/package.json` desde `dev`; por eso la suite se ubica en `frontend/`.

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Lockfile regenerado en Windows sin dependencias opcionales de otras plataformas rompe `npm ci` en Linux | Alta / Alto | Se revirtió `frontend/package-lock.json`; no se commitea |
| `next build` en paralelo con `next dev` corrompe `.next` | Media / Medio | Se detuvo el servidor dev durante el build |
| k6 contra Supabase compartido afecta a otros squads | Baja / Medio | Sin JWT no hay escrituras; solo lecturas públicas durante 45 s |
| Renumerar el expediente rompe enlaces | Media / Bajo | Reemplazo acotado a archivos exclusivos de la rama; verificación con `grep` |

## 4. Plan de Pruebas Previsto

Lint y build del frontend, `tsc --noEmit`, auditor PrimeReact, lint y pruebas del backend, M8 y BD, E2E con Playwright y carga con k6 contra los servidores locales.

## 5. Estrategia de Reversión en Git

- Corrección del kiosco: `git revert 6f213c7`.
- Documentación y pruebas: `git revert <commit de documentación>`.
- Merge: `git revert -m 1 6303a8f` (no usar `reset --hard` ni force push).
