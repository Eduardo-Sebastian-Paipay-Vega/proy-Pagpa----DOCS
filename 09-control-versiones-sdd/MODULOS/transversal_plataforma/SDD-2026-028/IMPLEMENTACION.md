# Implementación — `SDD-2026-028`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `backend/src/services/auth.service.ts` | `login`: primero ubica la cuenta (CTE `MATERIALIZED`), después compara la clave; si la cuenta no existe, compara contra `DUMMY_PASSWORD_HASH` |
| `backend/tests/e2e/supabase-roundtrip.cjs` | Nuevo. Prueba E2E contra la BD de `.env`, con servidor RESP mínimo, usuarios temporales y manifiesto |
| `backend/package.json` | Script `test:e2e:supabase` |
| `database/README.md` | Cómo ejecutar y limpiar el E2E; Redis como requisito de despliegue |
| `docs/requirements/estado-real-rf-2026-11-22.md` | RF con E2E, corrección del login, hallazgo de RF-85 y requisito de Redis |

## Decisiones

- `DUMMY_PASSWORD_HASH` es el hash bcrypt (costo 12) de un valor aleatorio descartado. No es una credencial: solo iguala el tiempo de respuesta.
- No se cambió el contrato de `POST /auth/login`.

## Referencias Git

Base `59f5149a` (`sebas`). Sin commit: pendiente de confirmación explícita.
