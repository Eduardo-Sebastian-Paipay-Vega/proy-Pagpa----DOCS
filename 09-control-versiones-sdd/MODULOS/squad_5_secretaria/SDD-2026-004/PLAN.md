# Plan Técnico de Implementación — `SDD-2026-004`

## 1. Estrategia Técnica (Cómo se realizará)

- **Normalización Backend↔Frontend (`mesa-partes.types.ts` y `mesa-partes.service.ts`):**
  - El endpoint `POST /api/v1/public/mesa-partes/submit` en `backend/src/routes/portal.routes.ts` recibe `{ codigoModular, tipo, asunto, descripcion, solicitanteNombre, solicitanteDni, solicitanteEmail, solicitanteTelefono }`. En `mesa-partes.service.ts`, mapeamos `SUGERENCIA -> SOLICITUD` para el enum del backend cuando se envía en modo `API Real` y enviamos los 8 primeros dígitos si es RUC/CE o el DNI exacto de 8 dígitos en `solicitanteDni`.
  - El endpoint `GET /api/v1/public/mesa-partes/track/:codigo` devuelve `estado` (`REGISTRADO`, `DERIVADO`, `EN_ATENCION`, `OBSERVADO`, `RESPONDIDO`, `ARCHIVADO`); lo normalizamos a los 5 estados visuales canónicos (`REGISTRADO | EN_REVISION | DERIVADO | ATENDIDO | OBSERVADO`).
- **Interfaz Pública (`PublicMesaPartesView.tsx` y `MesaPartesDemoSimulator.tsx`):**
  - Construcción con primitivas de `frontend/components/ui/` (`Card`, `Badge`, `Button`, `Input`, `Label`, `Checkbox`, `Alert`, `Separator`, `Form`) y paleta institucional (`#4F000B` borgoña, `#FAF7F3` marfil, `#AF8846` dorado).

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/shared/api/client.ts` (`publicGet`, `publicPost`), `frontend/components/ui/*`, `react-hook-form`, `zod`, `@hookform/resolvers/zod`.
- **Impacta a:** `frontend/app/(landing)/tramites/consulta/page.tsx` y `frontend/app/(landing)/contacto/page.tsx`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Consulta de códigos de demostración (`EXP-2026-00042`, `EXP-2026-00089`, `EXP-2026-00095`) sin BD activa | Media / Media | Si `publicGet` lanza error al consultar uno de los 3 códigos oficiales de demostración, resolver con el catálogo de `mesa-partes.mock.ts` para garantizar demostración fluida. |
| Desajuste de hidratación SSR/CSR por lectura de `useSearchParams()` | Media / Media | Envolver `<PublicMesaPartesView />` dentro de `<Suspense>` en `tramites/consulta/page.tsx` y montar `MesaPartesDemoSimulator` con guardia `mounted`. |

---

## 4. Plan de Pruebas Previsto

- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/app/(landing)/contacto/page.tsx` y eliminación de `frontend/app/(landing)/tramites/` y `frontend/modules/squads/squad_5_secretaria/{types,mocks,services,components}/*mesa-partes*`.
