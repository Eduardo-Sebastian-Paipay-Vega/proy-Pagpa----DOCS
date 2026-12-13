# Pruebas — `SDD-2026-019`

Resultados observados el 2026-11-22 en la rama `sebas` (base `09c4a367`).

| Prueba | Resultado |
|---|---|
| `grep` de `users:write`, `roles:assign`, `school:write`, `notifications:read`, `enrollment:*`, `grades:write`, `documents:issue`, `students:manage`, `config:manage` en `frontend/{modules,app,components,lib}` | 0 resultados |
| Códigos de permiso presentes en el frontend | Exactamente los 20 de `permisos_core` |
| `npx tsc --noEmit` | Sin errores |
| Archivo temporal con `hasPermission(null, 'config:manage')` | `tsc` lo rechaza (`TS2345`); el archivo se eliminó |
| `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `npm run build` (frontend) | OK |
| Navegador, simulador QA, SUPERADMIN | Menú con los mismos 39 enlaces de la intranet; Año escolar, Escalas y Roles visibles |
| `/intranet/administracion/roles` (modo simulación) | Cabecera «12 Roles · 20 Permisos Core»; 20 interruptores; DOCENTE con 6/20: `profile:read-own`, `profile:update-own`, `attendance:record`, `grades:read`, `grades:edit`, `reports:read` (igual al seed) |

**No verificado:** con sesión real del backend (F6). No se recorrió el menú con cada uno de los 12 roles; el filtrado por rol no cambió porque solo se tocaron `requiredPermissions` de ítems que ya incluyen SUPERADMIN. El auditor de PrimeReact no aplica.
