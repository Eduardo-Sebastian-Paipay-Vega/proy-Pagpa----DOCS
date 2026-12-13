# Registro de Implementación — `SDD-2026-010`

## 1. Resumen de lo Implementado

Se auditaron, desacoplaron y construyeron íntegramente en **shadcn/ui** las 3 vistas operativas restantes del **Squad 2 — Asistencia y Control de Jornada (Bloque 3B: Pantallas 26, 27 y 28)** bajo el protocolo **Audit-First & Frontend-First (Zero-Overwrite)**, dejando **0 importaciones de `primereact`** en toda la carpeta `frontend/modules/squads/squad_2_asistencia/`:

- **Pantalla 26 — Kiosco de Portería Resiliente Offline-First (`< 200 ms`) (`/kiosco` standalone y pestaña en `/intranet/asistencia` — `KioscoPorteriaView.tsx`):**
  - Terminal táctil de alto contraste con reloj digital en vivo (`tabular-nums`), detección automática de estado `online`/`offline` (`navigator.onLine`), campo con autofoco permanente para pistola lectora QR o teclado DNI (`type="text"`), veredicto visual inmediato (`INGRESO PUNTUAL` en esmeralda `#0E5E4F` o `TARDANZA REGISTRADA` en ámbar), cola persistente en `IndexedDB` (`gpa_unsch_kiosco_db` con fallback a `localStorage` en `utils/kiosk-offline-queue.ts`), historial de últimos 10 ingresos y botón **"Sincronizar Cola Ahora"** (`POST /api/v1/attendance/sync-batch` — `RF-21`, `RF-25`).
- **Pantalla 26 — Emisión de Carnés Escolares con QR (`/intranet/asistencia/carnes` — `CarnesQrPanel.tsx`):**
  - Generación individual y por lote de sección de carnés estudiantiles con matriz QR vectorial SVG nítida, DNI enmascarado Ley N.° 29733 (`****1204`), rotación/emisión de token criptográfico QR (`POST /api/v1/attendance/qr/issue` — `RF-26`) y vista de credencial lista para impresión.
- **Pantalla 27 — Practicantes EPIS-UNSCH y Horas SSU IS-480 (`/intranet/practicantes/horas` y `/intranet/practicantes/fichas` — `PracticantesSsuPanel.tsx`):**
  - Registro de entrada y salida de practicantes (`POST /api/v1/attendance/internships/check-in` — `RF-28`, `RF-29`), tarjeta de progreso hacia la meta semestral de 120 horas SSU IS-480 (`RF-30`), conformidad y visado por el Docente Guía (`PATCH /api/v1/attendance/internships/:id/validate` — `RF-74`) y vista imprimible de la **Ficha Oficial de Prácticas UNSCH (`RF-31`)**.
- **Pantalla 28 — Control de Jornada de Docentes Contratados (`/intranet/docentes/jornada` — `JornadaDocentePanel.tsx`):**
  - Semáforo de cobertura en aula (`RF-35`), consolidado mensual de horas programadas vs dictadas (`RF-34`), marcación rápida de dictado de bloques horarios (`RF-32`) y modal `Dialog` para **Justificar y Reprogramar Clase (`RF-33`)**, con fallback resiliente automático ante `404`/`501`.

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/modules/squads/squad_2_asistencia/types/kiosco-staff.types.ts` | Contratos `KioskScanRecord`, `StudentQrCardItem`, `InternAttendanceRecord`, `TeacherShiftRecord`. |
| Creado | `frontend/modules/squads/squad_2_asistencia/utils/kiosk-offline-queue.ts` | Motor tipado sobre `IndexedDB` (`gpa_unsch_kiosco_db` / `offline_scans`) con respaldo en `localStorage`. |
| Creado | `frontend/modules/squads/squad_2_asistencia/mocks/kiosco-staff.mock.ts` | Datos realistas de portería QR, carnés GPA-UNSCH, practicantes SSU IS-480 EPIS-UNSCH y bloques de jornada docente. |
| Creado | `frontend/modules/squads/squad_2_asistencia/services/kiosco-staff.service.ts` | Adaptador dual (`API Real` + `Simulación Frontend`) para `attendance.routes.ts` y fallback resiliente de jornada docente. |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/Squad2KioscoDemoSimulator.tsx` | Barra flotante QA (`NODE_ENV === 'development'`) para alternar `API Real` / `Simulación Frontend`, simular corte de red (`IndexedDB`) y disparar escaneos QR (`< 80 ms`). |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/KioscoPorteriaView.tsx` | Pantalla 26 (Terminal Kiosco Portería QR Offline-First `< 200 ms`). |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/CarnesQrPanel.tsx` | Pantalla 26 (Emisión e Impresión de Carnés Escolares con Código QR SVG). |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/PracticantesSsuPanel.tsx` | Pantalla 27 (Control de Horas Efectivas Practicantes SSU IS-480 y Ficha Oficial UNSCH). |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/JornadaDocentePanel.tsx` | Pantalla 28 (Control de Jornada de Docentes Contratados y Cobertura de Aula). |
| Creado | `frontend/app/kiosco/page.tsx` | Ruta standalone pantalla completa sin sidebar para terminal de portería. |
| Creado | `frontend/app/(intranet)/intranet/asistencia/carnes/page.tsx` | Ruta dedicada Pantalla 26 (Carnés Escolares QR). |
| Creado | `frontend/app/(intranet)/intranet/practicantes/horas/page.tsx` | Ruta dedicada Pantalla 27 (Bitácora de Horas SSU IS-480). |
| Creado | `frontend/app/(intranet)/intranet/practicantes/fichas/page.tsx` | Ruta dedicada Pantalla 27 (Ficha Oficial de Prácticas UNSCH). |
| Creado | `frontend/app/(intranet)/intranet/docentes/jornada/page.tsx` | Ruta dedicada Pantalla 28 (Jornada de Docentes Contratados). |
| Modificado | `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` | Limpieza final 100% `shadcn/ui` integrando las 6 pestañas operativas del Squad 2 (`0` imports de `primereact`). |
| Modificado | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Inclusión de `/kiosco` y las 4 rutas de intranet del Bloque 3B en el Sidebar y breadcrumbs. |

---

## 3. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/modules/squads/squad_2_asistencia/ frontend/app/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` |
