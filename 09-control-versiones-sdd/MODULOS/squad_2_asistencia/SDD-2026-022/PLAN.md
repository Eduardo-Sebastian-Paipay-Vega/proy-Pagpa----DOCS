# Plan — `SDD-2026-022`

## Estrategia

Mismo patrón que `SDD-2026-020`/`SDD-2026-021`:

1. **Servicios:** quitar `catch → MOCK_*` y los rellenos; los errores se propagan como `ApiError`. Las ramas `mode === 'mock'` se conservan para QA en `next dev` (`modules/shared/mock-mode.ts`).
2. **Datos ausentes:** constante compartida `NOT_AVAILABLE = '—'` (`modules/shared/display.ts`); tipos que pasan a `number | null` cuando el backend no envía el valor.
3. **Paneles:** estado inicial vacío, `loadError` con `ApiErrorState` y reintento, filas vacías, recarga desde el backend tras cada mutación en modo real.
4. **Catálogos:** secciones desde `GET /academics/sections` (`fetchSectionOptions`); años derivados de `grados_secciones.anio_lectivo_id` con etiqueta de `GET /school/years` si hay `school:read` (solo se tolera el `403`).
5. **Endpoint inexistente (H-12):** no se llama; el servicio lanza `ApiError` 501 con código `TEACHER_SHIFTS_ENDPOINT_MISSING` y el panel lo explica.
6. **SIAGIE:** en modo real se deshabilita el procesamiento (las filas de ejemplo quedan solo en modo mock) hasta que se implemente la lectura del archivo.

## Dependencias

- Contratos del backend verificados en `backend/src/routes/academics.routes.ts` (`POST /enrollments` exige que la sección pertenezca a `anioLectivoId`; `POST /enrollments/import-siagie`), `attendance.routes.ts` (`/qr/issue`, `/internships*`, `/records`) y `school.routes.ts` (`/years` bajo `school:read`).

## Riesgos

- Pantallas que antes "funcionaban" con datos de ejemplo ahora muestran vacío (asistencia sin registros del día, jornada docente, importación SIAGIE). Es el comportamiento correcto; las funciones faltantes quedan como decisiones pendientes.
- `horasAcumuladas` SSU se suma sobre las jornadas que devuelve `/attendance/internships` (máx. 200): parcial si hay más.

## Pruebas previstas

`tsc`, `npm run lint`, `npm run build`, auditor PrimeReact, `scan-mocks.mjs`, greps de ids sintéticos y Chaos Test (backend apagado) en las 5 pantallas.

## Reversión

`git revert <commit_SDD-2026-022>`; no hay migraciones ni cambios de backend.
