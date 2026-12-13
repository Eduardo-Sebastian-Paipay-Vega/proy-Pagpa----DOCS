# Evidencia de Pruebas y Verificación — `SDD-2026-054`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-27` |
| **Rama / Commit evaluado** | `dev` (base `3170092c`, cambios locales sin commit) |
| **Servicios activos** | `next dev` activo en `http://localhost:3000` (PID `34172`) |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` | PrimeReact `10.9.9` (`node_modules`), módulos usados: ninguno |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | Código `0`; 1 aviso preexistente en `squad_2_asistencia/services/kiosco-staff.service.ts:18` (`SYNC_BATCH_CHUNK_SIZE`) |
| Typecheck TS | `frontend/` | `npx tsc --noEmit` | `OK` (`exit 0`) | Sin errores de tipos en todo `frontend/` |
| Build Vinext | `frontend/` | `npm run build:vinext` | `OK` (`Build complete.`, `exit 0`) | Compilación RSC + SSR + cliente completa |
| Build Next.js | `frontend/` | `npm run build` | `No ejecutado` | Puerto `3000` ocupado por `next dev` (PID `34172`); se evitó colisión con `.next` |
| Playwright Chromium (`360×800`, `768×1024`, `1280×720`) | `.` | Script temporal `verify-mobile-navbar.mjs` contra `http://localhost:3000/` | `OK` (`exit 0`) | Ver detalle de métricas en § 3 |

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` | `Cumplido` | En `360×800` (`scrollY=0` y `scrollY=400`): `isBodyDirectChild: true`, `dialogWidth: 360`, `dialogHeight: 800`, `panelWidth: 306`, `panelHeight: 800`, `firstLinkVisible: true`, `admisionVisible: true`. En `768×1024`: `isBodyDirectChild: true`, `dialogWidth: 768`, `dialogHeight: 1024`, `panelHeight: 1024`, `linksCount: 13`. Capturas revisadas visualmente. |
| `CA-02` | `Cumplido` | Al abrir en `360×800`: `bodyOverflow: "hidden"`. Tras `Escape`: `bodyOverflow: ""`, `focusReturnedToTrigger: true`. Al hacer clic en backdrop (`x=10, y=400`): `[role="dialog"]` desmontado (`backdropClosed: true`). |
| `CA-03` | `Cumplido` | `360×800`: `scrollWidth: 360`, `overflowX: false`, `ctaFits: true`, `triggerFits: true` (`triggerRight: 331 <= pillRight: 344`). `768×1024`: `scrollWidth: 768`. `1280×720`: `scrollWidth: 1280`, `overflowX: false`, `triggerDisplay: "none"`, `desktopLinks: 7`. |
| `CA-04` | `Cumplido` | `audit_primereact.py` (`0/0`), `eslint` (`0` errores), `tsc --noEmit` (`0`), `build:vinext` (`Build complete.`). |

---

## 4. Limitaciones o Brechas No Probadas

- `npm run build` (`next build` in-place) no se ejecutó para no corromper la carpeta `.next` del servidor `next dev` activo en el puerto `3000`.
- La interacción de `SheetContent` en `IntranetShell.tsx` y `MapasCalorPanel.tsx` (p. ej. `Dialog` sobre `Sheet`) no se ejercitó en navegador en esta corrida; su comportamiento se verificó por inspección de código (`z-50` y guardia del último `[role="dialog"]` en `Escape`).
