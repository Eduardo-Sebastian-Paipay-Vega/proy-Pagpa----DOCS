# Plan de Implementación — `SDD-2026-033` (Credenciales institucionales con QR real)

## 1. Arquitectura

- **BD:** migración `20261123000200_s2_credenciales_institucionales.sql` (tablas, verificación derivada por trigger, RLS por institución) y `20261123000300_s2_storage_credenciales_fotos.sql` (bucket privado; no hace nada fuera de Supabase).
- **Backend:** `services/credential-storage.service.ts` (REST de Supabase Storage con `fetch`, sin dependencia nueva), `core/credential-payload.ts` (parser compartido), `routes/credentials.routes.ts` (`/api/v1/credentials`), cambios en `/attendance/scan` y `/attendance/sync-batch`, y verificador en `portal.routes.ts`.
- **Frontend:** `qrcode` para la matriz real; componentes en `frontend/modules/squads/squad_2_asistencia/components/credenciales/`; `CarnesQrPanel.tsx` pasa a ser el centro de credenciales; el kiosco muestra estamento y foto; nueva página pública `/verificar/credencial/[codigo]`.

## 2. Dependencias

- `qrcode` y `@types/qrcode` (frontend).
- Variables del backend ya presentes en `.env`: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`. Opcional: `CREDENTIAL_PHOTOS_BUCKET`.
- Las migraciones deben aplicarse (`npm run migrate` en `database/`) antes de usar las rutas nuevas.

## 3. Riesgos y mitigación

| Riesgo | Mitigación |
|---|---|
| Lectores USB con distribución de teclado distinta cambian el separador | El parser acepta cualquier separador no alfanumérico o ninguno |
| Foto de otro origen contamina el canvas al exportar | `crossOrigin="anonymous"`; si falla, la exportación usa iniciales y lo informa |
| `digest()` de pgcrypto fuera del `search_path` en Supabase | Funciones con `SET search_path = public, extensions` |
| Carnés estudiantiles ya impresos | El kiosco sigue aceptando el token crudo |

## 4. Pruebas previstas

`database`: `npm test` (PGlite). `backend`: `npm run build`, `npm test`. `frontend`: `npm run lint`, `npm run build`, auditor PrimeReact, búsqueda de emojis, prueba de `qrcode` (PNG `data:image/png;base64`) y lectura del QR generado con un decodificador.

## 5. Reversión

`git revert` de los archivos de código. Las tablas y columnas nuevas son aditivas; se retiran con una migración nueva, sin editar las aplicadas.
