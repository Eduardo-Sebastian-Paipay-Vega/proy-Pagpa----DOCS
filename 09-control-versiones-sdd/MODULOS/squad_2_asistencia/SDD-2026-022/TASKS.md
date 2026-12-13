# Tareas — `SDD-2026-022`

- [x] `modules/shared/display.ts`: constante `NOT_AVAILABLE`.
- [x] `kiosco-staff.service.ts`: carnés desde `GET /academics/enrollments` (matrícula vigente); rotación devuelve token y fecha de `POST /attendance/qr/issue` sin token sintético; SSU sin fallback ni `catch` vacíos, horas validadas sumadas por practicante, meta `null`; jornada docente lanza `ApiError` 501 sin llamar a la ruta inexistente.
- [x] `matricula-aula.service.ts`: `fetchSectionOptions`, `fetchSchoolYearOptions`; padrón, currículo y asistencia de aula sin `catch` ni rellenos.
- [x] Tipos: `metaHorasSsu`, `horasSemanales` y acumulados de asistencia admiten `null`.
- [x] `CarnesQrPanel.tsx`: secciones reales, error, vacío, "SIN CARNÉ EMITIDO".
- [x] `AsistenciaAulaPanel.tsx`: fecha de hoy, secciones reales, error, filas vacías, "No disponible".
- [x] `PracticantesSsuPanel.tsx`: formulario sin personas precargadas, opciones desde registros reales, recarga tras mutar, meta opcional.
- [x] `JornadaDocentePanel.tsx`: aviso de módulo sin servicio, cobertura `—` sin horas.
- [x] `MatriculaPadronPanel.tsx`: años y secciones reales, error, vacíos, sin código SIAGIE inventado, recarga tras crear/cambiar estado, SIAGIE deshabilitado en modo real, KPI de carné QR calculado.
- [x] Verificación (`TESTING.md`).
- [ ] Round-trip CRUD contra BD aislada (pendiente: no hay BD local).
- [ ] Commit (solo con confirmación del líder).
