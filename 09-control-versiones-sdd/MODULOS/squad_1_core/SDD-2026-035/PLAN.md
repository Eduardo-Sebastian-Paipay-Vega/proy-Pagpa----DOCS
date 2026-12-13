# Plan — `SDD-2026-035`

- **Cambio:** `withRefreshLock()` envuelve la petición de `renew()` en `navigator.locks.request('sge-auth-refresh', …)`. Se combina con la promesa única por pestaña de `SDD-2026-034`.
- **Riesgos:** un lock retenido se libera al cerrar o descargar la pestaña (lo hace el navegador). Sin la API (navegadores muy antiguos) no hay protección entre pestañas.
- **Reversión:** `git revert <commit_SDD-2026-035>`.
