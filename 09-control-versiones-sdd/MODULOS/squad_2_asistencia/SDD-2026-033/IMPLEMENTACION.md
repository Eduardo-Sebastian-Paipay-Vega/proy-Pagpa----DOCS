# Implementación — `SDD-2026-033`

## Resumen de Arquitectura Implementada

1. **Base de datos y Storage (archivos SQL listos para aplicar en Supabase):**
   - `database/migrations/20261123000200_s2_credenciales_institucionales.sql`: extiende `carnes_escolares` con `codigo_verificacion` (SHA-256 derivado de `tenant_id` + `codigo_qr_token`) y `revocada_en`; crea `credenciales_institucionales` (`ADM` y `PRA`) y `accesos_credencial` con RLS estricto por `app_tenant_id()`.
   - `database/migrations/20261123000300_s2_storage_credenciales_fotos.sql`: crea de forma idempotente el bucket privado `credenciales-fotos` (máx. 2 MB, JPEG/PNG/WebP).
2. **Backend:**
   - `backend/src/core/credential-payload.ts`: parser y constructor `GPA-{EST|ADM|PRA}-{token}`, compatible con tokens crudos heredados de `EST`.
   - `backend/src/services/credential-storage.service.ts`: subida con `SUPABASE_SERVICE_ROLE_KEY`, validación por firma binaria y URLs firmadas de 1 h.
   - `backend/src/routes/credentials.routes.ts`: endpoints `GET /api/v1/credentials`, `POST /photo`, `POST /issue`, `POST /revoke`.
   - `backend/src/routes/attendance.routes.ts` y `backend/src/routes/portal.routes.ts`: soporte unificado en `/attendance/scan`, `/attendance/sync-batch` y `/public/credentials/:codigo`.
3. **Frontend:**
   - `frontend/package.json`: instaladas `qrcode` y `@types/qrcode`.
   - `frontend/modules/squads/squad_2_asistencia/types/credenciales.types.ts`: contratos tipados de credenciales y verificación pública.
   - `frontend/modules/squads/squad_2_asistencia/lib/credencial-qr.ts`: generación real ISO/IEC 18004 (`errorCorrectionLevel: 'Q'`, `margin: 4`, `#000000` sobre `#FFFFFF`) en SVG y PNG 600 px, más renderizado Canvas 2D CR80 (1011 × 638 px) de anverso y reverso.
   - `frontend/modules/squads/squad_2_asistencia/services/credenciales.service.ts`: consumo de `/credentials*` y compresión/recorte cuadrado a `400 × 400 px`.
   - `frontend/modules/squads/squad_2_asistencia/components/credenciales/{CredencialAvatar,CredencialCardPreview,FotoCredencialUploader,LotePrintSheet}.tsx`: avatar tipográfico sin emojis, vista previa anverso/reverso, captura con webcam/archivo e impresión A4 en lote CR80.
   - `frontend/modules/squads/squad_2_asistencia/components/CarnesQrPanel.tsx`: centro unificado con pestañas `Estudiantes`, `Personal y Docentes` y `Practicantes`, filtros, selección múltiple, emisión/reemisión, revocación y descarga PNG.
   - `frontend/modules/squads/squad_2_asistencia/{types/kiosco-staff.types.ts,services/kiosco-staff.service.ts,components/KioscoPorteriaView.tsx}`: soporte en portería para `EST`, `ADM` y `PRA` con fotografía real desde Storage y badge de estamento.
   - `frontend/modules/squads/squad_5_secretaria/components/{PublicCredentialVerifierView,PublicQrVerifierView}.tsx` y `frontend/app/(landing)/verificar/credencial/[codigo]/page.tsx`: verificador público de vigencia de credenciales conforme a la Ley N.° 29733.

## Ajuste de consolidación (2026-11-23)

Dos agentes trabajaron en paralelo sobre el frontend y quedaron dos renderizadores de credencial equivalentes. Se conservó el que usan las pantallas (`lib/credencial-qr.ts`, `CredencialCardPreview`, `LotePrintSheet`) y se retiró el duplicado sin referencias, para no mantener copias paralelas:

- Eliminados (nunca versionados): `components/credenciales/CredencialCard.tsx`, `components/credenciales/CredencialQr.tsx`, `components/credenciales/credencial-palette.ts`, `utils/credencial-export.ts`, `utils/credencial-qr.ts`.
- `FotoCredencialUploader.tsx` usa ahora `getHolderFullName` y `getHolderInitials` de `lib/credencial-qr.ts`. El recorte a 400 × 400 px se hace en el propio componente.
- `services/credenciales.service.ts`: se retiró `compressAndCropPhotoToDataUrl`, que no tenía llamadas.

Referencia Git: cambios sin commit en la rama `sebas`.
