# Especificación del Cambio — `SDD-2026-014`

| Campo | Valor |
|---|---|
| **ID_CAMBIO** | `SDD-2026-014` |
| **Versión objetivo** | `Sin liberar (v0.1.0-dev)` — MINOR |
| **Módulo real** | `transversal_plataforma` (BD compartida), con impacto en `squad_2_asistencia`, `squad_4_analitica` y `squad_5_secretaria` |
| **RF / CU** | `RF-32`–`RF-35` (asistencia docente), `RF-48` (asistencia mensual), `RF-84`, `RF-85` (difusión), `RF-86` (Mesa de Partes) |
| **Rama** | `sebas` (base `d4fec3f3`) |
| **Fecha** | 2026-11-22 |
| **Estado** | Implementado y verificado localmente; sin commit |
| **Registro urgente** | No |

## 1. Problema / Motivación
El "Paso 7" del plan de implementación pedía cerrar brechas de BD/backend y de navegación:
- no existía tabla para la asistencia docente por bloque (RF-32 al RF-35);
- `expedientes_movimientos` y `expedientes_adjuntos` no tenían `tenant_id` y quedaban fuera de RLS; solo se aislaban por la FK al expediente;
- no existía `vm_asistencia_mensual` (RF-48), base del mapa de calor de asistencia;
- la intranet no tenía pantalla para publicar comunicados y noticias, aunque `portal.routes.ts` ya expone `POST /portal/announcements` y `POST /portal/news`;
- había que confirmar que las rutas antiguas y las granulares no devuelvan 404.

## 2. Alcance
- Migración `database/migrations/20261122000100_s2_s5_cierre_brechas.sql`:
  - `asistencias_docentes`, con RLS ENABLE + FORCE, grants a `sms_app` y auditoría de justificaciones y reprogramaciones vía `fn_registrar_auditoria`;
  - `tenant_id` + RLS en `expedientes_movimientos` y `expedientes_adjuntos`;
  - `vm_asistencia_mensual` + vista filtrada `v_asistencia_mensual` + `fn_refrescar_asistencia_mensual()`.
- Pantalla `/intranet/secretaria/portal` (`PortalDifusionPanel.tsx`, shadcn/ui):
  - publica y lista comunicados y noticias;
  - usa el adaptador dual API real / simulación;
  - pestaña "Portal web" en la navegación del Squad 5 y entrada `squad5-portal` en el hub.
- Comprobación de rutas antiguas y granulares.

**Fuera de alcance:**
- **No se redefinen `expedientes_correlativos` ni `expedientes_mesa_partes`.** Ya existen en la línea base, y el backend usa la numeración `MP-YYYY-NNNNNN` y los estados `REGISTRADO/DERIVADO/EN_ATENCION/OBSERVADO/RESPONDIDO/ARCHIVADO`. Cambiar a `EXP-YYYY-NNNNN` con otros estados rompería el contrato vigente y requiere una decisión aparte.
- **No se crean endpoints** para `asistencias_docentes` ni para `v_asistencia_mensual`: la migración prepara el esquema.
- **No se eliminan `backend/squad_3_calificaciones/` ni `hola pericola/`.** No son residuos sin referencias: el primero es el Servicio M8 (ADR-001), lo compila el job `grades` de `.github/workflows/ci.yml` y está en `VERSIONES.md`. El segundo está citado en `AGENTS.md` §7 como fuente conservada.
- **No se aplica la migración a Supabase.**

## 3. Criterios de aceptación
- **CA-1:** Toda tabla nueva o modificada con `tenant_id` tiene RLS y política por `app_tenant_id()`; la vista materializada no es legible por `sms_app`. Lo verifica la suite `database` (`npm test`).
- **CA-2:** Los `INSERT` existentes del backend en `expedientes_movimientos` siguen funcionando sin enviar `tenant_id`, gracias a `DEFAULT app_tenant_id()`.
- **CA-3:** SECRETARIA y DIRECTIVO (y los demás roles que acepta el backend) ven los formularios; otros roles solo consultan.
- **CA-4:** La validación del formulario replica el zod del backend (longitudes, slug `^[a-z0-9-]+$`, texto alternativo obligatorio con portada).
- **CA-5:** `/intranet/{usuarios,asistencia,calificaciones,analitica,libretas}`, `/intranet/secretaria/portal` y todos los `href` del hub responden con una página existente.
- **CA-6:** Backend `npm run build`, frontend `npx tsc --noEmit`, `npm run lint` y el auditor PrimeReact sin errores.
