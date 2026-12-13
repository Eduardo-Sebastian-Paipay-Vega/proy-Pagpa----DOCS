# Especificación del Cambio — `SDD-2026-021`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-021` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_1_core` (toca también `frontend/modules/intranet/components/IntranetShell.tsx`) |
| **Squad / Responsable** | Squad 1 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-04`, `RF-05`, `RF-06`, `RF-08`, `RF-09` (usuarios, perfil); `RF-07`, `RF-10`–`RF-14` (configuración escolar y escalas); `RF-73` (RBAC); `RF-75` (apoderados y consentimiento Ley N.° 29733); `RF-76` (notificaciones) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Auditoría `/mock-free-audit` (Tiempo 1) del 2026-11-22 — **Fase B**, hallazgos H-07, H-08, H-14, H-19 y H-20 |

## 2. Problema o Necesidad

En modo "real", las pantallas del Squad 1 mostraban datos de ejemplo cuando el backend fallaba o devolvía listas vacías:

- **H-07** — `admin-users.service.ts`: `catch → MOCK_*` en directorio, matriz RBAC, vínculos de apoderados, búsqueda de personas y perfil; listas vacías reemplazadas por el mock; campos ausentes rellenados con valores inventados (DNI `****1098`, `****2101`, `0000`, grado/sección fijo, código de ficha `FV-UNSCH-2026-…`); el alta individual devolvía un usuario con id y username inventados; la importación CSV sin archivo devolvía una previsualización de ejemplo.
- **H-08** — `school-audit.service.ts`: configuración institucional, sedes, años, periodos, secciones, días no lectivos, escalas y notificaciones caían al mock ante error o lista vacía; las preferencias de notificación tomaban los valores del mock (p. ej. `TRAMITES` sin correo) en vez de la regla del backend.
- **H-14** — `IntranetShell.tsx`: la campana arrancaba con notificaciones de ejemplo y contador `2`, y volvía a ellas ante un error.
- **H-19** — Los paneles arrancaban con estados iniciales del mock (usuarios, roles, permisos, vínculos, personas, perfil, datos institucionales escritos en el código).
- **H-20** — `self-service.service.ts`: si `GET /guardians/consent` fallaba, se mostraba un texto de consentimiento local que el apoderado podía aceptar; además se mostraba un vínculo familiar de ejemplo para tokens reales y tras activar.

## 3. Objetivo y Alcance

- **Objetivo:** que ninguna pantalla del Squad 1 ni la campana de la intranet muestre datos ficticios fuera del modo simulación de `next dev`, y que ante un fallo muestren el error real o un estado vacío.
- **Dentro del alcance:** los archivos listados en `IMPLEMENTACION.md`.
- **Fuera del alcance (fases C–E):** matrícula, carnés, SSU y jornada docente (H-09 a H-12, H-18); KPIs del hub (H-13); portal público y Mesa de partes (H-15, H-16); atajos de demostración visibles (H-17); configuración de navegación en `hub.mock.ts` (H-21); retirar los archivos `mocks/` (las ramas `mode === 'mock'` siguen usándolos en desarrollo).

## 4. Criterios de aceptación

1. Con el backend apagado, Directorio, Roles, Apoderados, Mi perfil, Año escolar, Escalas y Notificaciones muestran `ApiErrorState` con reintento y 0 registros de ejemplo.
2. La campana muestra 0 sin leer y "No se pudieron cargar las notificaciones".
3. Un dato que el backend no devuelve se muestra como `—` / "No disponible", nunca con un valor inventado.
4. Tras crear un usuario, importar un CSV o crear un vínculo en modo real, la tabla se recarga desde el backend.
5. Sin el texto oficial de consentimiento no se puede activar el acceso de apoderado.
6. `npm run lint` (0 errores) y `npm run build` correctos en frontend.
