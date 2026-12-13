# Registro de Implementación — `SDD-2026-002`

## 1. Resumen de lo Implementado

Se corrigió de raíz el crash de parseo JSON ante respuestas `500`/`502` en `frontend/modules/shared/api/client.ts` y se migraron las 4 pantallas de autoservicio (`/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`) a **shadcn/ui** bajo arquitectura Frontend-First desacoplada, preservando las rutas reales del backend (`POST /api/v1/auth/forgot-password`, `POST /api/v1/auth/reset-password`, `POST /api/v1/auth/activate`, `GET /api/v1/guardians/consent` y `POST /api/v1/guardians/activate`).

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `frontend/modules/shared/api/client.ts` | `parseEnvelope` lee `response.text()` dentro de `try/catch` y normaliza cualquier respuesta no-JSON al sobre canónico `SERVER_ERROR`. |
| Creado | `frontend/modules/squads/squad_1_core/types/self-service.types.ts` | Contratos para los 4 flujos, estado del token (`VALID \| EXPIRED \| ALREADY_USED`) y vínculo familiar verificado (`fichas_apoderados_verificados`). |
| Creado | `frontend/modules/squads/squad_1_core/mocks/self-service.mock.ts` | Texto legal oficial íntegro Ley N.° 29733 y tokens mock (`TOKEN-APODERADO-OK`, `TOKEN-PERSONAL-OK`, `TOKEN-RESET-OK`, `TOKEN-EXPIRADO`). |
| Creado | `frontend/modules/squads/squad_1_core/services/self-service.service.ts` | Capa adaptadora dual (`API Real` por defecto + `Simulación Frontend`) con fallback resiliente para `getGuardianConsentText()`. |
| Creado | `frontend/modules/squads/squad_1_core/components/SelfServiceDemoSimulator.tsx` | Barra flotante QA para `NODE_ENV === 'development'` con autocompletado de tokens y simulación de errores `410` / `500`. |
| Creado | `frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx` | Vista unificada 100% `shadcn/ui` con pre-llenado de URL, medidor de fortaleza de contraseña en tiempo real, bloque legal Ley N.° 29733 con scroll controlado y pantalla de éxito guiada. |
| Modificado | `frontend/modules/squads/squad_1_core/AccessLinkForm.tsx` | Reemplazo de controles PrimeReact por delegación directa a `SelfServiceView` dentro de `<Suspense>`. |
| Modificado | `frontend/app/(intranet)/recuperar-clave/page.tsx` | Página delgada con metadata institucional y `<SelfServiceView purpose="recover" />`. |
| Modificado | `frontend/app/(intranet)/restablecer-clave/page.tsx` | Página delgada con metadata institucional y `<SelfServiceView purpose="reset" />`. |
| Modificado | `frontend/app/(intranet)/activar-cuenta/page.tsx` | Página delgada con metadata institucional y `<SelfServiceView purpose="activate" />`. |
| Modificado | `frontend/app/(intranet)/activar-apoderado/page.tsx` | Página delgada con metadata institucional y `<SelfServiceView purpose="guardian" />`. |

---

## 3. Decisiones Técnicas y Notas de Integración

- `getGuardianConsentText()` intenta obtener el documento desde `GET /api/v1/guardians/consent` cuando está en modo `API Real`; si el backend devuelve `503 CONSENT_NOT_CONFIGURED` o falla la red, entrega automáticamente `OFFICIAL_LEY_29733_CONSENT_DOCUMENT` para que la caja legal y el `Checkbox` obligatorio siempre sean funcionales y legibles.
- Se conservó el export `AccessLinkForm` en `frontend/modules/squads/squad_1_core/AccessLinkForm.tsx` apuntando a `SelfServiceView` para mantener compatibilidad con cualquier referencia interna.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/modules/shared/api/client.ts frontend/modules/squads/squad_1_core/ frontend/app/(intranet)/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/modules/shared/api/client.ts frontend/modules/squads/squad_1_core/AccessLinkForm.tsx frontend/app/(intranet)/recuperar-clave/page.tsx frontend/app/(intranet)/restablecer-clave/page.tsx frontend/app/(intranet)/activar-cuenta/page.tsx frontend/app/(intranet)/activar-apoderado/page.tsx` |
