# Especificación del Cambio — `SDD-2026-008`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-008` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_1_core` (`frontend/modules/squads/squad_1_core/`, `frontend/app/(intranet)/intranet/`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-07`, `RF-10`, `RF-11`, `RF-12`, `RF-13`, `RF-14`, `RF-65`, `RF-66`, `RF-67`, `RF-68`, `RF-76` / `CU-USR-03`, `CU-USR-09`, `CU-INS-01` al `05`, `CU-AUD-01` al `04` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. Los paneles restantes de `frontend/modules/squads/squad_1_core/CoreModuleView.tsx` (`SchoolPanel`, `NoticesPanel`, `AuditPanel`) utilizaban controles de PrimeReact (`DataTable`, `Column`, `InputText`, `Button`).
2. `AuditPanel` no incluía un botón interactivo ni dictamen visual para el verificador matemático de integridad de cadena hash SHA-256 (`GET /api/v1/audit/verify-chain` — `RF-66`) ni un visor comparativo (`Dialog`) del `payload_anterior` vs `payload_nuevo`.
3. Faltaban las 4 rutas granulares dedicadas:
   - `/intranet/configuracion/anio-escolar` (Pantalla 17)
   - `/intranet/configuracion/escalas` (Pantalla 18)
   - `/intranet/notificaciones` (Pantalla 19)
   - `/intranet/auditoria` (Pantalla 20)

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Desacoplar y migrar a **shadcn/ui** las Pantallas 17, 18, 19 y 20 del **Squad 1 (Bloque 2B)** bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), dejando **0 importaciones de `primereact`** en toda la carpeta `frontend/modules/squads/squad_1_core/`.
- **Dentro del alcance:**
  - `frontend/modules/squads/squad_1_core/types/school-audit.types.ts`, `mocks/school-audit.mock.ts` y `services/school-audit.service.ts`.
  - Componentes modulares:
    - `SchoolConfigPanel.tsx` (Pantalla 17): Sub-pestañas para Año Lectivo y Periodos Bimestrales/Trimestrales (con confirmación en `Dialog` para activar año y cerrar periodo), Grados/Secciones y Aforos, Sedes Multi-Tenant, Días No Lectivos y Membrete Institucional.
    - `GradingScalesPanel.tsx` (Pantalla 18): Tabla comparativa de rangos CNEB (`AD: 18–20`, `A: 14–17`, `B: 11–13`, `C: 00–10`), creación de escalas y aprobación oficial (`POST /api/v1/school/scales/:id/approve`).
    - `NotificationsCenterPanel.tsx` (Pantalla 19): Bandeja con filtro (`Todas`, `No leídas`), marcado de lectura, formulario de emisión (`notifications:send`) y switches de preferencias por correo (`PUT /api/v1/notifications/preferences/:category`).
    - `AuditChainPanel.tsx` (Pantalla 20): Filtros por módulo/acción/DNI/IP/rango de fechas, tabla `Table` con hashes SHA-256 (`tabular-nums`), modal comparativo JSON (`payloadAnterior` vs `payloadNuevo`), verificador matemático de cadena SHA-256 (`GET /api/v1/audit/verify-chain`) y exportación PDF (`download('/audit/export.pdf')`).
    - `Squad1ConfigDemoSimulator.tsx`: Barra flotante QA en `NODE_ENV === 'development'`.
  - Nuevas rutas en `frontend/app/(intranet)/intranet/`:
    - `configuracion/anio-escolar/page.tsx`
    - `configuracion/escalas/page.tsx`
    - `notificaciones/page.tsx`
    - `auditoria/page.tsx`
  - Limpieza final de `CoreModuleView.tsx` (100% `shadcn/ui`, `0` imports de `primereact`).

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Squad 1 Types/Mocks/Services) | `frontend/modules/squads/squad_1_core/{types/school-audit.types.ts,mocks/school-audit.mock.ts,services/school-audit.service.ts}` | Crear |
| Frontend (Squad 1 Componentes) | `frontend/modules/squads/squad_1_core/components/{SchoolConfigPanel,GradingScalesPanel,NotificationsCenterPanel,AuditChainPanel,Squad1ConfigDemoSimulator}.tsx` | Crear |
| Frontend (Squad 1 Vista Integrada) | `frontend/modules/squads/squad_1_core/CoreModuleView.tsx` | Modificar (eliminar todos los imports de `primereact/*`) |
| Frontend (Rutas App Router) | `frontend/app/(intranet)/intranet/{configuracion/anio-escolar/page.tsx,configuracion/escalas/page.tsx,notificaciones/page.tsx,auditoria/page.tsx}` | Crear |
| Frontend (Navegación Intranet) | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Cero PrimeReact en `squad_1_core`):** Ningún archivo dentro de `frontend/modules/squads/squad_1_core/` importa de `primereact/*`.
2. **CA-02 (Preservación 100% de Endpoints Reales):** `school-audit.service.ts` conserva todas las llamadas reales a `school.routes.ts`, `notifications.routes.ts` y `audit.routes.ts`.
3. **CA-03 (Verificador de Cadena SHA-256 `RF-66`):** `AuditChainPanel.tsx` permite ejecutar `GET /api/v1/audit/verify-chain` y visualizar tanto el dictamen `Cadena Íntegra` como la simulación QA de `Ruptura Detectada`.
4. **CA-04 (Calidad Técnica):** `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint` con **0 errores**.
