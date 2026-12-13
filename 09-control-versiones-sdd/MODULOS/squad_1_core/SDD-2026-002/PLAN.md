# Plan Técnico de Implementación — `SDD-2026-002`

## 1. Estrategia Técnica (Cómo se realizará)

- **Resiliencia HTTP (`frontend/modules/shared/api/client.ts`):**
  - Reemplazar `await response.json()` directo en `parseEnvelope<T>` por lectura segura `await response.text()` y `JSON.parse` dentro de `try/catch`. Si el parseo falla o el cuerpo está vacío, construir un sobre canónico `{ success: false, error: { code: 'SERVER_ERROR', message: 'Servicio temporalmente no disponible. Intente nuevamente.' }, timestamp: new Date().toISOString() }` y lanzar `Error` con ese mensaje limpio.
- **Arquitectura Frontend-First para Pantallas 11 a 14 (`frontend/modules/squads/squad_1_core/`):**
  - `types/self-service.types.ts`: Tipos `SelfServicePurpose` (`'recover' | 'reset' | 'activate' | 'guardian'`), estado del token (`'VALID' | 'EXPIRED' | 'ALREADY_USED'`), metadatos del vínculo familiar verificado (`fichas_apoderados_verificados`) y payloads de envío.
  - `mocks/self-service.mock.ts`: Documento legal oficial Ley N.° 29733 y su Reglamento D.S. N.° 003-2013-JUS (`version: 'LEY29733-2026-V1'`), tokens de prueba de >= 32 caracteres para compatibilidad con el validador del backend (`TOKEN-APODERADO-OK-UNSCH-2026-GPA-0001`, `TOKEN-PERSONAL-OK-UNSCH-2026-GPA-0002`, `TOKEN-RESET-OK-UNSCH-2026-GPA-0003`, `TOKEN-EXPIRADO-UNSCH-2026-GPA-0000`) y fichas verificadas mock.
  - `services/self-service.service.ts`: Funciones `fetchGuardianConsentDocument`, `inspectAccessLinkToken` y `submitSelfServiceAction` que invocan las rutas reales de `backend/src/routes/auth.routes.ts` y `guardians.routes.ts` en modo `API Real` (con fallback del documento de consentimiento si el servidor responde 503 o error de red) y operan en memoria en modo `Simulación Frontend`.
  - `components/SelfServiceView.tsx` y `components/SelfServiceDemoSimulator.tsx`: UI construida con `Card`, `Form`, `Input`, `Label`, `Button`, `Checkbox`, `Alert`, `Badge`, `Separator` de `frontend/components/ui/`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/shared/api/client.ts`, primitivas `frontend/components/ui/*` (creadas en `SDD-2026-001`), `react-hook-form`, `zod`, `@hookform/resolvers/zod`.
- **Impacta a:** `frontend/app/(intranet)/{recuperar-clave,restablecer-clave,activar-cuenta,activar-apoderado}/page.tsx` y `frontend/modules/squads/squad_1_core/AccessLinkForm.tsx`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Backend devuelve `500 Internal Server Error` en texto plano | Alta / Alta | `parseEnvelope` en `client.ts` envuelve `response.text()` y `JSON.parse()` en `try/catch`, devolviendo mensaje institucional estandarizado. |
| `GET /api/v1/guardians/consent` devuelve `503` si no se definieron env vars en backend | Alta / Media | `fetchGuardianConsentDocument` captura el error y entrega el texto oficial Ley N.° 29733 de `self-service.mock.ts` para que la UI nunca colapse ni muestre un checkbox vacío. |
| Tokens cortos rechazados por Zod en backend (`min(32)`) | Media / Media | Los tokens mock (`TOKEN-APODERADO-OK`, etc.) aceptan tanto el alias corto en modo simulación como tokens de >= 32 caracteres compatibles con el esquema del backend. |

---

## 4. Plan de Pruebas Previsto

- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/modules/shared/api/client.ts frontend/modules/squads/squad_1_core/AccessLinkForm.tsx frontend/app/(intranet)/recuperar-clave/page.tsx frontend/app/(intranet)/restablecer-clave/page.tsx frontend/app/(intranet)/activar-cuenta/page.tsx frontend/app/(intranet)/activar-apoderado/page.tsx`
