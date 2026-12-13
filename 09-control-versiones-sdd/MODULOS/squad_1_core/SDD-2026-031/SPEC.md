# Especificación del Cambio — `SDD-2026-031`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-031` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH` funcional sobre el Hub Central de Intranet) |
| **Módulo real** | `squad_1_core` (`frontend/modules/intranet/`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad (con consumo transversal de endpoints de Squads 1–5) |
| **RF / RNF / CU vinculados** | `RF-02`, `RF-04`, `RF-26`, `RF-31`, `RF-44`, `RF-47`, `RF-52`, `RF-55`, `RF-75`, `RF-76`, `RF-83` |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

Tras el retiro del modo simulación (`SDD-2026-030`), `frontend/modules/intranet/components/IntranetHubView.tsx` dejó un aviso estático indicando que *"Los indicadores del rol todavía no tienen un servicio en el backend"*. Sin embargo, el backend (`/api/v1/*`) ya expone los endpoints reales para calcular y mostrar los 4 indicadores clave (KPIs) contextuales de cada rol activo (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `DOCENTE`, `SECRETARIA`, `APODERADO`, `ESTUDIANTE`, `PORTERIA`, `AUXILIAR`, `PRACTICANTE`, `TUTOR_AULA`) sin recurrir a ningún dato simulado ni mock.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Conectar la sección **"Resumen Operativo"** del Hub Central (`/intranet` — `IntranetHubView.tsx`) a los endpoints reales de `/api/v1/*` mediante `useCoreSession().request`, renderizando 4 tarjetas KPI con números reales (`tabular-nums`) procedentes de Supabase según el `effectiveRole` activo y los permisos del usuario (`RF-04`).
- **Dentro del alcance:**
  - `frontend/modules/intranet/services/hub-kpis.service.ts`: Servicio tipado que consulta los endpoints reales autorizados para el rol activo (`emptyIfForbidden` para tolerancia RBAC) y construye los 4 `RoleKpiMetric` reales:
    - Roles con `reports:read` (`SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `DOCENTE`, `DOCENTE_CONTRATADO`): `/analytics/academic/heatmap`, `/analytics/attendance/risk-dropout`, `/analytics/compliance/teachers`.
    - `APODERADO`: `/guardians/students`, `/attendance/records`, `/portal/announcements`, `/notifications/unread-count`.
    - `ESTUDIANTE`: `/attendance/qr/:id`, `/attendance/records?estudianteId=:id`, `/curriculum/activities`, `/notifications/unread-count`.
    - Otros roles operativos (`SECRETARIA`, `PORTERIA`, `AUXILIAR`, `TUTOR_AULA`, `PRACTICANTE`): `/academics/sections`, `/portal/announcements`, `/notifications/unread-count`.
  - `frontend/modules/intranet/components/IntranetHubView.tsx`: Carga reactiva de los KPIs al montar o cambiar `effectiveRole`, con estado de carga accesible, botón de actualización y tarjetas `Card` (`shadcn/ui`) con borde semántico institucional (`burgundy`, `gold`, `green`, `red`).
- **Fuera del alcance:**
  - No se inventan endpoints nuevos en el backend ni se introducen datos de ejemplo o mocks.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Servicio KPIs Hub) | `frontend/modules/intranet/services/hub-kpis.service.ts` | Crear |
| Frontend (Vista Hub Intranet) | `frontend/modules/intranet/components/IntranetHubView.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Datos 100% reales desde `/api/v1`):** `IntranetHubView.tsx` ya no muestra el mensaje estático de falta de servicio y renderiza 4 tarjetas KPI calculadas exclusivamente desde respuestas reales del backend.
2. **CA-02 (Adaptación por Rol Activo `RF-04`):** Al iniciar sesión o conmutar de rol activo (`SUPERADMIN`, `APODERADO`, `ESTUDIANTE`, etc.), las 4 tarjetas se recalculan usando únicamente los endpoints autorizados para dicho rol sin disparar errores 401/403 no controlados.
3. **CA-03 (Calidad Técnica y Protocolo PrimeReact Guardian):** `audit_primereact.py`, `npm run lint` (0 errores) y `npm run build` en `frontend/` aprobados.
