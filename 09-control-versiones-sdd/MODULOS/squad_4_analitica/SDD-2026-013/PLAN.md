# Plan Técnico de Implementación — `SDD-2026-013`

## 1. Estrategia Técnica
- Arquitectura feature-first, igual que el Squad 3 (`SDD-2026-001`):
  - carpetas `types/`, `utils/`, `mocks/`, `services/`, `state/`, `hooks/` y `components/`;
  - rutas App Router delgadas que solo montan el panel.
- `services/analitica.service.ts` traduce las respuestas snake_case a modelos de vista. Si la API no expone un dato, el campo queda en `null` y no se inventa.
- `useAnaliticaResource` recarga al cambiar entre API y simulación y descarta respuestas de la fuente anterior.
- La asistencia por sección se calcula con `/attendance/risk-dropout`, agregando por nivel, grado y sección. Una caché de 5 s evita repetir la consulta cuando el tablero pide el mapa y las alertas a la vez.
- `components/ui/sheet.tsx` recibe dos props opcionales (`closeLabel`, `closeButtonClassName`). Así el `Sheet` sirve también como panel claro; el menú lateral conserva sus valores por defecto.

## 2. Dependencias e Impacto Cruzado
- Consume `useCoreSession` (Squad 1) y los endpoints existentes de analítica.
- `hub.mock.ts` (intranet) suma 5 entradas al grupo del Squad 4.
- `sheet.tsx` es compartido; el cambio es retrocompatible.

## 3. Riesgos y Mitigación
| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Escrituras reales al probar citas o SSU | Media / Media | Las escrituras se probaron solo en simulación; en API real solo se hicieron lecturas |
| Tabla de 1 010 alumnos lenta | Media / Baja | Paginación de 50 filas en la vista de deserción |
| Identificador no UUID en `/radar-360` provoca un 500 | Media / Baja | Validación `isUuid` en el adaptador antes de llamar |
| Superposición con la barra QA del hub | Alta / Baja | Simulador en `bottom-24` |

## 4. Plan de Pruebas Previsto
`npx tsc --noEmit`, `npm run lint`, auditor PrimeReact, recorrido en navegador con la cuenta DOCENTE de QA (API real, solo lectura) y simulación frontend.

## 5. Estrategia de Reversión en Git
`git revert <hash_commit>`. Antes del commit: `git restore` de los archivos modificados y eliminar los archivos nuevos listados en `IMPLEMENTACION.md`.
