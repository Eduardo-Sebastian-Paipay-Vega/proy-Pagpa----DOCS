# Especificación del Cambio — `SDD-2026-004`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-004` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_5_secretaria` |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-69`, `RF-86` / `CU-TRA-01` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

El backend ya expone los endpoints públicos de Mesa de Partes Virtual (`POST /api/v1/public/mesa-partes/submit` y `GET /api/v1/public/mesa-partes/track/:codigo` en `backend/src/routes/portal.routes.ts`), pero en el frontend aún no existe la ruta pública `/tramites/consulta` (`frontend/app/(landing)/tramites/consulta/page.tsx`) que permita a ciudadanos, padres de familia y egresados:
1. Consultar el estado y la línea de tiempo (`movimientos[]`) de un expediente de trámite sin iniciar sesión.
2. Registrar una nueva solicitud, consulta, reclamo o sugerencia con validación Zod de documento (`DNI` de 8 dígitos con ceros iniciales, `CE` o `RUC` de 11 dígitos), teléfono de 9 dígitos y consentimiento Ley N.° 29733, obteniendo un comprobante digital de recepción con código copiable.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Construir la ruta pública `/tramites/consulta` bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), preservando intactos el `Navbar` y `Footer` del grupo `(landing)`.
- **Dentro del alcance:**
  - `frontend/modules/squads/squad_5_secretaria/types/mesa-partes.types.ts`: Contratos estrictos de solicitud ciudadana y seguimiento de expediente (`REGISTRADO | EN_REVISION | DERIVADO | ATENDIDO | OBSERVADO`, `movimientos[]`).
  - `frontend/modules/squads/squad_5_secretaria/mocks/mesa-partes.mock.ts`: Expedientes realistas UNSCH (`EXP-2026-00042` en `ATENDIDO`, `EXP-2026-00089` en `DERIVADO`, `EXP-2026-00095` en `OBSERVADO`).
  - `frontend/modules/squads/squad_5_secretaria/services/mesa-partes.service.ts`: Adaptador dual conectado a `POST /api/v1/public/mesa-partes/submit` (`publicPost`) y `GET /api/v1/public/mesa-partes/track/:codigo` (`publicGet`).
  - `frontend/modules/squads/squad_5_secretaria/components/PublicMesaPartesView.tsx` y `MesaPartesDemoSimulator.tsx`: Conmutador de 2 vistas (Tab 1 Consultar Expediente con línea de tiempo vertical y `respuestaOficial`; Tab 2 Nueva Solicitud o Trámite con comprobante digital de recepción).
  - `frontend/app/(landing)/tramites/consulta/page.tsx` y enlace discreto en `frontend/app/(landing)/contacto/page.tsx`.
- **Fuera del alcance:**
  - No se altera `Navbar.tsx`, `Footer.tsx` ni `backend/src/routes/portal.routes.ts`.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/types/mesa-partes.types.ts` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/mocks/mesa-partes.mock.ts` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/services/mesa-partes.service.ts` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/components/MesaPartesDemoSimulator.tsx` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/components/PublicMesaPartesView.tsx` | Crear |
| Frontend (Ruta Pública) | `frontend/app/(landing)/tramites/consulta/page.tsx` | Crear |
| Frontend (Enlace en Contacto) | `frontend/app/(landing)/contacto/page.tsx` | Modificar (agregar enlace discreto hacia `/tramites/consulta`) |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Contrato Dual API Real + Mock):** `mesa-partes.service.ts` invoca `/public/mesa-partes/submit` y `/public/mesa-partes/track/:codigo` mediante `publicPost` y `publicGet` en modo `API Real`, y resuelve sobre el catálogo en modo `Simulación Frontend`.
2. **CA-02 (Tab 1 — Seguimiento con Línea de Tiempo):** Consulta por código (incluyendo `?codigo=` en URL), badge semántico de estado, línea de tiempo vertical (`movimientos[]`) y caja destacada de `respuestaOficial`.
3. **CA-03 (Tab 2 — Registro Ciudadano y Comprobante Digital):** Validación `react-hook-form` + `zod` (`type="text"` para `DNI` de 8 dígitos con ceros iniciales, `CE` o `RUC` de 11 dígitos, teléfono de 9 dígitos, contador de caracteres en `descripcion` y consentimiento Ley N.° 29733), emitiendo un Comprobante Digital con botón `"Copiar Código"` y `"Consultar este expediente ahora"`.
4. **CA-04 (Calidad Técnica):** `npx tsc --noEmit` y `npm run lint` en `frontend/` con **0 errores**.
