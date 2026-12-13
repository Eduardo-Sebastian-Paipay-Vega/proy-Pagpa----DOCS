# Historial SDD — `squad_1_core` (M1, M2, M3, M12)

**Responsable:** Squad 1 — Core y Seguridad  
**RFs vinculados:** `RF-01`–`RF-14`, `RF-65`–`RF-68`, `RF-72`, `RF-73`, `RF-75`, `RF-76`

## Rutas reales conectadas
- **Frontend:** `frontend/modules/squads/squad_1_core/`, `frontend/modules/intranet/`, `frontend/app/(intranet)/`
- **Backend:** `backend/src/routes/{auth,users,school,guardians,notifications,audit}.routes.ts`, `backend/src/controllers/auth.controller.ts`, `backend/src/services/`, `backend/src/middlewares/`
- **Base de datos:** `database/migrations/*_s1_*.sql`, `*_s5_*.sql`, `*_s6_*.sql`
- **Contratos OpenAPI:** `packages/contracts/openapi/paths/{auth,users,school,guardians,notifications,audit}.yaml`
- **SDD IEEE 1016:** [`sdd_squad_1.md`](../../../03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/sdd-squad-1.md)

## Expedientes registrados
- [`SDD-2026-001`](SDD-2026-001/SPEC.md) (2026-11-21) — Evolución Frontend-First de `/login`: Login Unificado Multirrol con `shadcn/ui`, validación Zod (correo/DNI 8 dígitos), detección `CapsLock`, banner de inactividad (`RF-02`), selector de perfil activo (`RF-04`) y `LoginDemoSimulator` QA con los 12 roles oficiales.
- [`SDD-2026-002`](SDD-2026-002/SPEC.md) (2026-11-21) — Autoservicio de Acceso y Vínculo Familiar (`/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`) con `shadcn/ui`, blindaje Zero-Crash JSON en `client.ts`, medidor de fortaleza de contraseña, consentimiento Ley N.° 29733 garantizado y `SelfServiceDemoSimulator`.
- [`SDD-2026-006`](SDD-2026-006/SPEC.md) (2026-11-21) — Dashboard Shell (`IntranetShell.tsx`) y Pantalla 15 Hub Central (`/intranet` — `IntranetHubView.tsx`, `RF-02`, `RF-04`, `RF-76`) con Sidebar RBAC, campana de notificaciones en tiempo real, detector de inactividad con aviso de 60s e `IntranetHubDemoSimulator` con los 12 roles oficiales.
- [`SDD-2026-007`](SDD-2026-007/SPEC.md) (2026-11-21) — Squad 1 Bloque 2A (Pantallas 16, 21, 22 y 23): Directorio de Personal con desenmascarado auditado de DNI (`RF-68`) e importación CSV (`RF-06`), Roles Oficiales y Matriz RBAC (`RF-04`, `RF-73`), Padrón de Apoderados Ley N.° 29733 (`RF-75`) y Autogestión de Perfil (`RF-09`).
- [`SDD-2026-008`](SDD-2026-008/SPEC.md) (2026-11-21) — Squad 1 Bloque 2B (Pantallas 17, 18, 19 y 20): Configuración de Año Escolar, Periodos, Secciones/Aforos, Sedes Multi-Tenant y Membrete (`RF-07`, `RF-10`–`RF-12`, `RF-14`), Escalas de Calificación CNEB Dual (`RF-13`), Bandeja y Emisión de Notificaciones Internas (`RF-76`) y Bitácora Inmutable con Verificador Matemático de Cadena SHA-256 (`RF-65`–`RF-68`), dejando `0` imports de `primereact` en `squad_1_core`.
- [`SDD-2026-017`](SDD-2026-017/SPEC.md) (2026-11-22) — Sidebar de la intranet reorganizado por función (2 niveles, 260/68 px con flyout, `Ctrl+B`, drawer móvil) sobre el RBAC existente (`RF-04`).
- [`SDD-2026-018`](SDD-2026-018/SPEC.md) (2026-11-22) — Edición de Año escolar y Escalas CNEB habilitada con `school:manage` y el rol de cada ruta del backend (antes exigía `config:manage`, inexistente).
- [`SDD-2026-019`](SDD-2026-019/SPEC.md) (2026-11-22) — Catálogo único y tipado de los 20 permisos de `permisos_core` (`hasPermission`, sin `| string`) y matriz RBAC simulada igual al seed.
- [`SDD-2026-021`](SDD-2026-021/SPEC.md) (2026-11-22) — Fase B de `/mock-free-audit`: usuarios, RBAC, apoderados, perfil, configuración escolar, escalas y notificaciones sin datos de ejemplo; campana de la intranet y consentimiento Ley N.° 29733 sin respaldo local.
- [`SDD-2026-028`](../transversal_plataforma/SDD-2026-028/SPEC.md) (2026-11-23) — Login: de 80 s a ~1 s con clave incorrecta; tiempo constante si la cuenta no existe (`RF-01`).
- [`SDD-2026-031`](SDD-2026-031/SPEC.md) (2026-11-23) — Indicadores operativos reales por rol en el Hub Central (`/intranet` — `IntranetHubView.tsx` y `hub-kpis.service.ts`) conectados a `/api/v1/*` sin datos simulados (`RF-02`, `RF-04`).
- [`SDD-2026-032`](SDD-2026-032/SPEC.md) (2026-11-23) — Modo oscuro con botón en la cabecera de la intranet y preferencia personal guardada en `preferencias_usuario` (`PATCH /api/v1/users/me/preferences`). Fases 1–3 en commit `d4a44b5e`, migración aplicada en Supabase; fase 4 (colores de los squads) aplicada y revisada con sesión, sin commit.
- [`SDD-2026-034`](SDD-2026-034/SPEC.md) (2026-11-23) — Una sola renovación de token en vuelo en `SessionProvider`: recargar la intranet ya no revoca la sesión por `REFRESH_REUSE`. Sin commit.
- [`SDD-2026-035`](SDD-2026-035/SPEC.md) (2026-11-23) — Lock y sesión compartida entre pestañas para renovar el token sin encadenar renovaciones; se mantiene la revocación estricta de RFC 9700 sin margen de gracia. Sin commit.
