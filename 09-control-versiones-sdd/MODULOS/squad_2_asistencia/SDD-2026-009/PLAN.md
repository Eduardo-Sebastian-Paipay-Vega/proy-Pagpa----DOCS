# Plan Técnico de Implementación — `SDD-2026-009`

## 1. Estrategia de Diseño

1. **Capa de Contratos, Mocks y Servicios (`frontend/modules/squads/squad_2_asistencia/`):**
   - `types/matricula-aula.types.ts`: Define los contratos de dominio para el padrón de matrícula (`StudentEnrollmentItem`), secciones con aforo (`AcademicSectionCapacityItem`), importación SIAGIE (`SiagieImportSummary`), plan curricular CNEB y carga docente (`CurriculumCourseItem`, `TeachingLoadItem`), asistencia diaria de aula (`DailyAttendanceRow`) y justificaciones (`AttendanceJustificationItem`).
   - `mocks/matricula-aula.mock.ts`: Incluye un padrón realista de 15 estudiantes de 5.° Grado "A" de Secundaria y 6.° Grado "A" de Primaria de los Planteles "Guamán Poma de Ayala" (Ayacucho), con 2 alumnos en alerta de ausentismo crónico (`>= 3` faltas injustificadas), lote SIAGIE de demostración y cursos CNEB.
   - `services/matricula-aula.service.ts`: Implementa el patrón dual (`mode === 'real' | 'mock'`) reutilizando `request` de `useCoreSession()`.
2. **Componentes Modulares `shadcn/ui` (`frontend/modules/squads/squad_2_asistencia/components/`):**
   - `Squad2AulaDemoSimulator.tsx`: Barra flotante en `development` para alternar `API Real` / `Simulación Frontend`, simular importación SIAGIE de 15 alumnos o disparar alerta de ausentismo crónico.
   - `MatriculaPadronPanel.tsx` (Pantalla 24): Sub-pestañas para **Padrón y Matrícula (`RF-15`, `RF-16`)**, **Nómina Oficial de Aula e Importación SIAGIE (`RF-19`, `RF-78`)** y **Plan Curricular CNEB y Carga Docente (`RF-17`, `RF-18`)**.
   - `AsistenciaAulaPanel.tsx` (Pantalla 25): Sub-pestañas para **Toma Diaria de Asistencia en Aula (`RF-20`, `RF-23`, `RF-24`, `RF-77`)** y **Bandeja de Justificaciones y Récord Histórico (`RF-22`)**.
3. **Rutas y Navegación:**
   - Crear las 4 rutas granulares del App Router y conectar `AsistenciaModuleView.tsx` con `Tabs` de `shadcn/ui` sin eliminar el Kiosco QR Portería.

---

## 2. Estrategia de Reversión Segura en Git

```bash
git restore --source b28e9b51 -- frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx
```
