# Especificación del Cambio — `SDD-2026-029`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-029` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`: retiro de simulación en ruta productiva) |
| **Módulo real** | `squad_5_secretaria` (portal: `backend/src/routes/portal.routes.ts` y `PortalDifusionPanel`) |
| **Squad / Responsable** | Squad 5 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-84` (CU-PUB-04), `RF-85` (CU-PUB-05) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `Verificado` (compilación y pruebas; ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Hallazgo de `SDD-2026-028`: simulación de Facebook en `POST /portal/news` |

## 2. Problema o Necesidad

`POST /portal/news` con `compartirFacebook = true` inventaba `facebook_post_id = fb_<timestamp>_<hex>` y marcaba `facebook_estado = 'PUBLICADO'` sin llamar a Facebook. El panel de difusión ofrecía el interruptor "Compartir en Facebook" y mostraba ese estado falso. Era una simulación activa en producción.

## 3. Objetivo y Alcance

- **Objetivo:** que ninguna noticia figure como publicada en Facebook sin integración real.
- **Dentro del alcance:**
  - backend: `compartirFacebook = true` responde `501 FACEBOOK_NOT_INTEGRATED` y no guarda nada; las noticias se guardan con `compartir_facebook = false` y sin `facebook_post_id` ni `facebook_estado`;
  - frontend: se retira el interruptor del formulario, el campo del contrato `NewNews` y la simulación equivalente del modo desarrollo.
- **Fuera del alcance:**
  - integrar la Graph API (`integraciones_redes`): requiere decisión del Squad 5 y credenciales de la página oficial;
  - los enlaces públicos a la página oficial de Facebook del portal (son enlaces, no publicaciones);
  - cambios de esquema: las columnas siguen disponibles para una integración futura.

## 4. Criterios de aceptación

1. El backend ya no genera `facebook_post_id` ni `facebook_estado`.
2. Una petición con `compartirFacebook = true` recibe `501` con un mensaje claro, sin escribir en la BD.
3. El formulario de noticias no ofrece compartir en Facebook.
4. `build` y `test` del backend; `tsc`, `lint` y `build` del frontend sin errores.
