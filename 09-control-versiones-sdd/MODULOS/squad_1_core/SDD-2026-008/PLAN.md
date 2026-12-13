# Plan Técnico de Implementación — `SDD-2026-008`

## 1. Estrategia Técnica (Cómo se realizará)

- **Contratos, Mocks y Servicio Dual (`school-audit.types.ts`, `school-audit.mock.ts`, `school-audit.service.ts`):**
  - Modelar `InstitutionConfig`, `SiteItem`, `AcademicYearItem`, `AcademicPeriodItem`, `GradeSectionItem`, `NonSchoolDayItem`, `GradingScaleItem`, `NotificationItem`, `NotificationPreferenceItem`, `AuditLogItem` y `HashChainVerificationResult`.
  - Conectar `school-audit.service.ts` con `useCoreSession().request` y `useCoreSession().download` cuando `mode === 'real'` y resolver en memoria cuando `mode === 'mock'` (o como fallback de lectura si el backend no está activo localmente).
- **Vistas Modulares 100% `shadcn/ui`:**
  - `SchoolConfigPanel.tsx` (Pantalla 17)
  - `GradingScalesPanel.tsx` (Pantalla 18)
  - `NotificationsCenterPanel.tsx` (Pantalla 19)
  - `AuditChainPanel.tsx` (Pantalla 20)
  - `Squad1ConfigDemoSimulator.tsx`
- **Limpieza Total de `CoreModuleView.tsx`:**
  - Reemplazar `SchoolPanel`, `NoticesPanel` y `AuditPanel` en `CoreModuleView.tsx` por `<SchoolConfigPanel />`, `<GradingScalesPanel />`, `<NotificationsCenterPanel />` y `<AuditChainPanel />`, dejando 0 imports de `primereact` en `squad_1_core`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/squads/squad_1_core/SessionProvider.tsx`, `frontend/components/ui/*`.
- **Impacta a:** `frontend/modules/squads/squad_1_core/CoreModuleView.tsx`, nuevas rutas en `frontend/app/(intranet)/intranet/` y `frontend/modules/intranet/mocks/hub.mock.ts`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Aprobación de escala `DUAL_VIGESIMAL` rechazada por regla de negocio D-16 en backend | Media / Media | Mostrar badge informativo sobre la restricción D-16 en escalas duales y permitir aprobar escalas `LITERAL` en modo `API Real` o previsualizar ambos flujos en modo `Simulación Frontend`. |

---

## 4. Plan de Pruebas Previsto

- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/modules/squads/squad_1_core/CoreModuleView.tsx`
