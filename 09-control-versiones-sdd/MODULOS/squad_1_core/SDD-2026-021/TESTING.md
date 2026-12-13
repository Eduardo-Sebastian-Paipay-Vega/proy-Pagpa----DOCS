# Pruebas — `SDD-2026-021`

Resultados observados el 2026-11-22 en la rama `sebas` (base `f9f7d89b`, sobre los cambios sin commit de `SDD-2026-020`).

| Prueba | Resultado |
|---|---|
| `npx tsc --noEmit` (frontend) | Sin errores |
| `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `npm run build` (frontend) | OK (68/68 páginas estáticas) |
| `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | 0 errores, 0 avisos |
| `node .claude/skills/mock-free-audit/scripts/scan-mocks.mjs .` | 84 hallazgos (sin cambio: el scanner no detecta `catch → MOCK_*`). Los de `squad_1_core` son `MK-001` (carpeta `mocks/`) y `MK-003` dentro de ramas `mode === 'mock'` |
| `grep` de `catch` seguido de `MOCK_` en `squad_1_core/services` e `IntranetShell.tsx` | Sin coincidencias |
| `grep` de `useState(…MOCK_…)` en `squad_1_core` e `intranet/components` | Sin coincidencias |
| Chaos Test — `next dev`, backend apagado, sesión simulada SUPERADMIN, paneles en modo real | `/intranet/administracion/usuarios` (0 cuentas, error 500), `/roles`, `/apoderados`, `/intranet/configuracion/anio-escolar` (código modular vacío), `/escalas`, `/intranet/notificaciones` (0 sin leer) y `/intranet/perfil` (DNI "No disponible"): todas con `ApiErrorState` y ningún dato del mock (`FV-UNSCH-…`, `****1098`, `****2101`, `0421587`, `Jr. Arequipa`). Campana: "0 sin leer — No se pudieron cargar las notificaciones" |
| Chaos Test — `/activar-apoderado?token=…` con backend apagado | Bloque de consentimiento: "No se pudo cargar el texto oficial…"; sin versión ni texto local; sin tarjeta de vínculo; botón de envío desactivado |

**No verificado:**

- Round-trip CRUD con backend real (alta de usuario → recarga, vínculo → recarga, asignación de roles): el único backend configurado apunta a la BD remota compartida y no hay Docker para una BD aislada.
- Escenarios 401/403 y datos vacíos reales con un backend en marcha.
