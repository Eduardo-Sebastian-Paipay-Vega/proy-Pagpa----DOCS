# Plan — `SDD-2026-017`

## Diseño

- **Una sola fuente de RBAC:** el sidebar no copia roles. `buildSidebarSections(authorizedIds)` recibe los ids que ya devuelve `getAuthorizedNavItemsForRole`, la misma regla del 403 de ruta.
- **Páginas resumen:** se mantienen como primer sub-ítem («Resumen» / «Consola integrada»). PORTERIA, ESTUDIANTE, APODERADO y SECRETARIA solo tienen permiso sobre algunas de ellas; quitarlas les cortaría la navegación.
- **Capa flotante propia:** el `DropdownMenu` del proyecto se posiciona en absoluto dentro de su contenedor y quedaría recortado por el `overflow-y-auto` del sidebar; tooltip y flyout usan `position: fixed` vía `createPortal`. No se agregan dependencias.
- **Ctrl+B** se ignora cuando el foco está en `input`, `textarea`, `select` o `contenteditable` (planilla Modo Excel).

## Riesgos

| Riesgo | Mitigación |
|---|---|
| `cookies()` vuelve dinámicas las rutas del grupo `(intranet)` (incluye `/login`) | Ya eran páginas con sesión del lado cliente; se acepta para evitar el salto de ancho |
| El breakpoint del sidebar pasa de `lg` (1024) a `md` (768) | Probado a 1280 px y 390 px |

## Reversión

```powershell
git restore --source 35002cf1 -- "frontend/modules/intranet/components/IntranetShell.tsx" "frontend/app/(intranet)/layout.tsx"
```

Luego borrar `frontend/modules/intranet/config/` y `frontend/modules/intranet/components/IntranetSidebar.tsx`.
