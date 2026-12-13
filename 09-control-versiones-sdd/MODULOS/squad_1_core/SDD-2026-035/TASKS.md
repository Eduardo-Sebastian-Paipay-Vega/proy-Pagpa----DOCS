# Tareas — `SDD-2026-035`

- [x] T1 `withRefreshLock` en `SessionProvider.tsx`.
- [x] T2 `tsc` y `lint`.
- [x] T3 Navegador: dos pestañas con sesión recargando a la vez (3 rondas, sin `REFRESH_REUSE`).
- [x] T4 Compartir la sesión entre pestañas (`BroadcastChannel`) y reintento con el token vigente (`retryAfter401`).
- [x] T5 WebSocket de notificaciones: reconectar sin renovar cuando el token ya cambió.
- [ ] T6 Auditor PrimeReact y `npm run build` (no ejecutados; el cambio no toca UI).
