# Registro de Implementación — `SDD-2026-008`

## 1. Resumen de lo Implementado

Se desacoplaron y migraron íntegramente a **shadcn/ui** las 4 pantallas restantes del **Squad 1 — Core y Seguridad (Bloque 2B)** bajo el protocolo **Audit-First & Frontend-First (Zero-Overwrite)**, dejando **0 importaciones de `primereact`** en toda la carpeta `frontend/modules/squads/squad_1_core/`:

- **Pantalla 17 (`/intranet/configuracion/anio-escolar` — `SchoolConfigPanel.tsx`):**
  - 5 sub-pestañas interactivas (`Tabs` de `shadcn/ui`) para:
    1. **Año Lectivo y Bimestres/Trimestres (`RF-11`, `RF-12`):** Apertura de ciclos escolares, activación de año lectivo vigente con `Dialog` de confirmación (`POST /api/v1/school/years/:id/activate`), programación de bimestres/trimestres con fecha límite de carga de notas y cierre definitivo de periodo con `Dialog` de advertencia criptográfica (`POST /api/v1/school/periods/:id/close`).
    2. **Grados, Secciones y Aforos (`RF-14`):** Tabla de aulas por nivel (`INICIAL`, `PRIMARIA`, `SECUNDARIA`) con barra de ocupación (`matriculadosActuales / aforoMaximo`) y alta de nuevas secciones (`POST /api/v1/school/years/:id/sections`).
    3. **Sedes Multi-Tenant (`RF-10`):** Gestión de locales escolares (`GET/POST /api/v1/school/sites`) y activación/desactivación operativa con `Switch` (`PATCH /api/v1/school/sites/:id`).
    4. **Días No Lectivos:** Calendario de feriados nacionales, jornadas UNSCH y suspensiones (`GET/POST /api/v1/school/years/:id/non-school-days`).
    5. **Membrete Institucional (`RF-07`):** Edición de parámetros oficiales (`GET/PATCH /api/v1/school/institution`) con vista previa en vivo del encabezado PDF consumido por el Squad 5.
- **Pantalla 18 (`/intranet/configuracion/escalas` — `GradingScalesPanel.tsx`):**
  - Tarjetas comparativas de la escala oficial CNEB (`AD: 18–20`, `A: 14–17`, `B: 11–13`, `C: 00–10`), creación de propuestas en estado `BORRADOR` (`POST /api/v1/school/years/:id/scales`) y flujo de aprobación oficial con `Dialog` para registrar la resolución o sustento normativo (`POST /api/v1/school/scales/:id/approve` — `RF-13`).
- **Pantalla 19 (`/intranet/notificaciones` — `NotificationsCenterPanel.tsx`):**
  - Bandeja personal con filtros (`Todas`, `No leídas`), confirmación individual y masiva de lectura (`PATCH /api/v1/notifications/:id/read`), formulario de emisión de avisos institucionales (`POST /api/v1/notifications` con búsqueda de destinatarios desde `listStaffUsers`) y switches de preferencias de correo electrónico por categoría (`PUT /api/v1/notifications/preferences/:category`, con bloqueo obligatorio de la categoría `SEGURIDAD` por Ley N.° 29733 — `RF-76`).
- **Pantalla 20 (`/intranet/auditoria` — `AuditChainPanel.tsx`):**
  - Bitácora inmutable de auditoría (`GET /api/v1/audit/logs`) con filtros forenses por módulo/acción, IP y rango de fechas, visualización monoespaciada (`tabular-nums`) de eslabones `hashPrevio → hashActual`, modal `Dialog` comparativo lado a lado de `payloadAnterior` vs `payloadNuevo`, botón **"Verificar Integridad de Cadena SHA-256"** (`GET /api/v1/audit/verify-chain` — `RF-66`) con dictamen visual (`Cadena Íntegra` vs `Ruptura Criptográfica Detectada`) y exportación oficial en PDF (`GET /api/v1/audit/export.pdf` — `RF-67`).

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `frontend/components/ui/alert.tsx`, `frontend/components/ui/badge.tsx` | Incorporación de la variante institucional `success` (`#0E5E4F`). |
| Creado | `frontend/modules/squads/squad_1_core/types/school-audit.types.ts` | Contratos `InstitutionConfig`, `SiteItem`, `AcademicYearItem`, `AcademicPeriodItem`, `NonSchoolDayItem`, `GradeSectionItem`, `GradingScaleItem`, `NotificationItem`, `NotificationPreferenceItem`, `AuditLogItem`, `HashChainVerificationResult`. |
| Creado | `frontend/modules/squads/squad_1_core/mocks/school-audit.mock.ts` | Datos realistas de los Planteles "Guamán Poma de Ayala" (UNSCH), rangos CNEB `MOCK_CNEB_DEFAULT_RANGES` y escenarios de cadena SHA-256 íntegra y corrupta. |
| Creado | `frontend/modules/squads/squad_1_core/services/school-audit.service.ts` | Servicio adaptador dual (`API Real` + `Simulación Frontend`) para `school.routes.ts`, `notifications.routes.ts` y `audit.routes.ts`. |
| Creado | `frontend/modules/squads/squad_1_core/components/Squad1ConfigDemoSimulator.tsx` | Barra flotante QA (`NODE_ENV === 'development'`) para alternar `API Real` / `Simulación Frontend` y disparar pruebas de cadena SHA-256 íntegra o con ruptura. |
| Creado | `frontend/modules/squads/squad_1_core/components/SchoolConfigPanel.tsx` | Pantalla 17 (Año Escolar, Periodos, Grados/Secciones/Aforos, Sedes Multi-Tenant, Días No Lectivos y Membrete Oficial). |
| Creado | `frontend/modules/squads/squad_1_core/components/GradingScalesPanel.tsx` | Pantalla 18 (Escalas de Calificación CNEB Dual Literal/Vigesimal `RF-13`). |
| Creado | `frontend/modules/squads/squad_1_core/components/NotificationsCenterPanel.tsx` | Pantalla 19 (Bandeja de Notificaciones Internas, Emisión de Avisos y Preferencias de Correo `RF-76`). |
| Creado | `frontend/modules/squads/squad_1_core/components/AuditChainPanel.tsx` | Pantalla 20 (Bitácora Inmutable `logs_auditoria`, Verificador Matemático de Cadena SHA-256 `RF-66`, Diff JSON y Exportación PDF `RF-67`). |
| Creado | `frontend/app/(intranet)/intranet/configuracion/anio-escolar/page.tsx` | Ruta dedicada Pantalla 17. |
| Creado | `frontend/app/(intranet)/intranet/configuracion/escalas/page.tsx` | Ruta dedicada Pantalla 18. |
| Creado | `frontend/app/(intranet)/intranet/notificaciones/page.tsx` | Ruta dedicada Pantalla 19. |
| Creado | `frontend/app/(intranet)/intranet/auditoria/page.tsx` | Ruta dedicada Pantalla 20. |
| Modificado | `frontend/modules/squads/squad_1_core/CoreModuleView.tsx` | Eliminación total de imports de `primereact/*` e integración de las 8 pantallas del Squad 1 (Bloques 2A y 2B) con `Tabs` de `shadcn/ui`. |
| Modificado | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Inclusión de las 4 rutas granulares del Bloque 2B en el Sidebar y breadcrumbs. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Con el reemplazo de `SchoolPanel`, `NoticesPanel` y `AuditPanel` en `CoreModuleView.tsx`, el módulo completo `frontend/modules/squads/squad_1_core/` queda con **0 dependencias de `primereact`**, operando al 100% sobre primitivas `shadcn/ui` y preservando todas las rutas reales del backend.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/modules/squads/squad_1_core/ frontend/app/(intranet)/intranet/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/modules/squads/squad_1_core/CoreModuleView.tsx` |
