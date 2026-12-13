# Registro de Implementación — `SDD-2026-009`

## 1. Resumen de lo Implementado

Se auditaron, desacoplaron y construyeron en **shadcn/ui** las 2 primeras vistas operativas del **Squad 2 — Matrícula y Asistencia (Bloque 3A: Pantallas 24 y 25)** bajo el protocolo **Audit-First & Frontend-First (Zero-Overwrite)**:

- **Pantalla 24 (`/intranet/matricula` y `/intranet/matricula/nominas` — `MatriculaPadronPanel.tsx`):**
  - Selector de Año Lectivo y Nivel/Grado/Sección con 4 KPIs de vacantes disponibles, aforo máximo, estudiantes matriculados y áreas curriculares CNEB (`tabular-nums`).
  - **Padrón y Filiación Estudiantil (`RF-15`, `RF-16`):** Buscador por apellidos, nombres, código SIAGIE o últimos 4 dígitos del DNI, columna con `documentoMascara` (`****1234` por Ley N.° 29733), modal `Dialog` de **Nueva Matrícula** con inputs `type="text"` para DNI de 8 dígitos y código SIAGIE de 14 dígitos (evitando truncar ceros iniciales) y emisión automática de Carné QR (`RF-26`), además de modal para **Traslado / Retiro** con motivo obligatorio.
  - **Nómina Oficial de Aula e Importación SIAGIE (`RF-19`, `RF-78`):** Vista de nómina oficial con membrete UNSCH lista para impresión (`window.print()`), modal `Dialog` para **Importación Masiva Excel SIAGIE** (`POST /api/v1/academics/enrollments/import-siagie`) con cálculo de huella SHA-256 y resumen de filas procesadas (`importaciones_nomina`).
  - **Plan Curricular CNEB y Carga Docente (`RF-17`, `RF-18`):** Tarjetas de áreas curriculares oficiales y talleres UNSCH con horas semanales, docente titular asignado y competencias CNEB evaluadas.
- **Pantalla 25 (`/intranet/asistencia/aula` y `/intranet/asistencia/justificaciones` — `AsistenciaAulaPanel.tsx`):**
  - **Toma Diaria de Asistencia en Aula (`RF-20`, `RF-24`, `RF-27`, `RF-77`):** Selector de fecha y sección, botón masivo **"Marcar todos Presentes"**, conmutador rápido de 4 estados por fila (`P` Presente, `T` Tardanza, `F` Falta, `J` Justificada) con indicador de ingreso pre-registrado en el Kiosco QR (`origen === 'KIOSCO_QR'`), botón **"Guardar Asistencia y Notificar Faltas (`RF-77`)"** (`POST /api/v1/attendance/sync-batch` con `origen: 'AULA_DOCENTE'`) y banner/filtro interactivo de **Alertas Tempranas de Ausentismo Crónico (`RF-24` — `>= 3` faltas injustificadas)**.
  - **Bandeja de Justificaciones y Récord Histórico (`RF-22`, `RF-23`):** Modal `Dialog` para justificar inasistencias o tardanzas (`PATCH /api/v1/attendance/:id/justify`) con documento sustentatorio y envío automático de notificación de rectificación al apoderado (`avisos_inasistencia`).
- **Preservación íntegra del Kiosco QR en `AsistenciaModuleView.tsx`:** La ruta `/intranet/asistencia` integra las nuevas pestañas de Matrícula (P24) y Asistencia de Aula (P25) manteniendo intacta la pestaña del **Kiosco QR Portería & Carnés Offline-First** para el Bloque 3B.

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/modules/squads/squad_2_asistencia/types/matricula-aula.types.ts` | Contratos `StudentEnrollmentItem`, `AcademicSectionCapacityItem`, `CreateEnrollmentInput`, `SiagieImportSummary`, `CurriculumCourseItem`, `DailyAttendanceRow`, `AttendanceJustificationItem`. |
| Creado | `frontend/modules/squads/squad_2_asistencia/mocks/matricula-aula.mock.ts` | Padrón realista de 15 estudiantes GPA-UNSCH (Ayacucho), 2 casos de ausentismo crónico (`>= 3` faltas), historial SIAGIE, cursos CNEB y justificaciones. |
| Creado | `frontend/modules/squads/squad_2_asistencia/services/matricula-aula.service.ts` | Servicio adaptador dual (`API Real` + `Simulación Frontend`) conectado a `academics.routes.ts`, `curriculum.routes.ts` y `attendance.routes.ts`. |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/Squad2AulaDemoSimulator.tsx` | Barra flotante QA (`NODE_ENV === 'development'`) para alternar `API Real` / `Simulación Frontend`, simular lote SIAGIE y disparar alerta de ausentismo crónico. |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/MatriculaPadronPanel.tsx` | Pantalla 24 (Padrón y Matrícula, Nómina Oficial e Importación SIAGIE, Plan Curricular CNEB y Carga Docente). |
| Creado | `frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx` | Pantalla 25 (Toma Diaria de Asistencia en Aula `P/T/F/J`, Alertas de Ausentismo Crónico y Bandeja de Justificaciones). |
| Creado | `frontend/app/(intranet)/intranet/matricula/page.tsx` | Ruta dedicada Pantalla 24 (Padrón de Matrícula). |
| Creado | `frontend/app/(intranet)/intranet/matricula/nominas/page.tsx` | Ruta dedicada Pantalla 24 (Nóminas Oficiales e Importación SIAGIE). |
| Creado | `frontend/app/(intranet)/intranet/asistencia/aula/page.tsx` | Ruta dedicada Pantalla 25 (Asistencia Diaria de Aula). |
| Creado | `frontend/app/(intranet)/intranet/asistencia/justificaciones/page.tsx` | Ruta dedicada Pantalla 25 (Bandeja de Justificaciones). |
| Modificado | `frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` | Integración por pestañas `Tabs` de P24, P25 y preservación intacta del Kiosco QR Portería (`KioscoPorteriaSection`). |
| Modificado | `frontend/modules/intranet/mocks/hub.mock.ts`, `frontend/modules/intranet/components/IntranetShell.tsx` | Enlaces de navegación lateral y breadcrumbs para las 4 rutas granulares del Squad 2 Bloque 3A. |

---

## 3. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/modules/squads/squad_2_asistencia/ frontend/app/(intranet)/intranet/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx` |
