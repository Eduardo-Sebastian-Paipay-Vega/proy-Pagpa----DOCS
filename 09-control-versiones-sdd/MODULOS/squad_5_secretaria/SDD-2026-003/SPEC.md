# Especificación del Cambio — `SDD-2026-003`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-003` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_5_secretaria` |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-60` / `CU-REP-02` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. La ruta `frontend/app/(landing)/verificar/[token]/page.tsx` invocaba `fetch('/api/v1/public/verify/' + token)` y `res.json()` directamente sin usar el cliente común blindado (`publicGet` / `corePublicGet` de `frontend/modules/shared/api/client.ts`).
2. No existía la ruta base `/verificar` (`frontend/app/(landing)/verificar/page.tsx`) para permitir búsqueda manual de un código o token sin escanear cámara QR.
3. Faltaban la separación modular en `frontend/modules/squads/squad_5_secretaria/` (`types/verification.types.ts`, `mocks/verification.mock.ts`, `services/verification.service.ts`, `components/PublicQrVerifierView.tsx`, `components/VerifierDemoSimulator.tsx`), el botón `"Copiar Hash"` para el hash SHA-256 de 64 caracteres (`tabular-nums`) y la distinción visual explícita de los estados `AUTENTICO`, `REVOCADO` y `NO_ENCONTRADO`.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Evolucionar el Verificador Criptográfico Público QR (`/verificar/[token]` y `/verificar`) bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), preservando el endpoint real `GET /api/v1/public/verify/:token` y la identidad visual pública (`Navbar` y `Footer` de `(landing)` intactos).
- **Dentro del alcance:**
  - `frontend/modules/squads/squad_5_secretaria/types/verification.types.ts`: Contrato del documento verificado (`BOLETA_NOTAS | CERTIFICADO_ESTUDIOS | CONSTANCIA_MATRICULA | ACTA_FINAL`, estados `AUTENTICO | REVOCADO | NO_ENCONTRADO`, DNI enmascarado Ley N.° 29733 y hash SHA-256).
  - `frontend/modules/squads/squad_5_secretaria/mocks/verification.mock.ts`: Tokens `VERIFY-UNSCH-2026-OK` (y alias `demo-certificado-unsch`), `VERIFY-REVOCADO-001` y estados de prueba con hashes SHA-256 reales de 64 caracteres hexadecimales.
  - `frontend/modules/squads/squad_5_secretaria/services/verification.service.ts`: Adaptador que consulta `GET /api/v1/public/verify/:token` vía `publicGet` en modo `API Real` y soporta `Simulación Frontend` en QA.
  - `frontend/modules/squads/squad_5_secretaria/components/PublicQrVerifierView.tsx` y `VerifierDemoSimulator.tsx`: Buscador manual de código/token, tarjeta de dictamen criptográfico con botón `"Copiar Hash"`, tabla de calificaciones snapshot y simulador QA en `development`.
  - `frontend/app/(landing)/verificar/[token]/page.tsx` y `frontend/app/(landing)/verificar/page.tsx`.
- **Fuera del alcance:**
  - No se modifica `Navbar.tsx`, `Footer.tsx` ni `frontend/app/(landing)/layout.tsx`.
  - No se altera `backend/src/routes/portal.routes.ts`.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/types/verification.types.ts` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/mocks/verification.mock.ts` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/services/verification.service.ts` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/components/VerifierDemoSimulator.tsx` | Crear |
| Frontend (Squad 5 Secretaría) | `frontend/modules/squads/squad_5_secretaria/components/PublicQrVerifierView.tsx` | Crear |
| Frontend (Rutas Landing) | `frontend/app/(landing)/verificar/[token]/page.tsx` | Modificar |
| Frontend (Rutas Landing) | `frontend/app/(landing)/verificar/page.tsx` | Crear |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Preservación API Real):** En modo `API Real`, `verification.service.ts` invoca `GET /api/v1/public/verify/:token` mediante `publicGet` de `frontend/modules/shared/api/client.ts` y mapea la respuesta real de `portal.routes.ts`.
2. **CA-02 (Buscador Manual y Ruta `/verificar`):** Tanto `/verificar` como `/verificar/[token]` permiten ingresar y consultar cualquier código o token manualmente.
3. **CA-03 (Dictamen Criptográfico y Privacidad Ley N.° 29733):** Muestra DNI enmascarado (`****4521`), hash SHA-256 de 64 caracteres en fuente monoespaciada (`tabular-nums`) con botón `"Copiar Hash"`, badge `"Integridad Verificada"` y estados diferenciados `AUTENTICO`, `REVOCADO` y `NO_ENCONTRADO`.
4. **CA-04 (Calidad Técnica y Guardián de Landing):** `Navbar` y `Footer` de `(landing)` intactos; `npx tsc --noEmit` y `npm run lint` en `frontend/` con **0 errores**.
