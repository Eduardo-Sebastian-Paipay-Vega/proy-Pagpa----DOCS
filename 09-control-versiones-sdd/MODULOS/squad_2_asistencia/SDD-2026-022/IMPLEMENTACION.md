# Implementación — `SDD-2026-022`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/modules/shared/display.ts` | Nuevo: `NOT_AVAILABLE = '—'` |
| `frontend/modules/squads/squad_2_asistencia/services/kiosco-staff.service.ts` | Carnés desde el padrón real; rotación real; SSU sin fallback ni `catch` vacíos; jornada docente → `ApiError` 501 `TEACHER_SHIFTS_ENDPOINT_MISSING` |
| `frontend/modules/squads/squad_2_asistencia/services/matricula-aula.service.ts` | `fetchSectionOptions`, `fetchSchoolYearOptions`; padrón y asistencia sin `catch`, rellenos ni filtros de ids sintéticos |
| `frontend/modules/squads/squad_2_asistencia/types/kiosco-staff.types.ts` | `metaHorasSsu: number \| null` |
| `frontend/modules/squads/squad_2_asistencia/types/matricula-aula.types.ts` | `horasSemanales`, `faltasAcumuladas`, `tardanzasAcumuladas`, `asistenciaPorcentaje` admiten `null` |
| `frontend/modules/squads/squad_2_asistencia/components/CarnesQrPanel.tsx` | Secciones reales, error, vacío, carné sin emitir |
| `frontend/modules/squads/squad_2_asistencia/components/AsistenciaAulaPanel.tsx` | Fecha de hoy, secciones reales, error, vacíos |
| `frontend/modules/squads/squad_2_asistencia/components/PracticantesSsuPanel.tsx` | Formulario sin personas ficticias, recarga tras mutar, meta opcional |
| `frontend/modules/squads/squad_2_asistencia/components/JornadaDocentePanel.tsx` | Aviso de módulo sin servicio, cobertura nula |
| `frontend/modules/squads/squad_2_asistencia/components/MatriculaPadronPanel.tsx` | Años/secciones reales, error, vacíos, sin código SIAGIE inventado, recarga tras mutar, SIAGIE deshabilitado en modo real, KPI de QR calculado |

## Decisiones

- `anioLectivoId` de la matrícula y de la importación se toma de la sección elegida (el backend exige esa pertenencia).
- `/school/years` solo da la etiqueta del año; si el rol no tiene `school:read` (403) se usa el id corto. Cualquier otro error se propaga.
- Las ramas mock se conservan; `MOCKS_ALLOWED` las limita a `next dev` (`SDD-2026-020`).

## Decisiones pendientes del líder

- **H-12:** endpoint de jornada docente sobre `asistencias_docentes` (contrato y reglas RF-32–RF-35).
- **RF-78:** lectura del archivo SIAGIE (formato oficial y librería).
- **RF-20:** pasar lista a partir del padrón cuando no hay registros del día (regla nueva).
- **H-22:** `VectorQrSvg` dibuja un patrón no escaneable; un QR real requiere una dependencia nueva.
- Datos que el backend no expone: código universitario, escuela y meta de horas SSU; acumulados de asistencia; fecha de emisión en el listado de carnés.

## Referencias Git

Base `f9f7d89b` (`sebas`). Sin commit: pendiente de confirmación explícita.
