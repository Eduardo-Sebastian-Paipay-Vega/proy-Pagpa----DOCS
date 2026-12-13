# Registro de Implementación — `SDD-2026-003`

## 1. Resumen de lo Implementado

Se evolucionó la pantalla pública de verificación criptográfica QR (`/verificar/[token]` y `/verificar` — `RF-60 / CU-REP-02`) del **Squad 5 — Secretaría y Portal Web** bajo arquitectura Frontend-First con contrato dual (`API Real` + `Simulación Frontend`), preservando el llamado al endpoint `GET /api/v1/public/verify/:token` mediante `publicGet` y manteniendo intactos el `Navbar` y `Footer` del grupo `(landing)`.

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/modules/squads/squad_5_secretaria/types/verification.types.ts` | Contratos del certificado verificado (`BOLETA_NOTAS`, `CERTIFICADO_ESTUDIOS`, `CONSTANCIA_MATRICULA`, `ACTA_FINAL`), estados (`AUTENTICO`, `REVOCADO`, `NO_ENCONTRADO`) y DTO del backend. |
| Creado | `frontend/modules/squads/squad_5_secretaria/mocks/verification.mock.ts` | Catálogo de tokens de prueba (`VERIFY-UNSCH-2026-OK`, `VERIFY-REVOCADO-001`, `demo-certificado-unsch`) con hashes SHA-256 de 64 caracteres hexadecimales. |
| Creado | `frontend/modules/squads/squad_5_secretaria/services/verification.service.ts` | Capa adaptadora dual (`API Real` vía `publicGet('/public/verify/:token')` + `Simulación Frontend`). |
| Creado | `frontend/modules/squads/squad_5_secretaria/components/VerifierDemoSimulator.tsx` | Barra flotante QA en `NODE_ENV === 'development'` para probar los dictámenes `AUTENTICO`, `REVOCADO` y `NO_ENCONTRADO` con 1 clic. |
| Creado | `frontend/modules/squads/squad_5_secretaria/components/PublicQrVerifierView.tsx` | Buscador manual de código/token, tarjeta de dictamen criptográfico con sello verde/dorado, DNI enmascarado Ley N.° 29733, hash SHA-256 (`tabular-nums`) y botón `"Copiar Hash"`. |
| Modificado | `frontend/app/(landing)/verificar/[token]/page.tsx` | Página delgada que delega en `PublicQrVerifierView` pasando el `token` de la ruta. |
| Creado | `frontend/app/(landing)/verificar/page.tsx` | Nueva ruta pública `/verificar` sin parámetro obligatorio para consulta manual de códigos. |
| Modificado | `frontend/modules/squads/squad_1_core/components/LoginView.tsx` | Enlace del botón `"Verificador Público QR"` apuntando a `/verificar`. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Se reemplazó el `fetch` directo con `res.json()` que tenía `verificar/[token]/page.tsx` por `publicGet` de `frontend/modules/shared/api/client.ts`, heredando la protección contra respuestas no-JSON (`500`/`502`).
- No se modificó ningún archivo de `frontend/modules/landing/` ni `frontend/app/(landing)/layout.tsx`.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/app/(landing)/verificar/ frontend/modules/squads/squad_5_secretaria/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/app/(landing)/verificar/[token]/page.tsx` |
