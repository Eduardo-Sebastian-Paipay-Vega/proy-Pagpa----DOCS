# Plan Técnico de Implementación — `SDD-2026-003`

## 1. Estrategia Técnica (Cómo se realizará)

- **Contratos y Mapeo Backend↔Frontend (`types/verification.types.ts` y `services/verification.service.ts`):**
  - Soportar tanto el DTO del backend real (`{ valido, estadoVerificacion, documentoId, tipo, hashSha256, fechaEmision, datos }`) devuelto por `GET /api/v1/public/verify/:token` en `backend/src/routes/portal.routes.ts` como el modelo tipado normalizado `VerifiedCertificateRecord` (`estado: 'AUTENTICO' | 'REVOCADO' | 'NO_ENCONTRADO'`, `tipoDocumento: 'BOLETA_NOTAS' | 'CERTIFICADO_ESTUDIOS' | 'CONSTANCIA_MATRICULA' | 'ACTA_FINAL'`, `estudianteDniMascara`, `hashSha256`, `calificacionesSnapshot`).
- **Mocks Realistas UNSCH (`mocks/verification.mock.ts`):**
  - Definir `VERIFY-UNSCH-2026-OK` (y alias `demo-certificado-unsch`) como `AUTENTICO` con hash SHA-256 de 64 caracteres hexadecimales, `VERIFY-REVOCADO-001` como `REVOCADO` y cualquier token desconocido como `NO_ENCONTRADO`.
- **Interfaz Pública (`components/PublicQrVerifierView.tsx` y `components/VerifierDemoSimulator.tsx`):**
  - Construir la vista con primitivas de `frontend/components/ui/` (`Card`, `Badge`, `Button`, `Input`, `Alert`, `Separator`) armonizadas con la paleta institucional pública (`#4F000B` borgoña, `#AF8846` dorado, `#FAF7F3` marfil) sin tocar `Navbar` ni `Footer` de `app/(landing)/layout.tsx`.

---

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `frontend/modules/shared/api/client.ts` (`publicGet`), `frontend/components/ui/*`.
- **Impacta a:** `frontend/app/(landing)/verificar/[token]/page.tsx` y nueva ruta `frontend/app/(landing)/verificar/page.tsx`.

---

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Token de demostración consultado cuando el backend no tiene el registro en BD | Media / Media | Si `publicGet` devuelve 404 para uno de los tokens oficiales de demostración (`VERIFY-UNSCH-2026-OK`, `VERIFY-REVOCADO-001`, `demo-certificado-unsch`) en entorno de desarrollo, resolver con el catálogo de `verification.mock.ts`; para tokens reales, mantener el dictamen real del backend. |
| Alteración accidental del layout público `(landing)` | Baja / Alta | No tocar `frontend/app/(landing)/layout.tsx`, `Navbar.tsx` ni `Footer.tsx`. |

---

## 4. Plan de Pruebas Previsto

- `cd frontend && npx tsc --noEmit`
- `cd frontend && npm run lint`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`

---

## 5. Estrategia de Reversión en Git (Obligatoria)

- **Commit base antes del cambio:** `b28e9b51` (rama `dev`)
- **Reversión no destructiva recomendada:**
  - `git restore --source b28e9b51 -- frontend/app/(landing)/verificar/[token]/page.tsx` y eliminación de los archivos nuevos en `frontend/modules/squads/squad_5_secretaria/{types,mocks,services,components}` y `frontend/app/(landing)/verificar/page.tsx`.
