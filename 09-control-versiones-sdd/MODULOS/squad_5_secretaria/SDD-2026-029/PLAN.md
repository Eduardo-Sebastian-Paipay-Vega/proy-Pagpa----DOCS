# Plan — `SDD-2026-029`

## Enfoque

1. Verificar en Supabase si existen noticias con datos de Facebook simulados: 0 noticias en total, no hay datos que limpiar.
2. Backend: rechazar explícitamente `compartirFacebook = true` con `501` en lugar de ignorarlo, para no ocultar el pedido del usuario.
3. Frontend: retirar el interruptor y el campo del contrato. La etiqueta "Facebook: …" del listado se conserva porque solo muestra lo que devuelve la BD (hoy siempre nulo).

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Un cliente antiguo envía `compartirFacebook = true` | Recibe `501 FACEBOOK_NOT_INTEGRATED` con la indicación de registrar sin compartir |
| Se pierde la intención de RF-85 | Sigue "No hecho" en la matriz RF; las columnas y `integraciones_redes` siguen en el esquema |

## Reversión segura

`git revert` del commit. Sin cambios de esquema ni datos.
