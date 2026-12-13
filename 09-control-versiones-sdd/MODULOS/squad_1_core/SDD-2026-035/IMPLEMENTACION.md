# Implementación — `SDD-2026-035`

- **Archivo:** `frontend/modules/squads/squad_1_core/SessionProvider.tsx` (`REFRESH_LOCK`, `withRefreshLock`, `SESSION_CHANNEL`, `adopt`, `askOtherTabs`, `renew`, `retryAfter401`, `subscribeNotifications`).
- **Seguridad:** el token de acceso solo viaja por `BroadcastChannel` entre pestañas del mismo origen y no se guarda en almacenamiento. El backend no cambia.
- **Riesgo residual:** si una pestaña se recarga justo durante una renovación que el servidor ya aplicó, la cookie no se actualiza y la carga siguiente se revoca (`SPEC.md` §4).
- **Decisión:** revocación estricta según RFC 9700 en lugar de margen de gracia; ver `SPEC.md` §3.
- **Git:** base `54c868c5` (`sebas`), sin commit.
