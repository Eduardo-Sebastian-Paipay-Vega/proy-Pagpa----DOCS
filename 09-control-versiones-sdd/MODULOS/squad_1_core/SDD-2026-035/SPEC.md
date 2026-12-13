# Especificación del Cambio — `SDD-2026-035`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-035` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_1_core` (sesión del frontend, `SessionProvider.tsx`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad / Agente (Claude Code) a pedido del equipo |
| **RF / RNF / CU vinculados** | `RF-01`, `RF-03` |
| **Rama Git de trabajo** | `sebas` (integración en `dev`) |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `Implementado sin commit` |
| **Registro urgente posterior** | `No` |

## 2. Problema

`SDD-2026-034` evitó renovaciones simultáneas dentro de una pestaña, pero las pestañas comparten la cookie de refresh. Si dos pestañas renuevan a la vez, la segunda envía un token ya rotado y el backend revoca la sesión (`REFRESH_REUSE`).

Además, el backend solo acepta el último token de acceso de la sesión (`access_jti`), y el frontend renovaba de más:

- Cada pestaña renovaba por su cuenta e invalidaba el token de las otras.
- Una petición que volvía con 401 renovaba aunque ya existiera un token más nuevo.
- El canal de notificaciones (WebSocket), al cerrarse por usar un token anterior (chequeo cada 60 s), renovaba siempre al reconectar.

Con dos pestañas, las renovaciones se encadenaban, y cualquier recarga en medio de una de ellas terminaba en `REFRESH_REUSE`. En `logs_auditoria` hubo 8 `REFRESH_REUSE` el 2026-11-23, todos en navegadores de prueba.

## 3. Decisión

Se mantiene la revocación estricta ante reutilización, conforme a RFC 9700 (OAuth 2.0 Security BCP, §2.2.2 y §4.14) y al borrador de OAuth 2.1 (§4.3.1), que exigen rotación con detección de reutilización y no definen margen de gracia. Se descarta el margen de gracia en el backend.

En el frontend se renueva lo mínimo:

1. **Web Locks API** (`sge-auth-refresh`): solo una pestaña renueva a la vez. Si mientras esperaba otra pestaña ya renovó, usa ese token.
2. **BroadcastChannel** (`sge-auth-session`, mismo origen, solo en memoria): la pestaña que renueva comparte el resultado. Una pestaña nueva pide la sesión a las abiertas (espera 250 ms) antes de usar la cookie.
3. **`retryAfter401`**: ante un 401 se reintenta primero con el token vigente, si es distinto del usado.
4. **WebSocket**: al cerrarse se reconecta con el token vigente. Solo renueva si el socket usaba ese mismo token y el cierre fue por sesión (1008) o la conexión no llegó a abrirse.

Sin soporte de las API del navegador, el comportamiento es el de `SDD-2026-034`.

## 4. Fuera del alcance

- Recargar con una renovación en curso: la respuesta se pierde y la carga siguiente envía el token anterior. Se vigila con el conteo de `REFRESH_REUSE` en `logs_auditoria`; si aparece con usuarios reales, el Squad 1 decide en un ADR.
- Tokens atados al cliente (DPoP, RFC 9449).

## 5. Criterios de aceptación

1. Dos pestañas que recargan a la vez no revocan la sesión.
2. Tras una rotación, las pestañas no se turnan renovando.
3. `tsc` y `lint` sin errores.
