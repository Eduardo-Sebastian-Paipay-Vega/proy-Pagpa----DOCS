# Implementación — `SDD-2026-029`

## Archivos afectados

| Archivo | Cambio |
|---|---|
| `backend/src/routes/portal.routes.ts` | `POST /news`: `compartirFacebook = true` → `501 FACEBOOK_NOT_INTEGRATED`; inserta `compartir_facebook = false` sin `facebook_post_id` ni `facebook_estado`; la auditoría ya no registra `compartirFacebook` |
| `frontend/modules/squads/squad_5_secretaria/components/PortalDifusionPanel.tsx` | Sin interruptor "Compartir en Facebook" |
| `frontend/modules/squads/squad_5_secretaria/types/portal-difusion.types.ts` | `NewNews` sin `compartirFacebook` |
| `frontend/modules/squads/squad_5_secretaria/services/portal-difusion.service.ts` | El modo desarrollo ya no simula el estado de Facebook |
| `docs/requirements/estado-real-rf-2026-11-22.md` | RF-85: simulación retirada |

## Decisiones

- Se rechaza con `501` en vez de ignorar el campo, para no repetir un éxito falso.
- No se tocan las columnas ni `integraciones_redes`: quedan para la integración real.

## Referencias Git

Base `95ed8276` (`sebas`). Sin commit: pendiente de confirmación explícita.
