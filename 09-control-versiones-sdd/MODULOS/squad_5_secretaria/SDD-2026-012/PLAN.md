# Plan de Implementación — `SDD-2026-012`

## 1. Estrategia

Mismo patrón Frontend-First del Squad 4: contratos → mocks → servicio dual (`createApiDataSource(request)` / `getMockDataSource()`) → store QA sin Provider (`useSyncExternalStore`, modo forzado a `api` fuera de desarrollo) → hook `useSecretariaResource` → paneles → rutas delgadas.

## 2. Dependencias

- `useCoreSession().request` (Squad 1) para la API real.
- Primitivas `frontend/components/ui/*` (`dialog`, `tabs`, `table`, `select`, `checkbox`, `textarea`, `alert`, `badge`, `card`).
- Verificador público `/verificar/[token]` (`SDD-2026-003`): se le añade la consulta al registro local de la simulación.

## 3. Riesgos

| Riesgo | Mitigación |
|---|---|
| Tipos de documento sin equivalente en el enum del backend | Mapa `DOC_TYPE_TO_BACKEND`; `REPORTE_ASISTENCIA` bloqueado en API real con aviso |
| Exposición de DNI (Ley N.° 29733) | `maskDocument()` en todos los mapeos; `null` → `****—` |
| Quitar `PrimeProvider` del layout raíz | Ningún componente PrimeReact queda en la app (auditor: "Módulos usados: ninguno"); se conservan `primeicons.css` y `unsch-lara.css` para no alterar estilos globales |
| Simulación filtrándose a producción | `IS_QA_ENABLED = NODE_ENV === 'development'`; el simulador devuelve `null` fuera de desarrollo |

## 4. Pruebas previstas

`npx tsc --noEmit`, `npm run lint`, auditor PrimeReact y recorrido en navegador con sesión simulada SECRETARIA (emisión en lote, vista previa, verificación cruzada, derivación, aprobación de certificado, lote SIAGIE, 375 px).

## 5. Reversión

Sin commit: `git restore --source f1d89cdf -- frontend/modules/squads/squad_5_secretaria/SecretariaModuleView.tsx frontend/modules/squads/squad_5_secretaria/services/verification.service.ts frontend/modules/squads/index.ts frontend/modules/intranet/ frontend/modules/shared/prime/ frontend/app/layout.tsx` y borrar los archivos nuevos listados en `SPEC.md`. Con commit: `git revert <commit_SDD-2026-012>`.
