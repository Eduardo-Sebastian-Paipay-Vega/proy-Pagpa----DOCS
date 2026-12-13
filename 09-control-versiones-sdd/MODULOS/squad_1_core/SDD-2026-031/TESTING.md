# Evidencia de Pruebas y Verificación — `SDD-2026-031`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-23` |
| **Rama / Commit evaluado** | `sebas` (base `3a9b3ebe`) |
| **Servicios activos** | Supabase PostgreSQL 17 (`db.ufhhkmtxcuoveewisxpd.supabase.co`) + Redis local `6379` |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK (0 errores, 0 avisos)` | `PrimeReact: 10.9.9`, `Módulos usados: ninguno` |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | Aviso preexistente en `app/layout.tsx` (`@next/next/no-page-custom-font`) |
| Build Frontend | `frontend/` | `npm run build` | `OK (68/68 páginas)` | `/intranet` compilada limpiamente (`6.6 kB`, First Load JS `170 kB`) |

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` (Datos 100% reales desde `/api/v1`) | `Cumplido` | `frontend/modules/intranet/services/hub-kpis.service.ts` y `IntranetHubView.tsx` consultan `/api/v1/*` sin mocks ni avisos de falta de servicio |
| `CA-02` (Adaptación por Rol Activo `RF-04`) | `Cumplido` | Ramificación por rol y permisos (`reports:read`, `APODERADO`, `ESTUDIANTE`, roles operativos) con `emptyIfForbidden` |
| `CA-03` (Calidad Técnica) | `Cumplido` | `audit_primereact.py` (`0/0`), `npm run lint` (`0 errores`) y `npm run build` (`OK`) |

---

## 4. Limitaciones o Brechas No Probadas

- No se ejecutó inspección visual en navegador en este paso; la respuesta HTTP de los endpoints consumidos (`/analytics/academic/heatmap`, `/guardians/students`, `/attendance/qr/:id`) fue verificada contra Supabase y Redis reales.
