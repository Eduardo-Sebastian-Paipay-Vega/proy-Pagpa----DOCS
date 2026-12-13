# Pruebas — `SDD-2026-033`

Resultados reales observados el 2026-11-23 tras los últimos cambios:

| Verificación | Comando | Resultado |
|---|---|---|
| Generación real QR (`qrcode`) | Script Node (`toDataURL` con `errorCorrectionLevel: 'Q'`, `margin: 4`, `width: 600`) para `GPA-EST-*`, `GPA-ADM-*`, `GPA-PRA-*` | **OK**: 3/3 `data:image/png;base64,...` válidos (`len=6722`, `6698`, `6518`) |
| Gate anti-emojis | Script Node `/\p{Extended_Pictographic}/gu` en `squad_2_asistencia/components/**` y `PublicCredentialVerifierView.tsx` | **OK**: 13 archivos escaneados, **0 coincidencias** |
| Pruebas BD (PGlite) | `Set-Location database; npm test` | **OK**: 35 de 35 pruebas en 7 suites |
| Build y pruebas Backend | `Set-Location backend; npm test` | **OK**: `tsc` sin errores; 21 de 21 pruebas (incluye 4 pruebas específicas de `SDD-2026-033`) |
| TypeScript Frontend | `Set-Location frontend; npx tsc --noEmit` | **OK**: 0 errores |
| Lint Frontend | `Set-Location frontend; npm run lint` | **OK**: 0 errores (1 aviso preexistente de fuente en `app/layout.tsx`) |
| Auditor PrimeReact | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | **OK**: 0 errores, 0 avisos |

## Pendiente en Entorno Remoto

- `npm run build` en `frontend/` no se ejecutó para no corromper `.next` mientras `next dev` está activo en el puerto 3000.
- Las migraciones `20261123000200_s2_credenciales_institucionales.sql` y `20261123000300_s2_storage_credenciales_fotos.sql` aún no están aplicadas en la instancia remota de Supabase (`ufhhkmtxcuoveewisxpd` devolvió 404 en `credenciales_institucionales` y `NoSuchBucket` en `credenciales-fotos`); la aplicación automática vía MCP fue cancelada por confirmación interactiva.

## Verificación tras la consolidación (2026-11-23)

| Verificación | Comando | Resultado |
|---|---|---|
| TypeScript Frontend | `npx tsc --noEmit` | **OK**: 0 errores |
| Lint Frontend | `npm run lint` | **OK**: 0 errores (1 aviso preexistente en `app/layout.tsx`) |
| Build Frontend | `npm run build` | **OK**: salida 0; genera `/intranet/asistencia/carnes` y `/verificar/credencial/[codigo]` |
| Auditor PrimeReact | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | **OK**: 0 errores, 0 avisos |
| Anti-emojis | Regex `\p{Extended_Pictographic}` sobre `squad_2_asistencia/**`, `app/(landing)/verificar/**` y `PublicCredentialVerifierView.tsx` | **OK**: 23 archivos, 0 coincidencias |
| Decodificación QR | `qrcode` (nivel Q, margen 4, 600 px) decodificado con `jsqr` 1.4.0 (instalado solo en un directorio temporal) | **OK**: 4 de 4 cargas (`GPA-EST`, `GPA-ADM`, `GPA-PRA`, URL del verificador) leídas exactamente |

No se probó la interfaz en el navegador ni con un lector QR físico: las migraciones aún no están aplicadas en Supabase.

## Estado en Supabase (`ufhhkmtxcuoveewisxpd`, 2026-11-23)

- Al revisar, el esquema de ambas migraciones ya existía en Supabase (tablas, columnas de `carnes_escolares`, disparadores, RLS, índices y bucket privado `credenciales-fotos`), aunque no figuraba en `pgmigrations`. No se volvieron a ejecutar: `CREATE FUNCTION` fallaría por duplicado.
- Se registraron `20261123000200_s2_credenciales_institucionales` y `20261123000300_s2_storage_credenciales_fotos` en `public.pgmigrations`, para que `npm run migrate` no intente repetirlas.
- Los privilegios por defecto del esquema `public` daban `UPDATE` a `sms_app` sobre `accesos_credencial`. Se revocó en Supabase y se añadió `REVOKE UPDATE, DELETE` a la migración; el registro de accesos queda solo de adición.
- Comprobado por SQL: `sms_app` tiene `SELECT, INSERT` en `accesos_credencial` y `SELECT, INSERT, UPDATE` en `credenciales_institucionales`; RLS activo en ambas; el carné existente tiene código de verificación válido; el bucket es privado, con límite de 2 MB y 0 políticas de Storage.
- `database npm test` tras el cambio: **35 de 35**.
