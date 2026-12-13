# Evidencia de Pruebas y Verificación — `SDD-2026-001`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | 2026-11-21 |
| **Rama / Commit evaluado** | `claude/determined-gauss-nm5vo5` sobre base `b28e9b5` (árbol de trabajo con los cambios finales) |
| **Servicios activos** | Sin BD ni backend vivos. Node 22.23.5. `next dev` para inspección de UI |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Auditor PrimeReact | `.` | `python3 -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` | Se usó `python3` (no existe el lanzador `py` en Linux) |
| Imports PrimeReact Squad 3 | `.` | `grep -rn primereact frontend/modules/squads/squad_3_calificaciones \| wc -l` | `0` | CA-01 |
| TypeScript | `frontend/` | `npx tsc --noEmit` | `OK` (exit 0) | |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 4 avisos` | Los 4 avisos son preexistentes (`app/layout.tsx`, `modules/landing/components/Home.tsx`) |
| Build Frontend | `frontend/` | `npm run build` | `OK` — 27 rutas, incluidas las 5 nuevas | |
| Motor puro | scratchpad | `npx tsc --strict … utils/cneb-scale.ts utils/excel-template.ts mocks/calificaciones.mock.ts` + `node run.cjs` | `9 pruebas OK` | Umbrales, representativos, parseo RF-46, redondeo, promedio incompleto, enmascarado, mocks, CSV ida y vuelta, semáforo |
| UI (Playwright) | scratchpad | `node ui-check.cjs` contra `next dev` en modo Simulación (sesión interceptada) | Ver §3 | Escritorio 1440×900 y móvil 390×844 |
| Backend / BD / Contratos | — | — | `No aplica` | Sin cambios en esas capas |

Las pruebas del motor puro detectaron un comentario erróneo en `roundHalfUp` (documentaba 17.4999999 → 17); se corrigió el comentario, no el comportamiento.
La inspección de UI detectó y se corrigieron: desbordamiento horizontal en móvil (255–742 px) y clave React duplicada `mock-rect-1` (doble efecto de StrictMode).

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` | Cumplido | grep = 0; auditor 0 errores |
| `CA-02` | Cumplido (revisión de código) | `services/calificaciones.service.ts` → `createApiDataSource`; no ejercitado contra backend vivo |
| `CA-03` | Cumplido | Playwright: `Enter` 0:0→1:0, `Tab` →1:1, `ArrowUp` →0:1; estado "Cambios en cola · debounce 400 ms" → "Guardado hh:mm:ss"; `25` → `aria-invalid=true`; `Esc` restaura; Bimestre I cerrado → `readonly` |
| `CA-04` | Cumplido | 9 aserciones; captura: fila (20×1.5+19+19+13)/4.5 = 18 → AD; "ad" → 19 |
| `CA-05` | Cumplido | Planilla y portal muestran `****NNNN` |
| `CA-06` | Cumplido (revisión de código) | `IS_QA_ENABLED`; build de producción no ejercitado en navegador |
| UI general | Cumplido | 12 combinaciones ruta×viewport con 0 px de desbordamiento, 0 errores de consola, 0 llamadas `/api/v1` inesperadas en modo simulación |

---

## 4. Limitaciones o Brechas No Probadas

- No se probó contra backend/PostgreSQL reales: el modo API real (contratos `celdas`, periodos, publicación, cierre, importación, portal del apoderado) se validó solo por revisión de código y tipos.
- No hay suite de pruebas automatizadas en `frontend/` (sin runner configurado); las aserciones se ejecutaron ad hoc fuera del repositorio.
- No se midió FPS instrumentalmente; el diseño (memo por fila/celda) se verificó por código e interacción manual automatizada.
