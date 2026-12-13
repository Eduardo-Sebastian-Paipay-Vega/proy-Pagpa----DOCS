# Pruebas — `SDD-2026-026`

Resultados observados el 2026-11-22 en la rama `sebas` (base `7bac134c`, sin commit).

| Prueba | Comando / método | Resultado |
|---|---|---|
| Tipos | `npx tsc --noEmit -p .` (frontend) | OK, sin errores |
| Lint | `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`) |
| Build | `npm run build` (frontend) | OK |
| Build backend | `npm run build` (backend) | OK |
| Pruebas backend | `npm test` (backend) | 16 de 16 correctas |
| PrimeReact Guardian | `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Scanner | `scan-mocks.mjs .` | 84 hallazgos, sin cambios; los 6 críticos son los mismos falsos positivos de `SDD-2026-024` |
| Chaos Test | `next dev` en el puerto 3006, backend apagado (3001 libre), sesión simulada SUPERADMIN y fuente de datos "API real" | `/intranet/analitica/mapas-calor`, `/intranet/calificaciones/planilla` y `/intranet/analitica/estudiante/:id/360`: "Servicio temporalmente no disponible" con Reintentar y 0 filas. `/intranet/calificaciones/rectificaciones`: aviso "Rectificación aún no disponible (RF-43)", 0 solicitudes y sin el botón de nueva solicitud |

## No ejecutado

- Ficha 360° y mapa de calor con datos reales parciales (promedio "—", "Sin datos"): requieren el backend con una sesión real. La rama se verificó con `tsc` y lectura del código.
