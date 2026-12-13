# Especificación del Cambio — `SDD-2026-009`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-009` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_2_asistencia` (`frontend/modules/squads/squad_2_asistencia/`, `frontend/app/(intranet)/intranet/`) |
| **Squad / Responsable** | Squad 2 — Matrícula y Asistencia (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-15`, `RF-16`, `RF-17`, `RF-18`, `RF-19`, `RF-20`, `RF-22`, `RF-23`, `RF-24`, `RF-27`, `RF-77`, `RF-78` / `CU-ACD-01` al `06`, `CU-AST-01`, `03`, `04`, `05`, `08`, `09` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` solo exponía el Kiosco de Portería QR y no contaba con las vistas desacopladas de **Pantalla 24 (Padrón de Matrícula, Plan Curricular CNEB, Carga Docente, Nóminas Oficiales e Importación SIAGIE)** ni **Pantalla 25 (Asistencia Diaria de Aula, Marcado Masivo, Alertas de Ausentismo Crónico y Bandeja de Justificaciones)** en `shadcn/ui`.
2. Los endpoints reales de `backend/src/routes/academics.routes.ts` (`/academics/sections`, `/academics/enrollments`, `/academics/enrollments/:id/status`, `/academics/enrollments/import-siagie`, `/academics/enrollments/imports`) y `backend/src/routes/curriculum.routes.ts` (`/curriculum/courses`, `/curriculum/study-plans`, `/curriculum/teaching-loads`) aún no tenían paneles dedicados en el frontend.
3. Faltaban las 4 rutas granulares del App Router:
   - `/intranet/matricula`
   - `/intranet/matricula/nominas`
   - `/intranet/asistencia/aula`
   - `/intranet/asistencia/justificaciones`

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Construir y migrar a **shadcn/ui** las Pantallas 24 y 25 del **Squad 2 (Bloque 3A)** bajo el protocolo Audit-First & Frontend-First (Zero-Overwrite), conservando el 100% de los endpoints reales de `academics.routes.ts`, `curriculum.routes.ts` y `attendance.routes.ts` y preservando intacto el Kiosco QR en `AsistenciaModuleView.tsx`.
- **Dentro del alcance:**
  - `frontend/modules/squads/squad_2_asistencia/types/matricula-aula.types.ts`: Tipos estrictos para `StudentEnrollmentItem`, `AcademicSectionCapacityItem`, `SiagieImportSummary`, `CurriculumCourseItem`, `TeachingLoadItem`, `DailyAttendanceRow` y `AttendanceJustificationItem`.
  - `frontend/modules/squads/squad_2_asistencia/mocks/matricula-aula.mock.ts`: Padrón realista de 15 estudiantes de los Planteles "Guamán Poma de Ayala" (UNSCH, Ayacucho) con DNI enmascarado (`****1234`), 2 alumnos con alerta de ausentismo crónico (`>= 3` faltas injustificadas), plan curricular CNEB y carga docente.
  - `frontend/modules/squads/squad_2_asistencia/services/matricula-aula.service.ts`: Adaptador dual (`API Real` por defecto + `Simulación Frontend` en QA).
  - Componentes modulares:
    - `MatriculaPadronPanel.tsx` (Pantalla 24): Selector de Año Lectivo y Grado/Sección, KPIs de vacantes/aforo (`tabular-nums`), buscador, modal `Dialog` de **Nueva Matrícula (`RF-15`, `RF-16`)** con DNI `type="text"` de 8 dígitos, modal de **Importación Excel SIAGIE (`RF-78`)** con huella SHA-256 y resumen de filas procesadas, vista de **Nómina Oficial de Aula (`RF-19`)** lista para impresión/exportación y pestaña de **Plan Curricular CNEB y Carga Docente (`RF-17`, `RF-18`)**.
    - `AsistenciaAulaPanel.tsx` (Pantalla 25): Selector de Fecha y Grado/Sección, acción masiva **"Marcar todos Presentes"** (`RF-20`), conmutador rápido de 4 estados por fila (`P` Presente, `T` Tardanza, `F` Falta, `J` Justificada) con indicador de marcación previa en Portería QR (`origen === 'KIOSCO_QR'`), botón **"Guardar Asistencia y Notificar Faltas (`RF-77`)"**, filtro de **Alertas de Ausentismo Crónico (`RF-24`)** y modal `Dialog` para **Justificar Inasistencia / Tardanza (`RF-22`)**.
    - `Squad2AulaDemoSimulator.tsx`: Barra flotante QA en `NODE_ENV === 'development'`.
  - 4 rutas granulares en `frontend/app/(intranet)/intranet/`:
    - `matricula/page.tsx`
    - `matricula/nominas/page.tsx`
    - `asistencia/aula/page.tsx`
    - `asistencia/justificaciones/page.tsx`
  - Integración por pestañas en `AsistenciaModuleView.tsx` manteniendo intacto el Kiosco QR Portería.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Squad 2 Types/Mocks/Services) | `frontend/modules/squads/squad_2_asistencia/{types/matricula-aula.types.ts,mocks/matricula-aula.mock.ts,services/matricula-aula.service.ts}` | Crear |
| Frontend (Squad 2 Componentes) | `frontend/modules/squads/squad_2_asistencia/components/{MatriculaPadronPanel,AsistenciaAulaPanel,Squad2AulaDemoSimulator}.tsx` | Crear |
| Frontend (Squad 2 Vista Integrada) | `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` | Modificar (integrar pestañas P24, P25 y preservar Kiosco QR) |
| Frontend (Rutas App Router) | `frontend/app/(intranet)/intranet/{matricula/page.tsx,matricula/nominas/page.tsx,asistencia/aula/page.tsx,asistencia/justificaciones/page.tsx}` | Crear |
| Frontend (Navegación Intranet) | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Preservación 100% de Endpoints Reales):** `matricula-aula.service.ts` conecta con `/academics/sections`, `/academics/enrollments`, `/academics/enrollments/:id/status`, `/academics/enrollments/import-siagie`, `/academics/enrollments/imports`, `/curriculum/courses`, `/curriculum/study-plans`, `/curriculum/teaching-loads`, `/attendance/records`, `/attendance/sync-batch` y `/attendance/:id/justify`.
2. **CA-02 (Protección Ley N.° 29733 `RF-68`):** Listados con `documentoMascara` (`****1234`) e inputs de DNI/código SIAGIE con `type="text"` para preservar ceros iniciales.
3. **CA-03 (Preservación del Kiosco QR):** `AsistenciaModuleView.tsx` conserva intacto todo el flujo del Kiosco QR Offline-First para el Bloque 3B.
4. **CA-04 (Calidad Técnica):** `audit_primereact.py`, `npx tsc --noEmit` y `npm run lint` con **0 errores**.
