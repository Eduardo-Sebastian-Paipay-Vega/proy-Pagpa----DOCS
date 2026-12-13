# Tareas — `SDD-2026-021`

- [x] H-07: `admin-users.service.ts` sin `catch → MOCK_*`, sin rellenos de lista vacía ni valores inventados; alta e importación en modo real recargan desde el backend.
- [x] H-19: estados iniciales vacíos, `ApiErrorState` y filas vacías en Directorio, Roles, Apoderados y Mi perfil.
- [x] H-08: configuración escolar, detalle del año y notificaciones sin `catch` ni relleno; preferencias con la regla `COALESCE(por_correo, true)`; estados de error en Año escolar, Escalas y Notificaciones; datos institucionales ya no escritos en el código.
- [x] H-14: campana de `IntranetShell` sin notificaciones de ejemplo, con estado de error y vacío.
- [x] H-20: consentimiento Ley N.° 29733 sin texto de respaldo y envío bloqueado sin él; sin vínculo familiar de ejemplo en modo real.
- [x] `npm run lint`, `npm run build`, auditor PrimeReact, scanner.
- [x] Chaos Test en el navegador (backend apagado) de las 8 pantallas.
- [ ] Round-trip CRUD (alta de usuario, vínculo, rol) contra una BD aislada: no disponible en el equipo.
