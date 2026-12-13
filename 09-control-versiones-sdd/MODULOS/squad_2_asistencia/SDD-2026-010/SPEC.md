# Especificación del Cambio — `SDD-2026-010`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-010` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_2_asistencia` (`frontend/modules/squads/squad_2_asistencia/`, `frontend/app/kiosco/`, `frontend/app/(intranet)/intranet/`) |
| **Squad / Responsable** | Squad 2 — Matrícula y Asistencia (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-21`, `RF-25`, `RF-26`, `RF-28`, `RF-29`, `RF-30`, `RF-31`, `RF-32`, `RF-33`, `RF-34`, `RF-35`, `RF-74` / `CU-AST-02`, `06`, `07`, `CU-PRA-01` al `05`, `CU-DOC-01` al `04` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. La pestaña de Kiosco QR en `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` aún utilizaba HTML plano monolítico sin un motor tipado sobre `IndexedDB` (con respaldo en `localStorage`) ni una ruta standalone de alto contraste (`/kiosco`) para las tablets o lectoras ópticas en portería.
2. Los endpoints reales de `backend/src/routes/attendance.routes.ts` para emisión de carnés QR (`POST /api/v1/attendance/qr/issue`, `GET /api/v1/attendance/qr/:studentId`) y control de horas de practicantes SSU IS-480 (`GET /api/v1/attendance/internships`, `POST /api/v1/attendance/internships/check-in`, `PATCH /api/v1/attendance/internships/:id/validate`) aún no tenían paneles `shadcn/ui` dedicados.
3. Faltaban la Pantalla 28 (`Jornada Docentes Contratados` — `RF-32` al `RF-35`) con fallback resiliente ante respuestas `404`/`501` y las 5 rutas granulares del Bloque 3B:
   - `/kiosco` (standalone sin sidebar)
   - `/intranet/asistencia/carnes`
   - `/intranet/practicantes/horas`
   - `/intranet/practicantes/fichas`
   - `/intranet/docentes/jornada`

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Desacoplar y migrar a **shadcn/ui** las Pantallas 26, 27 y 28 del **Squad 2 (Bloque 3B)** bajo el protocolo Audit-First & Frontend-First (Zero-Overwrite), conservando el 100% de los endpoints reales de `attendance.routes.ts` y dejando **0 importaciones de `primereact`** en toda la carpeta `frontend/modules/squads/squad_2_asistencia/`.
- **Dentro del alcance:**
  - `frontend/modules/squads/squad_2_asistencia/types/kiosco-staff.types.ts`: Tipos estrictos para `KioskScanRecord`, `StudentQrCardItem`, `InternAttendanceRecord` y `TeacherShiftRecord`.
  - `frontend/modules/squads/squad_2_asistencia/utils/kiosk-offline-queue.ts`: Utilidad tipada sobre `IndexedDB` (`gpa_unsch_kiosco_db` / store `offline_scans`) con respaldo automático en `localStorage`.
  - `frontend/modules/squads/squad_2_asistencia/mocks/kiosco-staff.mock.ts` y `services/kiosco-staff.service.ts`.
  - Componentes modulares:
    - `KioscoPorteriaView.tsx` (Pantalla 26 — Modo Kiosco Táctil `< 200 ms`): Reloj digital en vivo (`tabular-nums`), detección `navigator.onLine`, input con autofoco para pistola QR o DNI `type="text"`, feedback inmediato (`PUNTUAL` verde / `TARDANZA` ámbar), historial de últimos 10 ingresos y sincronización masiva de cola (`POST /api/v1/attendance/sync-batch`).
    - `CarnesQrPanel.tsx` (Pantalla 26 — Emisión de Carnés QR): Selector de sección, generación individual o masiva de carnés con código QR SVG vectorial nítido, DNI enmascarado (`****1234`) e impresión oficial.
    - `PracticantesSsuPanel.tsx` (Pantalla 27 — Horas SSU IS-480): Registro de entrada/salida (`RF-28`), barra de progreso hacia la meta semestral de 120 horas (`RF-30`), conformidad por el Docente Guía (`RF-74`) y vista imprimible de **Ficha Oficial de Prácticas UNSCH (`RF-31`)**.
    - `JornadaDocentePanel.tsx` (Pantalla 28 — Jornada Docentes Contratados): KPIs de puntualidad y cobertura lectiva (`RF-35`), marcación de dictado de bloques horarios (`RF-32`), modal `Dialog` para **Justificar y Reprogramar Clase (`RF-33`)** y consolidado mensual (`RF-34`).
    - `Squad2KioscoDemoSimulator.tsx`: Barra flotante QA en `NODE_ENV === 'development'`.
  - 5 rutas nuevas en `frontend/app/`:
    - `kiosco/page.tsx`
    - `(intranet)/intranet/asistencia/carnes/page.tsx`
    - `(intranet)/intranet/practicantes/horas/page.tsx`
    - `(intranet)/intranet/practicantes/fichas/page.tsx`
    - `(intranet)/intranet/docentes/jornada/page.tsx`
  - Limpieza final de `AsistenciaModuleView.tsx` con las 5 pestañas operativas del Squad 2 en `shadcn/ui`.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Squad 2 Types/Utils/Mocks/Services) | `frontend/modules/squads/squad_2_asistencia/{types/kiosco-staff.types.ts,utils/kiosk-offline-queue.ts,mocks/kiosco-staff.mock.ts,services/kiosco-staff.service.ts}` | Crear |
| Frontend (Squad 2 Componentes) | `frontend/modules/squads/squad_2_asistencia/components/{KioscoPorteriaView,CarnesQrPanel,PracticantesSsuPanel,JornadaDocentePanel,Squad2KioscoDemoSimulator}.tsx` | Crear |
| Frontend (Squad 2 Vista Integrada) | `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` | Modificar (integrar todas las pestañas P24–P28 en `shadcn/ui`) |
| Frontend (Rutas App Router) | `frontend/app/kiosco/page.tsx`, `frontend/app/(intranet)/intranet/{asistencia/carnes/page.tsx,practicantes/horas/page.tsx,practicantes/fichas/page.tsx,docentes/jornada/page.tsx}` | Crear |
| Frontend (Navegación Intranet) | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Cero PrimeReact en `squad_2_asistencia`):** Ningún archivo dentro de `frontend/modules/squads/squad_2_asistencia/` importa de `primereact/*`.
2. **CA-02 (Preservación 100% de Endpoints Reales + IndexedDB Offline-First):** `kiosco-staff.service.ts` conserva todas las llamadas reales a `/attendance/qr/issue`, `/attendance/qr/:studentId`, `/attendance/scan`, `/attendance/sync-batch`, `/attendance/internships`, `/attendance/internships/check-in` y `/attendance/internships/:id/validate`, encolando en `IndexedDB` cuando está en modo offline.
3. **CA-03 (Calidad Técnica):** `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint` con **0 errores**.
