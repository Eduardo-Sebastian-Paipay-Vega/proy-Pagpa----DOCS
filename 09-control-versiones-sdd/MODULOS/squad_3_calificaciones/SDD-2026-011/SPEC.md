# Especificación del Cambio — `SDD-2026-011`

| Campo | Valor |
|---|---|
| **ID_CAMBIO** | `SDD-2026-011` |
| **Versión objetivo** | `Sin liberar (v0.1.0-dev)` — PATCH |
| **Módulo real** | `squad_3_calificaciones` (M8) |
| **Squad / Responsable** | Squad 3 — Calificaciones y Modo Excel |
| **RF / CU** | `RF-37`, `RF-38`, `RF-42`, `RF-44`, `RF-45`, `RF-68` |
| **Rama** | `sebas` (base `fdf9c593`) |
| **Fecha** | 2026-11-21 |
| **Estado** | Verificado en entorno local contra BD Supabase de desarrollo |
| **Registro urgente** | No |

## 1. Problema observado
Durante las pruebas E2E de las Pantallas 29–31 (`SDD-2026-001`) con una cuenta DOCENTE real se detectaron tres defectos:

1. **403 al abrir la planilla:** el frontend consultaba los bimestres en `GET /api/v1/school/years/:id/periods`, que exige `school:read`. Los roles DOCENTE, ESTUDIANTE y APODERADO no tienen ese permiso, así que la planilla y el portal de notas no cargaban.
2. **Desborde horizontal de la página:** en un viewport de 1366 px el documento medía 1624 px de ancho, porque el contenedor de las pantallas no descontaba la barra lateral de la intranet (256 px).
3. **Nota inválida descartada en silencio:** al teclear un valor fuera de 0–20 (p. ej. `25`) y pulsar Enter, Tab, ↑ o ↓, la celda perdía el foco y el valor se descartaba sin aviso.

## 2. Alcance
- Nuevo endpoint de lectura `GET /api/v1/grades/periods?anioLectivoId=<uuid>` protegido por `grades:read` y acotado por tenant mediante `withTenant`.
- El servicio frontend usa ese endpoint en lugar de `/school/years/:id/periods`.
- Ajuste de ancho del contenedor `Squad3PageShell`.
- Bloqueo de las teclas de salida de celda mientras el valor es inválido.

**Fuera de alcance:** cierre de periodo (`/school/periods/:id/close`, restringido a roles directivos), contrato backend de rectificaciones (`RF-43`), vínculo de una cuenta ESTUDIANTE con su matrícula, condición de carrera del refresh token (Squad 1).

## 3. Criterios de aceptación
- **CA-1:** Un DOCENTE abre `/intranet/calificaciones/planilla` y ve los bimestres sin 403.
- **CA-2:** En 1366 px, `document.documentElement.scrollWidth` es igual al ancho del viewport.
- **CA-3:** Con `25` en una celda, Enter, Tab, ↑ y ↓ no sacan el foco; la celda queda `aria-invalid` con el mensaje "La nota debe estar entre 0 y 20."; Escape restaura el valor previo.
- **CA-4:** Backend `npm run build`, `npm run lint` y `npm test` sin errores; frontend `npx tsc --noEmit` y `npm run lint` sin errores; auditor PrimeReact sin hallazgos.
