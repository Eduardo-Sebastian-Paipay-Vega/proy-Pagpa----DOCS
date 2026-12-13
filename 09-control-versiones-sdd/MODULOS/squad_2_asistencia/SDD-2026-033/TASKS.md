# Tareas — `SDD-2026-033`

- [x] Migración de credenciales y accesos (con verificación derivada y RLS) (`database/migrations/20261123000200_s2_credenciales_institucionales.sql`).
- [x] Migración del bucket `credenciales-fotos` (`database/migrations/20261123000300_s2_storage_credenciales_fotos.sql`).
- [x] Servicio de Storage del backend y validación de imagen (`backend/src/services/credential-storage.service.ts`).
- [x] Rutas `/api/v1/credentials` (listado, foto, emisión, revocación).
- [x] Kiosco: parser `GPA-*`, accesos `ADM`/`PRA`, rechazo de revocadas/vencidas, foto.
- [x] Verificador público de credenciales (`GET /api/v1/public/credentials/:codigo`).
- [x] Frontend: QR real (`qrcode`), uploader con cámara (`FotoCredencialUploader`), anverso y reverso (`CredencialCardPreview`), PNG 300 DPI (`credencial-qr.ts`), impresión en lote (`LotePrintSheet`) y centro unificado (`CarnesQrPanel`).
- [x] Kiosco (`KioscoPorteriaView`) y página `/verificar/credencial/[codigo]`.
- [x] Verificación y registro (TESTING, IMPLEMENTACION, CHANGELOG, TRAZABILIDAD, README del módulo).
