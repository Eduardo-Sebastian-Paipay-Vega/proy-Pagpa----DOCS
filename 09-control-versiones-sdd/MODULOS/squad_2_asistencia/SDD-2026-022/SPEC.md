# Especificación del Cambio — `SDD-2026-022`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-022` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_2_asistencia` (agrega `frontend/modules/shared/display.ts`) |
| **Squad / Responsable** | Squad 2 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-15`–`RF-20`, `RF-22`–`RF-24` (matrícula, currículo, asistencia de aula, justificaciones); `RF-26` (carnés QR); `RF-28`–`RF-31`, `RF-74` (horas SSU); `RF-32`–`RF-35` (jornada docente); `RF-78` (importación SIAGIE) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Auditoría `/mock-free-audit` (Tiempo 1) del 2026-11-22 — **Fase C**, hallazgos H-09, H-10, H-11, H-12 y H-18 |

## 2. Problema o Necesidad

En modo "real", las pantallas del Squad 2 mostraban o enviaban datos de ejemplo:

- **H-09** — `matricula-aula.service.ts` y paneles de matrícula y asistencia de aula: `catch → MOCK_*` en padrón, currículo e historial SIAGIE; campos ausentes rellenados (código de estudiante, DNI, fecha, docente asignado, horas semanales, acumulados de asistencia); filtros especiales para ids sintéticos `sec-…`; año lectivo `year-2026` y sección `sec-5a-2026` fijos; al matricular se inventaba un código SIAGIE y se fabricaba la fila con id y token QR ficticios; la importación SIAGIE enviaba al backend tres alumnos de ejemplo; KPI fijo "100 % con carné QR activo".
- **H-10** — Carnés QR: listado mock ante error y rotación con token sintético si el backend fallaba.
- **H-11** — SSU: `catch` vacíos en registro y conformidad (el usuario veía éxito sin persistencia), formulario precargado con un practicante, un docente guía y un UUID inventados, meta de 120 h fija y progreso 84 % por defecto.
- **H-12** — Jornada docente: el servicio llamaba a `/attendance/teacher-shifts`, que no existe en el backend, y mostraba bloques de ejemplo.
- **H-18** — Los selectores de sección usaban `MOCK_SQUAD2_SECTIONS` en vez de `/academics/sections`.

## 3. Objetivo y Alcance

- **Objetivo:** que ninguna pantalla del Squad 2 muestre ni envíe datos ficticios fuera del modo simulación de `next dev`, y que ante un fallo muestre el error real o un estado vacío.
- **Dentro del alcance:** los archivos listados en `IMPLEMENTACION.md`.
- **Fuera del alcance:** implementar el endpoint de jornada docente, la lectura real del archivo SIAGIE, pasar lista a partir del padrón cuando no hay registros del día y un QR escaneable real (H-22); son decisiones de negocio o dependencias nuevas pendientes del líder. Kiosco (`kiosk-offline-queue.ts`): los `catch` de IndexedDB/`localStorage` son legítimos (RF-25, Offline-First).

## 4. Criterios de aceptación

1. Con el backend apagado, Matrícula, Asistencia de aula, Carnés, Horas SSU y Jornada docente muestran el error (o el aviso de módulo sin servicio) y 0 registros de ejemplo.
2. Los selectores de sección y año se llenan solo con datos de `/academics/sections` (y `/school/years` si el rol lo permite).
3. Un dato que el backend no devuelve se muestra como `—` / "No disponible".
4. En modo real, crear matrícula, cambiar estado, registrar jornada SSU y validar recargan desde el backend en vez de fabricar filas; ningún error se oculta.
5. En modo real no se envían filas SIAGIE de ejemplo.
6. `npm run lint` (0 errores) y `npm run build` correctos en frontend.
