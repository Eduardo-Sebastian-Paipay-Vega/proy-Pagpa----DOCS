# Plan — `SDD-2026-021`

## Dependencias

- Contratos leídos en el backend: `GET /users`, `POST /users`, `GET /users/roles`, `GET /users/permissions`, `GET /users/persons` (mín. 2 caracteres) y `GET /users/me` (sin documento) en `users.routes.ts`; `GET /guardians/links` (sin DNI, grado ni ficha) y `GET /guardians/consent` (503 `CONSENT_NOT_CONFIGURED`; `/guardians/activate` exige la misma `versionTexto`) en `guardians.routes.ts`; `school.routes.ts`; `notifications.routes.ts`.
- Esquema: `periodos_academicos.fecha_limite_notas` es `NOT NULL`; `preferencias_notificacion.por_correo` es `DEFAULT TRUE` y `notifications.service.ts` usa `COALESCE(por_correo, true)`.
- `ApiErrorState` (`SDD-2026-016`) y el interruptor `modules/shared/mock-mode.ts` (`SDD-2026-020`).

## Pasos

1. `admin-users.service.ts`: quitar los `catch` y los rellenos de lista vacía; `NOT_AVAILABLE = '—'` para campos que el backend no envía; `createStaffUser` devuelve `null` en modo real; CSV sin archivo lanza error en modo real.
2. `school-audit.service.ts`: configuración y detalle del año sin `catch` ni relleno (`institution` puede ser `null`); notificaciones sin `catch` y preferencias con la regla del backend.
3. Paneles (`UsersDirectoryPanel`, `RolesRbacPanel`, `GuardiansManagementPanel`, `MyProfilePanel`, `SchoolConfigPanel`, `GradingScalesPanel`, `NotificationsCenterPanel`): estado inicial vacío, `ApiErrorState` con reintento, filas vacías y recarga tras mutaciones en modo real.
4. `IntranetShell.tsx`: campana desde cero; error visible; si falla "marcar como leída", se recarga.
5. `self-service.service.ts` y `SelfServiceView.tsx`: consentimiento sin texto de respaldo y envío bloqueado sin él; sin vínculo familiar de ejemplo en modo real.
6. `lint`, `build`, auditor PrimeReact, scanner y Chaos Test en el navegador.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| El Centro de notificaciones de un usuario sin permiso de directorio fallaría entero | `Promise.allSettled`: si falla `/users`, solo se queda sin destinatarios |
| Mientras `GUARDIAN_CONSENT_TEXT` no esté configurado en el backend, nadie puede activar el acceso de apoderado | Es la regla del backend (503 y `versionTexto` obligatoria); antes la activación fallaba igual con 400 tras mostrar un texto no oficial |
| Las columnas DNI/grado/ficha de Apoderados muestran `—` | El endpoint no las devuelve; ampliar el contrato es una decisión aparte |
| La tarjeta del vínculo en `/activar-apoderado` ya no aparece con tokens reales | No existe endpoint que inspeccione el token sin consumirlo |

## Reversión

`git revert` del commit de este expediente. Solo cambia el frontend; no hay migraciones ni cambios de backend.
