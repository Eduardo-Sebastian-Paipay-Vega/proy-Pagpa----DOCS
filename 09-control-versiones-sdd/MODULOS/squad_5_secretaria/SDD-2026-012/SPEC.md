# Especificación del Cambio — `SDD-2026-012`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-012` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/squads/squad_5_secretaria/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-59`–`RF-64`, `RF-68`, `RF-86`, `RF-87`, `RF-88` / `CU-REP-01`–`CU-REP-07`, `CU-TRA-01`, `CU-TRA-02` |
| **Rama Git de trabajo** | `sebas` (base `f1d89cdf`, sin commit) |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Implementado y verificado localmente` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

1. `SecretariaModuleView.tsx` (`/intranet/libretas`) concentraba en una sola vista con HTML ad hoc la emisión, el listado y la verificación; no cubría actas (`RF-62`), reporte de asistencia (`RF-63`), cuadro de mérito (`RF-61`), exportación abierta (`RF-64`), bandeja interna de Mesa de Partes (`RF-86`), solicitudes de certificados (`RF-87`) ni la exportación SIAGIE (`RF-88`), aunque el backend ya exponía esas rutas.
2. La vista anterior leía `res.tokenVerificacion` de `POST /documents/issue`, pero el backend devuelve `token_verificacion` (snake_case): el mensaje de éxito fallaba tras emitir.
3. Quedaban imports de `primereact` en `frontend/modules/` (`intranet/components/LoginForm.tsx`, sin uso, y `shared/prime/PrimeProvider.tsx`).

## 3. Objetivo y Alcance

- **Objetivo:** Pantallas 36 y 37 del Squad 5 en `shadcn/ui` + `lucide-react`, con rutas granulares, adaptador dual (API real por defecto + simulación frontend solo en desarrollo) y sin endpoints inventados.
- **Dentro del alcance:**
  - Contratos (`types/secretaria-digital.types.ts`), mocks (`mocks/secretaria-digital.mock.ts`), utilidades, servicio dual, store QA, hook de datos y registro local de verificación para la simulación.
  - `EmisionOficialPanel.tsx` (P36): emisión individual/lote con sello SHA-256, cuadro de mérito con podio dorado, repositorio con CSV y modal de vista previa oficial.
  - `TramitesSiagiePanel.tsx` (P37): bandeja de Mesa de Partes con derivación/respuesta, certificados con aprobación/observación/rechazo y emisión sellada, exportación SIAGIE con checklist previo y posterior.
  - `Squad5SecretariaDemoSimulator.tsx` (solo `NODE_ENV === 'development'`).
  - 6 rutas en `app/(intranet)/intranet/secretaria/*`, resumen en `/intranet/libretas`, menú del hub y migas del `IntranetShell`.
  - Eliminación de `LoginForm.tsx` (sin referencias) y de `PrimeProvider` (sin componentes PrimeReact que lo usen).
- **Fuera del alcance:** cambios de backend o BD; QR escaneable real (requiere una librería de codificación); generación de PDF vectorial.

## 4. Archivos Reales Afectados

| Capa | Ruta | Tipo |
|---|---|---|
| Tipos | `frontend/modules/squads/squad_5_secretaria/types/secretaria-digital.types.ts` | Crear |
| Mocks | `frontend/modules/squads/squad_5_secretaria/mocks/secretaria-digital.mock.ts` | Crear |
| Utils | `frontend/modules/squads/squad_5_secretaria/utils/secretaria-digital.utils.ts` | Crear |
| Servicios | `frontend/modules/squads/squad_5_secretaria/services/{secretaria-digital.service.ts,verification-registry.ts}` | Crear |
| Servicios | `frontend/modules/squads/squad_5_secretaria/services/verification.service.ts` | Modificar |
| Estado / hooks | `frontend/modules/squads/squad_5_secretaria/{state/squad5-qa.store.ts,hooks/useSecretariaDataSource.ts}` | Crear |
| Componentes | `frontend/modules/squads/squad_5_secretaria/components/{Squad5Shared,EmisionOficialPanel,TramitesSiagiePanel,Squad5SecretariaDemoSimulator}.tsx` | Crear |
| Vista | `frontend/modules/squads/squad_5_secretaria/SecretariaModuleView.tsx` | Reescribir |
| Rutas | `frontend/app/(intranet)/intranet/secretaria/{libretas,actas,cuadro-merito,mesa-partes,certificados,siagie}/page.tsx` | Crear |
| Barrel | `frontend/modules/squads/index.ts` | Modificar |
| Intranet | `frontend/modules/intranet/{mocks/hub.mock.ts,components/IntranetShell.tsx,index.ts}` | Modificar |
| Intranet | `frontend/modules/intranet/components/LoginForm.tsx` | Eliminar |
| Prime | `frontend/modules/shared/prime/{PrimeProvider.tsx,index.ts}` | Eliminar |
| Layout | `frontend/app/layout.tsx` | Modificar |

## 5. Contratos backend consumidos (sin cambios)

`POST /documents/issue`, `GET /documents`, `GET /documents/requests/list`, `POST /documents/requests`, `PATCH /documents/requests/:id/resolve`, `GET /portal/mesa-partes/expedientes`, `PATCH /portal/mesa-partes/expedientes/:id/derivar`, `POST /portal/siagie/exports`, `GET /portal/siagie/exports`, `GET /analytics/academic/merit-ranking`, `GET /academics/sections`, `GET /grades/periods`.

## 6. Criterios de Aceptación

- **CA-1:** 0 imports de `primereact` en `frontend/modules/squads/squad_5_secretaria/` y en todo `frontend/modules/`.
- **CA-2:** Las 6 rutas granulares cargan y el menú del hub las enlaza.
- **CA-3:** Las tablas muestran el DNI enmascarado (`****1234`) o indican que la API no lo expone; nunca el número completo.
- **CA-4:** Un documento emitido en la simulación se verifica como AUTÉNTICO en `/verificar/[token]` en otra pestaña del mismo navegador; `VERIFY-UNSCH-2026-OK` está enlazado.
- **CA-5:** Auditor PrimeReact, `npx tsc --noEmit` y `npm run lint` sin errores.

## 7. Limitaciones conocidas

- `REPORTE_ASISTENCIA` y `ACTA_FINAL`: el enum `tipo_documento_escolar_enum` no tiene `REPORTE_ASISTENCIA`; en modo API real la UI bloquea su emisión y lo explica. `ACTA_FINAL` se envía como `ACTA_OFICIAL`.
- `GET /documents` no devuelve DNI ni sección: se completan desde el cuadro de mérito cuando el alumno figura en él; si no, se muestra `****—`.
- El sello gráfico del token no es un QR escaneable; la verificación se hace con el enlace `/verificar/[token]`.
- El contenido de un lote SIAGIE solo está disponible al generarlo (el backend guarda la huella, no el archivo).
