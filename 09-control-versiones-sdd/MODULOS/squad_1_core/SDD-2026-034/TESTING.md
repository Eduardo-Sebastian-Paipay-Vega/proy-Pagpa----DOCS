# Pruebas — `SDD-2026-034`

Resultados observados el 2026-11-23 en la rama `sebas`, sin commit, con el frontend en `localhost:3000` y el backend en `localhost:3001` contra Supabase.

| Prueba | Resultado |
|---|---|
| `npx tsc --noEmit` | Sin errores |
| `npm run lint` | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Antes del cambio: recargas seguidas en una pestaña | La sesión se revocó en la 2.ª recarga (`REFRESH_REUSE` 14:40:01 UTC) |
| Después del cambio: recargas seguidas en una pestaña | 10 recargas completas sin perder la sesión; en la 11.ª, cambiando de ruta mientras la anterior aún compilaba, hubo un `REFRESH_REUSE` (14:48:32 UTC), atribuido al riesgo abierto de `PLAN.md` |
| Navegación interna (sin recarga) por 43 rutas | Sin pérdida de sesión |

## No verificado

- `npm run build` no se ejecutó tras este cambio (el servidor de desarrollo seguía en uso).
- La causa del `REFRESH_REUSE` residual no se confirmó con trazas de red.
