# Especificación del Cambio — `SDD-2026-002`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-002` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_1_core` (con endurecimiento en `frontend/modules/shared/api/client.ts`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-03`, `RF-05`, `RF-75` / `CU-SEG-03`, `CU-USR-01`, `CU-USR-08` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. **Bug crítico de red en `client.ts`:** `parseEnvelope<T>` invoca `response.json()` directamente sin validar `content-type` ni capturar texto plano (`500 Internal Server Error` / `502`), provocando la excepción no controlada `Unexpected token 'I', "Internal S"... is not valid JSON`.
2. **Migración pendiente a `shadcn/ui` en Pantallas 11 a 14 (`/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`):** `AccessLinkForm.tsx` aún utiliza componentes `InputText`, `Password` y `Button` de PrimeReact (`p-inputtext`, `p-button`).
3. **Bloqueo de consentimiento Ley N.° 29733 en `/activar-apoderado` (`RF-75`):** Cuando `GET /api/v1/guardians/consent` responde `503 CONSENT_NOT_CONFIGURED` o hay caída del backend, `consentDocument` permanece en `null`, dejando el formulario sin texto legal y bloqueado.
4. **Experiencia de seguridad y QA:** Falta el medidor de fortaleza de contraseña en tiempo real (`>= 8` caracteres, al menos 1 letra y 1 número + confirmación), pre-llenado inteligente de `?token=` y `?codigo=`, vista de éxito guiada y barra `SelfServiceDemoSimulator` en desarrollo.

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Endurecer `client.ts` contra respuestas no-JSON y evolucionar las 4 pantallas de autoservicio de acceso y vínculo familiar a `shadcn/ui` con contrato dual (`API Real` + `Simulación Frontend`).
- **Dentro del alcance:**
  - `frontend/modules/shared/api/client.ts`: Parseo seguro `res.text()` + `try/catch` normalizado al sobre canónico ADR-005 (`SERVER_ERROR`).
  - `frontend/modules/squads/squad_1_core/types/self-service.types.ts`: Contratos para los 4 flujos (`recover`, `reset`, `activate`, `guardian`), estado del token y vínculo familiar verificado (`fichas_apoderados_verificados`).
  - `frontend/modules/squads/squad_1_core/mocks/self-service.mock.ts`: Texto legal oficial íntegro Ley N.° 29733 (fallback garantizado) y tokens de prueba (`TOKEN-APODERADO-OK`, `TOKEN-PERSONAL-OK`, `TOKEN-RESET-OK`, `TOKEN-EXPIRADO`).
  - `frontend/modules/squads/squad_1_core/services/self-service.service.ts`: Adaptador dual que preserva las llamadas reales a `POST /api/v1/auth/forgot-password`, `POST /api/v1/auth/reset-password`, `POST /api/v1/auth/activate`, `GET /api/v1/guardians/consent` y `POST /api/v1/guardians/activate`.
  - `frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx` y `SelfServiceDemoSimulator.tsx`: Interfaz 100% `shadcn/ui` con medidor de fortaleza en tiempo real, bloque legal Ley N.° 29733 con scroll controlado y pantalla de confirmación.
  - Actualización de `AccessLinkForm.tsx` (como re-export retrocompatible de `SelfServiceView`) y de las 4 páginas `page.tsx`.
- **Fuera del alcance:**
  - No se modifican controladores ni migraciones del backend.

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Cliente HTTP) | `frontend/modules/shared/api/client.ts` | Modificar (proteger `parseEnvelope` contra texto plano 500/502) |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/types/self-service.types.ts` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/mocks/self-service.mock.ts` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/services/self-service.service.ts` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/components/SelfServiceDemoSimulator.tsx` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx` | Crear |
| Frontend (Squad 1 Core) | `frontend/modules/squads/squad_1_core/AccessLinkForm.tsx` | Modificar (delegar a `SelfServiceView` sin PrimeReact) |
| Frontend (Rutas App Router) | `frontend/app/(intranet)/{recuperar-clave,restablecer-clave,activar-cuenta,activar-apoderado}/page.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Zero-Crash JSON):** `parseEnvelope` en `client.ts` normaliza cualquier respuesta no-JSON (`500 Internal Server Error`, `502`, HTML) al sobre canónico `SERVER_ERROR` con mensaje legible.
2. **CA-02 (100% `shadcn/ui`):** Las 4 rutas (`/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`) renderizan exclusivamente con primitivas `shadcn/ui` y 0 clases `p-inputtext` o `p-button`.
3. **CA-03 (Medidor de Fortaleza y Pre-llenado URL):** Detección automática de `?token=` y `?codigo=`, checklist visual en vivo (8+ caracteres, 1+ letra, 1+ número y confirmación coincidente).
4. **CA-04 (Consentimiento Ley N.° 29733 Garantizado):** `/activar-apoderado` siempre muestra el bloque legal íntegro (`max-h-36 overflow-y-auto`) usando el endpoint real o el fallback oficial de `self-service.mock.ts`.
5. **CA-05 (Calidad Técnica):** `npx tsc --noEmit` y `npm run lint` en `frontend/` con **0 errores**.
