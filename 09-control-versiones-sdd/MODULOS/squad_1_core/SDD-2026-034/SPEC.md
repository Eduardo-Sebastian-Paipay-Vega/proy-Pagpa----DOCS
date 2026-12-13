# Especificación del Cambio — `SDD-2026-034`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-034` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`: corrección) |
| **Módulo real** | `squad_1_core` (sesión del frontend, `SessionProvider.tsx`) |
| **Squad / Responsable** | Squad 1 — Core y Seguridad / Agente (Claude Code) a pedido del equipo |
| **RF / RNF / CU vinculados** | `RF-01` (inicio y renovación de sesión), `RF-03` (sesión segura) |
| **Rama Git de trabajo** | `sebas` (integración en `dev`) |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `Implementado sin commit` |
| **Registro urgente posterior** | `Sí`: se corrigió primero al detectarlo durante la verificación de `SDD-2026-032` y se registró inmediatamente después |

## 2. Problema

Al recargar una página de la intranet, el token de acceso aún no está en memoria. El arranque de la sesión y cada panel que pide datos llamaban a `renew()` a la vez, y cada llamada enviaba su propio `POST /api/v1/auth/refresh-token` con la misma cookie. El backend rota el refresh token en cada uso y trata un segundo uso del mismo token como robo (`REFRESH_REUSE`): revoca toda la familia de sesiones. Resultado: tras una o dos recargas el usuario terminaba en `/401` o `/login`.

Evidencia: `logs_auditoria` registró `REFRESH_REUSE` a las 14:19:35, 14:20:11, 14:27:30 y 14:40:01 (UTC) del 2026-11-23, poco después de cada `LOGIN`, recargando páginas una tras otra en una sola pestaña.

## 3. Alcance

- **Dentro:** una sola renovación en vuelo por instancia de `SessionProvider`; las llamadas simultáneas comparten la misma promesa.
- **Fuera:** el backend. Su detección de reutilización sin margen sigue igual (ver riesgos en `PLAN.md`).

## 4. Criterios de aceptación

1. Recargar varias rutas seguidas en la misma pestaña no revoca la sesión.
2. `tsc`, `lint` y el auditor PrimeReact sin errores.
